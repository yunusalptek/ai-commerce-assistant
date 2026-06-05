from retrieval import retrieve_products
from prompts import build_prompt

query = "I need furniture for a small apartment"

products = retrieve_products(query)

prompt = build_prompt(
    query,
    products
)

print(prompt)