from generation import answer
from retrieval import load_index, retrieve

if __name__ == "__main__":
    chunks, embeddings = load_index()
    question = input("Ta question : ")
    results = retrieve(question, chunks, embeddings)
    print(answer(question, results))