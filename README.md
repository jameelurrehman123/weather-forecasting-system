# Weather Forecasting & Rain Prediction System

An interactive web app built with **Python**, **Streamlit**, **Pandas**, **NumPy**, **SQLite**, and **Plotly** for regional weather monitoring and simulated rain prediction across Pakistani cities.

## Problem Type
Classification — predicting rainfall intensity (none / light / moderate / heavy) based on weather conditions.

## Dataset
**Pakistan Historical Weather Data (2000-2024)** from Kaggle:
https://www.kaggle.com/datasets/rajaisrarkiani/pakistan-historical-weather-data-20002024

Daily weather records for 6 Pakistani cities (Islamabad, Lahore, Karachi, Peshawar, Quetta, Gilgit) including temperature, humidity, wind speed, pressure, cloud cover, and rainfall. File: `data/pakistan_weather.csv`.

## Key Features
- **User Authentication:** Signup and login backed by SQLite with SHA-256 password hashing.
- **Dataset Page:** Loads the real dataset with pandas, shows shape, summary statistics, and sample rows.
- **Dashboard:** City-wise weather overview using `groupby()` on the dataset.
- **Rain Prediction Simulator:** Rule-based prediction (dummy/simulated at this stage, uses `numpy.clip`).
- **Weather Analytics:** Plotly charts (temperature by city, rainfall by region, humidity vs rainfall).

## Project Structure
- `app.py` — Entry point, session state, page routing.
- `database/db_manager.py` — SQLite setup and user queries.
- `utils/security.py` — Password hashing/verification.
- `pages/auth_page.py` — Login/signup UI with validation.
- `pages/dashboard_page.py` — Dashboard, dataset view, prediction simulator, analytics.
- `data/pakistan_weather.csv` — Dataset (Kaggle).
- `requirements.txt` — Dependencies.

## Setup & Run
```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```
