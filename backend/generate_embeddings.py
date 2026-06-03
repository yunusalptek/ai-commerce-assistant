import pandas as pd

products_df = pd.read_csv("data/products.csv")

products_df["embedding_text"] = (
    products_df["name"] + " " +
    products_df["category"] + " " +
    products_df["style"] + " " +
    products_df["description"]
)

from sentence_transformers import SentenceTransformer

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

embeddings = model.encode(
    products_df["embedding_text"].tolist()
)

import numpy as np

np.save(
    "data/product_embeddings.npy",
    embeddings
)