#include <Adafruit_DPS310.h>

Adafruit_DPS310 dps;

void setup() {
  Serial.begin(115200);

  // Default I2C address is 0x77.
  if (!dps.begin_I2C()) {
    Serial.println("ERROR: DPS310 not found");
    while (true) {
      delay(100);
    }
  }

  dps.configurePressure(DPS310_64HZ, DPS310_4SAMPLES);
  dps.configureTemperature(DPS310_64HZ, DPS310_4SAMPLES);
}

void loop() {
  if (dps.temperatureAvailable() && dps.pressureAvailable()) {
    sensors_event_t temperature, pressure;

    if (dps.getEvents(&temperature, &pressure)) {
      // CSV: temperature in °C, pressure in hPa
      Serial.print(temperature.temperature, 2);
      Serial.print(',');
      Serial.println(pressure.pressure, 2);
    }
  }
}