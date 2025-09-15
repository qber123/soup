import pandas as pd  
import psycopg2
from utils.transformer import year_to_old, year_feature_names
from sklearn.preprocessing import FunctionTransformer
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import FunctionTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.preprocessing import OrdinalEncoder
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.pipeline import Pipeline
import joblib
from dotenv import load_dotenv
import os

load_dotenv()

conn = psycopg2.connect(dbname=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=os.getenv("DB_PORT"))

df = pd.read_sql("SELECT * FROM parced_data;", conn)

X = df[["year", "body", "condition", "engine_capacity", "fuel_type", "gearbox", "mileage"]]
y = df["price"]


year_transformer = FunctionTransformer(
    year_to_old,
    feature_names_out=year_feature_names
)


preprocessor = ColumnTransformer([
    ("mileage_fill", SimpleImputer(strategy="constant", fill_value=0), ["mileage"]),
    ("engine_capacity_fill", SimpleImputer(strategy="mean"), ["engine_capacity"]),
    ("year_to_years_old", year_transformer, ["year"]),
    ("one_hot_encoding", OneHotEncoder(handle_unknown="ignore"), ["body", "fuel_type", "gearbox"]),
    ("condition_encoding", OrdinalEncoder(categories=[["Б/у", "новый"]]), ["condition"])
    ], remainder="passthrough")

model = GradientBoostingRegressor(learning_rate=0.05, max_depth=3, min_samples_split=5, n_estimators=100)

regressor = Pipeline(steps=[
    ("preprocessor", preprocessor),
    ("model", model)
    ])

regressor.fit(X, y)

joblib.dump(regressor, "models/model.pkl")