import pickle
import numpy as np
from sentence_transformers import SentenceTransformer

MODEL_NAME = "all-MiniLM-L6-v2"
DB_PATH = "vector_store.pkl"

model = SentenceTransformer(MODEL_NAME)


def create_vector_db(chunks):
    texts = [c["text"] for c in chunks]
    metadata = [c["metadata"] for c in chunks]

    embeddings = model.encode(texts, convert_to_numpy=True)

    db = {
        "embeddings": embeddings,
        "texts": texts,
        "metadata": metadata,
    }

    with open(DB_PATH, "wb") as f:
        pickle.dump(db, f)

    return db


def load_vector_db():
    with open(DB_PATH, "rb") as f:
        return pickle.load(f)
