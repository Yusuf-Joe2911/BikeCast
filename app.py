import streamlit as st
import pandas as pd
import joblib

model = joblib.load("model.pkl")
model_features = joblib.load("model_features.pkl")
categories = joblib.load("categories.pkl")


st.set_page_config(
    page_title="BikeCast",
    page_icon="🚲",
    layout="wide"
)

st.title("🚲 BikeCast")
st.subheader("Bike Rental Demand Predictor")

st.write(
    "Predict hourly bike rental demand using "
    "weather and time information."
)

st.divider()


col1, col2 = st.columns(2)

with col1:
    st.header("Time & Calendar")

    year = st.selectbox("Year", [2011, 2012])

    month = st.slider("Month", 1, 12, 6)

    hour = st.slider("Hour", 0, 23, 17)

    season = st.selectbox(
        "Season", categories["season"]
    )

    weekday = st.selectbox(
        "Weekday", categories["weekday"]
    )

    holiday = st.checkbox("Public Holiday")

    workingday = int(
        weekday not in ["Sat", "Sun"]
        and not holiday
    )

with col2:
    st.header("Weather Conditions")

    weather = st.selectbox(
        "Weather", categories["weather"]
    )

    temp_c = st.slider(
        "Temperature (°C)", -7.06, 37.12, 25.0
    )

    humidity_pct = st.slider(
        "Humidity (%)", 10, 100, 45
    )

    windspeed = st.slider(
        "Wind Speed", 0.0, 57.0, 12.0
    )


    input_data = pd.DataFrame({
    "season": [season],
    "year": [year],
    "month": [month],
    "hour": [hour],
    "weekday": [weekday],
    "holiday": [int(holiday)],
    "workingday": [workingday],
    "weather": [weather],
    "temp_c": [temp_c],
    "humidity_pct": [humidity_pct],
    "windspeed": [windspeed]
})

for col in categories:
    input_data[col] = pd.Categorical(
        input_data[col],
        categories=categories[col]
    )

input_encoded = pd.get_dummies(
    input_data,
    columns=list(categories.keys()),
    drop_first=True
)

input_encoded = input_encoded.reindex(
    columns=model_features,
    fill_value=0
)


st.divider()

if st.button(
    "Predict Rental Demand",
    type="primary",
    use_container_width=True
):
    prediction = model.predict(input_encoded)[0]

    predicted_bikes = max(0, round(prediction))

    st.success("Prediction completed successfully!")

    st.metric(
        label="Estimated Hourly Bike Rentals",
        value=f"{predicted_bikes} bikes"
    )

    st.caption(
        "This prediction is an estimate based "
        "on historical rental data."
    )


    st.divider()

st.caption(
    "BikeCast | Quantum AI Final Project | "
    "Powered by Linear Regression"
)


