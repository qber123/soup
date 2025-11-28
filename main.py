from fastapi import FastAPI
import pandas as pd
import uvicorn
import joblib
from utils.transformer import year_to_old, year_feature_names
from schemas.car import CarFeatures


app = FastAPI()


@app.post("/model/")
def prediction(features: CarFeatures):
    
    model = joblib.load("models/model.pkl")

    try:
        data = pd.DataFrame([{
            "year": features.year,
            "body": features.body,
            "condition": features.condition,
            "engine_capacity": features.engine_capacity,
            "fuel_type": features.fuel_type,
            "gearbox": features.gearbox,
            "mileage": features.mileage
        }])
        
        prediction = model.predict(data)[0]
        return {"prediction": float(prediction)}

    except Exception as e:
        return {"error": str(e)}



if __name__ == "__main__":
    uvicorn.run("main:app", reload=True)