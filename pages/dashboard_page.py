import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st

DATA_PATH = "data/pakistan_weather.csv"


@st.cache_data
def load_data():
    # read the real dataset using pandas
    data = pd.read_csv(DATA_PATH)

    # basic cleaning (same steps used in the EDA notebook)
    data = data.drop_duplicates()

    # the visibility column has no data at all, so we drop it
    if "visibility" in data.columns:
        data = data.drop(columns=["visibility"])

    return data


def predict_rain(humidity, cloud_cover, pressure, wspd, season):
    # simple rule based scoring, used only to simulate a prediction for now
    score = 0
    reasons = []

    if humidity >= 75:
        score += 3
        reasons.append("High humidity (>= 75%)")
    elif humidity >= 55:
        score += 1
        reasons.append("Moderate humidity")

    if cloud_cover >= 65:
        score += 3
        reasons.append("High cloud cover (>= 65%)")
    elif cloud_cover >= 40:
        score += 1
        reasons.append("Moderate cloud cover")

    if pressure < 1006:
        score += 2
        reasons.append("Low atmospheric pressure (< 1006 hPa)")

    if season in ["Summer", "Spring"]:
        score += 1
        reasons.append("Monsoon-prone season (" + season + ")")

    # np.clip is a numpy function used to keep the value inside a range
    chance = int(np.clip(score * 10, 10, 95))
    will_rain = score >= 5

    if len(reasons) == 0:
        reasons.append("Low humidity, clear sky, and normal pressure")

    return will_rain, chance, reasons


def render_dashboard_page():
    user = st.session_state["user"]
    df = load_data()

    with st.sidebar:
        st.title("Weather System")
        st.write("Logged in as: " + user["full_name"])
        st.divider()
        menu = st.radio(
            "Navigation",
            ["Dashboard Overview", "Dataset", "Rain Prediction", "Weather Analytics", "About Project"],
        )
        st.divider()
        if st.button("Logout", use_container_width=True):
            st.session_state["logged_in"] = False
            st.session_state["user"] = None
            st.rerun()

    st.title("Weather Forecasting & Rain Prediction System")
    st.divider()

    cities = sorted(df["city"].unique())

    if menu == "Dashboard Overview":
        selected_city = st.selectbox("Select City", cities)
        city_df = df[df["city"] == selected_city]
        latest = city_df.sort_values("date").iloc[-1]

        st.subheader(selected_city + " (" + latest["region"] + ") - Latest Reading")
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Avg Temperature", str(round(latest["tavg"], 1)) + " C")
        c2.metric("Humidity", str(round(latest["humidity"], 1)) + "%")
        c3.metric("Wind Speed", str(round(latest["wspd"], 1)) + " km/h")
        c4.metric("Pressure", str(round(latest["pressure"], 1)) + " hPa")

        st.subheader("Average Weather by City (from dataset)")
        # groupby + mean, same as used in the EDA notebook
        city_summary = df.groupby("city").agg(
            avg_temp=("tavg", "mean"),
            avg_humidity=("humidity", "mean"),
            total_rainfall=("prcp", "sum"),
        ).round(1).reset_index()
        st.dataframe(city_summary, use_container_width=True, hide_index=True)

    elif menu == "Dataset":
        st.subheader("Pakistan Historical Weather Dataset")
        st.write("Source: Kaggle - Pakistan Historical Weather Data (2000-2024)")

        c1, c2, c3 = st.columns(3)
        c1.metric("Total Rows", df.shape[0])
        c2.metric("Total Columns", df.shape[1])
        c3.metric("Cities Covered", df["city"].nunique())

        st.write("Sample Data")
        st.dataframe(df.head(50), use_container_width=True, hide_index=True)

        st.write("Summary Statistics")
        st.dataframe(df.describe(), use_container_width=True)

    elif menu == "Rain Prediction":
        st.subheader("Rain Prediction Simulator")
        preset = st.selectbox("Select City Preset", ["Custom"] + cities)

        seasons = ["Winter", "Spring", "Summer", "Autumn"]

        if preset != "Custom":
            d = df[df["city"] == preset].sort_values("date").iloc[-1]
            h_val, c_val = float(d["humidity"]), float(d["cloud_cover"])
            p_val, w_val = float(d["pressure"]), float(d["wspd"])
            s_val = d["season"]
        else:
            h_val, c_val = 75.0, 70.0
            p_val, w_val = 1006.0, 15.0
            s_val = "Summer"

        s_idx = seasons.index(s_val) if s_val in seasons else 0

        col1, col2 = st.columns(2)
        with col1:
            humidity = st.slider("Humidity (%)", 0.0, 100.0, h_val)
            cloud_cover = st.slider("Cloud Cover (%)", 0.0, 100.0, c_val)
        with col2:
            pressure = st.number_input("Pressure (hPa)", 900.0, 1050.0, p_val)
            wspd = st.slider("Wind Speed (km/h)", 0.0, 100.0, w_val)
        season = st.selectbox("Season", seasons, index=s_idx)

        if st.button("Predict Rain", type="primary", use_container_width=True):
            will_rain, chance, reasons = predict_rain(humidity, cloud_cover, pressure, wspd, season)
            st.divider()

            if will_rain:
                st.success("Rain Expected (Probability: " + str(chance) + "%)")
            else:
                st.info("No Rain Expected (Probability: " + str(chance) + "%)")

            st.progress(chance / 100)
            st.write("Reasons:")
            for r in reasons:
                st.write("- " + r)

    elif menu == "Weather Analytics":
        st.subheader("Weather Analytics")

        avg_temp = df.groupby("city")["tavg"].mean().reset_index()
        fig1 = px.bar(avg_temp, x="city", y="tavg", color="city", title="Average Temperature (C) by City")
        st.plotly_chart(fig1, use_container_width=True)

        total_rain = df.groupby(["city", "region"])["prcp"].sum().reset_index()
        fig2 = px.bar(total_rain, x="city", y="prcp", color="region", title="Total Rainfall (mm) by City")
        st.plotly_chart(fig2, use_container_width=True)

        fig3 = px.scatter(df.sample(2000, random_state=1), x="humidity", y="prcp", color="city",
                           title="Humidity vs Rainfall (sample of 2000 rows)")
        st.plotly_chart(fig3, use_container_width=True)

    elif menu == "About Project":
        st.subheader("About Project")
        col1, col2 = st.columns(2)

        with col1:
            st.info(
                "Student Information\n\n"
                "- Name: M Jameel Ur Rehman\n"
                "- MIS ID: 47768\n"
                "- Program: BSAI (3rd Semester, Section 3D)\n"
                "- Department: Software Engineering\n"
                "- University: FUUAST, Islamabad"
            )

        with col2:
            st.success(
                "Course Details\n\n"
                "- Subject: Programming for AI\n"
                "- Assignment: Assignment #2\n"
                "- Submitted To: Miss Izza Yaqoob\n"
                "- Dataset: Pakistan Historical Weather Data (Kaggle, 2000-2024)\n"
                "- Problem Type: Classification (rainfall_intensity)\n"
                "- Language: Python (Streamlit, Pandas, NumPy, SQLite, Plotly)"
            )
