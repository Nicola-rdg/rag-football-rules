import json
from pathlib import Path

from retrieval import load_index, retrieve

ROOT = Path(__file__).resolve().parents[1]
QUESTIONS_PATH = ROOT / "data" / "questions.json"


def evaluate(top_n=5):
    chunks, embeddings = load_index()
    with open(QUESTIONS_PATH, encoding="utf-8") as f:
        questions = json.load(f)
    questions = [q for q in questions if q["pages"]]

    hits = 0
    for q in questions:
        results = retrieve(q["question"], chunks, embeddings, top_n)
        found = [chunk["page"] for chunk, _ in results]
        ok = any(p in found for p in q["pages"])  # vrai si au moins une page attendue est dans found
        hits += ok
        print("OK " if ok else "RATÉ", q["question"], "attendu", q["pages"], "trouvé", found)

    print(f"Bonne page dans les {top_n} premiers : {hits}/{len(questions)}")


if __name__ == "__main__":
    evaluate()