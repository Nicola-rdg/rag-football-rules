import json
from pathlib import Path

import numpy as np
from sentence_transformers import SentenceTransformer

ROOT = Path(__file__).resolve().parents[1]
INDEX_DIR = ROOT / "data" / "processed"
EMBEDDING_MODEL = "intfloat/multilingual-e5-small"


def load_index():
    embeddings = np.load(INDEX_DIR / "embeddings.npy")
    with open(INDEX_DIR / "passages.json", encoding="utf-8") as f:
        passages = json.load(f)
    return passages, embeddings

def retrieve(query, chunks, embeddings, top_n=5):
    model = SentenceTransformer(EMBEDDING_MODEL)
    query_embedding = model.encode("query: " + query, normalize_embeddings=True)
    scores = embeddings @ query_embedding
    top_idx = np.argsort(-scores)[:top_n]
    return [(chunks[i], float(scores[i])) for i in top_idx]


if __name__ == "__main__":
    chunks, embeddings = load_index()
    for chunk, score in retrieve("Quand un joueur est-il hors-jeu ?", chunks, embeddings):
        print(chunk["page"], round(score, 3))