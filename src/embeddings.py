from functools import lru_cache

from sentence_transformers import SentenceTransformer

from src.config import EMBED_MODEL


@lru_cache(maxsize=1)
def _get_model() -> SentenceTransformer:
    return SentenceTransformer(EMBED_MODEL)


def embed_texts(texts: list[str]) -> list[list[float]]:
    """Create normalized embedding vectors for a batch of texts."""
    vectors = _get_model().encode(texts, normalize_embeddings=True, show_progress_bar=False)
    return vectors.tolist()


def embed_query(text: str) -> list[float]:
    """Embed a single user question with the same model used for documents."""
    return embed_texts([text])[0]


if __name__ == "__main__":
    v = embed_query("How do I prevent SQL injection?")
    print("Vector size:", len(v))
