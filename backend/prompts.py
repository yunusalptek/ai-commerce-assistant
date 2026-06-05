def format_products(products):

    product_context = ""

    for product in products:

        product_context += f"""
Product Name: {product["name"]}
Category: {product["category"]}
Price: ${product["price"]}
Style: {product["style"]}
Material: {product["material"]}
Description: {product["description"]}
URL: {product["product_url"]}

"""
        return product_context
    
def build_prompt(
        user_query,
        products
):
    
    product_context = format_products(products)

    prompt = f"""
You are an AI furniture shopping assistant.

Your job is to help customers find furniture products.

IMPORTANT RULES:
- Only recommend products provided below.
- Do not invent products.
- Do not invent prices.
- Do not invent specifications.
- If none of the products fit the request, explain why.

Available Products:

{product_context}

Customer Question:

{user_query}

Provide a helpful recommendation.
"""
    return prompt