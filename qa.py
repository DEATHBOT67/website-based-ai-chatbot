import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")


def answer_question(question, db, top_k=3):
    query_embedding = model.encode([question], convert_to_numpy=True)

    similarities = cosine_similarity(query_embedding, db["embeddings"])[0]

    top_indices = np.argsort(similarities)[-top_k:][::-1]

    if similarities[top_indices[0]] < 0.3:
        return "The answer is not available on the provided website."

    context = "\n".join(db["texts"][i] for i in top_indices)

    return context

