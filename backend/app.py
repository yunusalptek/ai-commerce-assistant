import pandas as pd
from fastapi import FastAPI
from backend.retrieval import retrieve_products
from backend.prompts import build_prompt
from fastapi.middleware.cors import CORSMiddleware

print("APP.PY LOADED")

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins = [
        "http://localhost:3000",
    ],
    allow_credentials = True,
    allow_methods = ["*"],
    allow_headers = ["*"],
)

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

from dotenv import load_dotenv
import os

load_dotenv()

OPENAI_API_KEY = os.getenv(
    "OPENAI_API_KEY"
)

from openai import OpenAI

client = OpenAI(
    api_key = OPENAI_API_KEY
)

@app.get("/semantic-search")
def semantic_search(q: str):

    results = retrieve_products(q)

    return results

@app.get("/chat")
def chat(q: str):
    
    products = retrieve_products(q)

    prompt = build_prompt(
        q,
        products
    )

    response = client.responses.create(
        model = "gpt-4.1-mini",
        input = prompt
    )

    answer = response.output_text

    return {
        "answer": answer,
        "products": products
    }