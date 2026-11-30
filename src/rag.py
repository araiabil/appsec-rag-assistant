from src.config import TOP_K
from src.embeddings import embed_query
from src.llm_client import chat
from src.vector_store import search

SYSTEM_PROMPT = """You are an Application Security assistant.
Answer the user's question using ONLY the knowledge-base documents provided in the context.
- Cite the documents you use with their numbers, e.g. [1], [2].
- If the context does not contain the answer, say that the knowledge base does not cover it,
  and give only general, safe guidance clearly labeled as such.
- Be concise and practical. Include concrete prevention steps when relevant."""


def retrieve(question: str, top_k: int = TOP_K):
    """Step 8a-b: embed the question and search the vector DB."""
    query_vector = embed_query(question)
    return search(query_vector, top_k)


def build_context(hits) -> str:
    blocks = []
    for i, h in enumerate(hits, start=1):
        p = h.payload
        blocks.append(
            f"[{i}] {p['title']} | {p['owasp_category']} | {p['cwe']} | severity: {p['severity']}\n"
            f"{p['text']}"
        )
    return "\n\n".join(blocks)


def answer(question: str, top_k: int = TOP_K) -> tuple[str, list]:
    """Step 8c: pass the original question and retrieved docs in ONE context window."""
    hits = retrieve(question, top_k)
    context = build_context(hits)
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {
            "role": "user",
            "content": f"Context documents:\n{context}\n\n---\nUser question: {question}",
        },
    ]
    return chat(messages), hits
