import streamlit as st
import requests

# Page configuration
st.set_page_config(
    page_title="Iris Species Predictor",
    page_icon="🌸",
    layout="centered"
)

# Title
st.title("🌸 Iris Species Prediction")
st.write("Enter the measurements of the iris flower and click **Predict**.")

# Input fields
sepal_length = st.number_input(
    "Sepal Length (cm)",
    min_value=0.0,
    max_value=10.0,
    value=5.1,
    step=0.1
)

sepal_width = st.number_input(
    "Sepal Width (cm)",
    min_value=0.0,
    max_value=10.0,
    value=3.5,
    step=0.1
)

petal_length = st.number_input(
    "Petal Length (cm)",
    min_value=0.0,
    max_value=10.0,
    value=1.4,
    step=0.1
)

petal_width = st.number_input(
    "Petal Width (cm)",
    min_value=0.0,
    max_value=10.0,
    value=0.2,
    step=0.1
)

# Predict button
if st.button("Predict Species"):

    payload = {
        "sepal_length": sepal_length,
        "sepal_width": sepal_width,
        "petal_length": petal_length,
        "petal_width": petal_width
    }

    try:
        response = requests.post(
         "http://127.0.0.1:8000/predict",
        json=payload
          )

        if response.status_code == 200:
            result = response.json()

            st.success("Prediction Successful!")

            st.subheader("Prediction Result")
            st.write(f"**Predicted Class:** {result['predicted_class']}")
            st.write(f"**Species:** 🌼 {result['species'].capitalize()}")

        else:
            st.error(f"API Error: {response.text}")

    except requests.exceptions.ConnectionError:
        st.error("Cannot connect to the FastAPI server. Make sure it is running on http://127.0.0.1:8000")