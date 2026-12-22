import ollama

LANGUAGE_MODEL = "ministral-3:3b"

SYSTEM_PROMPT = """Tu réponds à des questions sur les règles du football.
Utilise uniquement les extraits du règlement ci-dessous. N'ajoute aucune information.
Cite la page utilisée, sous la forme (page 12).
Si la réponse n'est pas dans les extraits, réponds seulement : « Je ne trouve pas la réponse dans le règlement. »

Extraits :
{context}"""


def answer(question, results):
    context = "\n\n".join(f"[page {c['page']}]\n{c['text']}" for c, _ in results)
    response = ollama.chat(
        model=LANGUAGE_MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT.format(context=context)},
            {"role": "user", "content": question},
        ],
        options={"temperature": 0, "num_ctx": 4096},
    )
    return response.message.content

