from retrieval import retrieve_products
from prompts import format_products

products = retrieve_products(
    "small apartment furniture"
)

context = format_products(products)

print(context)