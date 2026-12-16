import pandas as pd
import json
from pathlib import Path


# -------------------------
# RAW DATA
# -------------------------

DATA_PATH = Path(
    "data/online_retail_ii.parquet"
)


def load_data():

    return pd.read_parquet(
        DATA_PATH
    )



# -------------------------
# ML PIPELINE OUTPUT
# -------------------------

JSON_PATH = Path(
    "docs/data/data.json"
)


def load_json():

    if not JSON_PATH.exists():
        return {}

    with open(
        JSON_PATH,
        "r"
    ) as f:
        return json.load(f)



# -------------------------
# FORECAST OUTPUT
# -------------------------

def load_forecast():

    data = load_json()

    return data.get(
        "forecast",
        {}
    )



# -------------------------
# CUSTOMER MODEL OUTPUT
# -------------------------

def load_customer_model():

    data = load_json()

    return data.get(
        "customers",
        {}
    )



# -------------------------
# RECOMMENDER OUTPUT
# -------------------------

def load_recommender():

    data = load_json()

    return data.get(
        "recommender",
        {}
    )