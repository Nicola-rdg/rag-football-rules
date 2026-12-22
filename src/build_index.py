import json
from pathlib import Path

import numpy as np
from sentence_transformers import SentenceTransformer

from chunking import load_dataset

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "data" / "processed"
EMBEDDING_MODEL = "intfloat/multilingual-e5-small"


def build_index():
    dataset = load_dataset()
    model = SentenceTransformer(EMBEDDING_MODEL)
    texts = ["passage: " + p["text"] for p in dataset]
    embeddings = model.encode(texts, normalize_embeddings=True, show_progress_bar=True)

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    np.save(OUT_DIR / "embeddings.npy", embeddings)
    with open(OUT_DIR / "passages.json", "w", encoding="utf-8") as f:
        json.dump(dataset, f, ensure_ascii=False, indent=2)
    print(embeddings.shape)


if __name__ == "__main__":
    build_index()