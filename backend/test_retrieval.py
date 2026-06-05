from retrieval import retrieve_products

results = retrieve_products(
    "small apartment furniture"
)

for product in results:
    print(product["name"])