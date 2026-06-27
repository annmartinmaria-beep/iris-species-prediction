from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np

# Load model
model = joblib.load("iris_model.joblib")

# Species names
species = ["setosa", "versicolor", "virginica"]

app = FastAPI(
    title="Iris Species Prediction API",
    version="1.0"
)

class IrisInput(BaseModel):
    sepal_length: float
    sepal_width: float
    petal_length: float
    petal_width: float

@app.get("/")
def home():
    return {"message": "Iris Prediction API Running"}

@app.post("/predict")
def predict(data: IrisInput):

    features = np.array([
        [
            data.sepal_length,
            data.sepal_width,
            data.petal_length,
            data.petal_width
        ]
    ])

    prediction = model.predict(features)[0]

    return {
        "predicted_class": int(prediction),
        "species": species[prediction]
    }