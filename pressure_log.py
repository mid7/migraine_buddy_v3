"""
This file connects to arduino with DPS310.ino and logs atmospheric pressure
"""
import time
import serial
from datetime import datetime
from utilities import p_save, p_load
PORT = "COM4"

data = []
starting = True

try:
    with serial.Serial(PORT, 115200, timeout=2) as arduino:
        time.sleep(3)
        arduino.reset_input_buffer()
        print("Recording. Press Ctrl+C to stop.")
        while True:
            line = arduino.readline().decode("utf-8", errors="replace").strip()
            fields = line.split(",")
            if len(fields) < 2:
                continue
            try:
                pressure_hpa = float(fields[1])
            except ValueError:
                continue

            data.append(pressure_hpa)
            if not datetime.now().minute:
                filename = "data/p_log.p"
                delta = max(data) - min(data)
                data = []
                starting = False
                log = p_load(filename)
                log += [(time.time(), delta)]
                p_save(log, filename)
                print(datetime.now().strftime("%Y.%m.%d %H:%M"), delta)
                time.sleep(60)

except KeyboardInterrupt:
    print("Stopping.")


