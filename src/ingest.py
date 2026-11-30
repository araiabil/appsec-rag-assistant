import json
from pathlib import Path

from src.config import DATA_PATH
from src.embeddings import embed_texts
from src.vector_store import count, recreate_collection, upsert_chunks


def chunk_text(text: str, max_chars: int = 500, overlap: int = 80) -> list[str]:
    """Character-based chunking with overlap. Short entries stay whole."""
    text = text.strip()
    if len(text) <= max_chars:
        return [text]
    chunks, start = [], 0
    while start < len(text):
        end = min(start + max_chars, len(text))
        chunks.append(text[start:end])
        if end == len(text):
            break
        start = end - overlap
    return chunks


def build_chunks(records: list[dict]) -> list[dict]:
    chunks = []
    for rec in records:
        for n, part in enumerate(chunk_text(rec["text"])):
            # Prepend the title so the embedding carries topic context.
            embed_input = f"{rec['title']}. {part}"
            chunks.append({
                "embed_input": embed_input,
                "payload": {
                    "doc_id": rec["id"],
                    "chunk_no": n,
                    "title": rec["title"],
                    "owasp_category": rec.get("owasp_category", ""),
                    "cwe": rec.get("cwe", ""),
                    "severity": rec.get("severity", ""),
                    "source": rec.get("source", ""),
                    "tags": rec.get("tags", []),
                    "text": part,
                },
            })
    return chunks


def main() -> None:
    records = json.loads(Path(DATA_PATH).read_text(encoding="utf-8"))
    chunks = build_chunks(records)
    print(f"Loaded {len(records)} documents -> {len(chunks)} chunks")

    vectors = embed_texts([c["embed_input"] for c in chunks])
    print(f"Created {len(vectors)} vectors of size {len(vectors[0])}")

    recreate_collection()
    upsert_chunks(
        ids=list(range(len(chunks))),
        vectors=vectors,
        payloads=[c["payload"] for c in chunks],
    )
    print(f"Upserted. Points in collection: {count()}")


if __name__ == "__main__":
    main()
