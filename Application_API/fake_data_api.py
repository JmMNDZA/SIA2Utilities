import random

import pandas as pd
import requests

API_URL = "https://randomuser.me/api/"

JOBS = ["Engineer", "Teacher", "Nurse", "Accountant", "Designer", "Developer", "Chef", "Driver"]
RACES = ["Asian", "Black", "White", "Hispanic", "Other"]
LANGUAGES = ["English", "Filipino", "Spanish", "Mandarin", "French", "Japanese"]


def fetch_users(rows):
    params = {"results": rows, "inc": "name,gender,email,location,dob"}
    resp = requests.get(API_URL, params=params, timeout=15)
    resp.raise_for_status()
    return resp.json()["results"]


def generate(fields, rows):
    users = fetch_users(rows)
    builders = {
        "id":         lambda i, u: i + 1,
        "first_name": lambda i, u: u["name"]["first"],
        "last_name":  lambda i, u: u["name"]["last"],
        "age":        lambda i, u: u["dob"]["age"],
        "gender":     lambda i, u: u["gender"].capitalize(),
        "email":      lambda i, u: u["email"],
        "city":       lambda i, u: u["location"]["city"],
        "job":        lambda i, u: random.choice(JOBS),
        "race":       lambda i, u: random.choice(RACES),
        "language":   lambda i, u: random.choice(LANGUAGES),
    }
    data = [{f: builders[f](i, u) for f in fields} for i, u in enumerate(users)]
    return pd.DataFrame(data)


def export(df, path):
    if path.endswith(".csv"):
        df.to_csv(path, index=False)
    elif path.endswith(".xlsx"):
        df.to_excel(path, index=False)
    elif path.endswith(".json"):
        df.to_json(path, orient="records", indent=2)