import json
from pathlib import Path

from retrieval import load_index, retrieve

ROOT = Path(__file__).resolve().parents[1]
QUESTIONS_PATH = ROOT / "data" / "questions.json"


def score(question, pages, chunks, embeddings, top_n):
    results = retrieve(question, chunks, embeddings, top_n)
    found = [chunk["page"] for chunk, _ in results]
    good = [p for p in found if p in pages]  # pages attendues qui sont dans found
    print("OK " if good else "RATÉ", question, "attendu", pages, "trouvé", found)

    hit = len(good) > 0  # vrai si au moins une page attendue est trouvée
    recall = len(good) / len(pages)  # part des pages attendues qui sont trouvées
    precision = len(good) / len(found)  # part des pages trouvées qui sont attendues
    return hit, recall, precision


def print_scores(name, scores, top_n):
    n = len(scores)
    hits = sum(hit for hit, _, _ in scores)
    recall = sum(r for _, r, _ in scores) / n
    precision = sum(p for _, _, p in scores) / n
    print(f"{name} : bonne page dans les {top_n} premiers {hits}/{n}, recall {recall:.2f}, precision {precision:.2f}")


def evaluate(top_n=5):
    chunks, embeddings = load_index()
    with open(QUESTIONS_PATH, encoding="utf-8") as f:
        questions = json.load(f)
    questions = [q for q in questions if q["pages"]]

    question_scores = []
    variant_scores = []
    for q in questions:
        question_scores.append(score(q["question"], q["pages"], chunks, embeddings, top_n))
        for variant in q["variants"]:
            variant_scores.append(score(variant, q["pages"], chunks, embeddings, top_n))

    print_scores("Questions", question_scores, top_n)
    print_scores("Variantes", variant_scores, top_n)


if __name__ == "__main__":
    evaluate()