import pandas as pd
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]


# -------------------------
# RAW DATA
# -------------------------

DATA_PATH = ROOT / "data" / "online_retail_ii.parquet"


def load_data():

    return pd.read_parquet(DATA_PATH)



# -------------------------
# PIPELINE OUTPUT
# -------------------------

JSON_PATH = ROOT / "docs" / "data" / "data.json"


def load_json():

    with open(JSON_PATH, "r") as f:
        return json.load(f)



# -------------------------
# FORECAST
# -------------------------

def load_forecast_data():

    data = load_json()

    return data.get(
        "forecast",
        {}
    )



# -------------------------
# CUSTOMER AI
# -------------------------

def load_customer_scores():

    data = load_json()

    return data.get(
        "customers",
        {}
    )



# -------------------------
# RECOMMENDER
# -------------------------

def load_recommendations():

    data = load_json()

    return data.get(
        "recommender",
        {}
    )