This project is designed to track and forecast migraines. 
It collects open source meteorological data as features and uses a chatbot to collect user migraine status as a target.
It uses these samples to train a random forest regressor.
It then uses the weather forecast and the regressor model to predict migraines over a period of 48 hours.
The program can generate graphs showing migraine history, weather and migraine forecast, and feature importance for the regressor model.

2026.12.14
Added PCA plots, regressor model selection plots, local pressure reading plot