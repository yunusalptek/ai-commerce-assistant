import pandas as pd
import numpy as np

from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

products_df = pd.read_csv("data/products.csv")

embeddings = np.load(
    "data/product_embeddings.npy"
)

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

def retrieve_products(
        query: str,
        top_k: int = 5
):
    query_embedding = model.encode([query])

    scores = cosine_similarity(
        query_embedding,
        embeddings
    )[0]

    top_indices = scores.argsort()[-top_k:][::-1]

    results = products_df.iloc[top_indices].copy()

    results["similarity_score"] = scores[top_indices]

    return results.to_dict(
        orient = "records"
    )