import pymupdf

def load_dataset(path="data/raw/lois-du-jeu-2026-27.pdf"):
    doc = pymupdf.open(path)
    dataset = []
    for i, page in enumerate(doc, start=1):
        text = page.get_text()
        if len(text.split()) > 20 :
            dataset.append({"page" : i, "text" : text})
    return dataset