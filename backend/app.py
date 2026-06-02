import pandas as pd
from fastapi import FastAPI

print("APP.PY LOADED")

app = FastAPI()

@app.get("/")
def root():
    return {"message": "AI Commerce Assistant API"}

products_df = pd.read_csv("data/products.csv")

products_df["search_text"] = (
    products_df["name"].fillna("") + " " +
    products_df["category"].fillna("") + " " +
    products_df["style"].fillna("") + " " +
    products_df["description"].fillna("")
)

@app.get("/products")
def get_products():
    return products_df.to_dict(orient = "records")

@app.get("/search")
def search_products(q: str):

    results = products_df[
        products_df["search_text"].str.contains(
            q,
            case = False,
            na = False
        )
    ]

    return results.to_dict(orient = "records")