from qdrant_client import QdrantClient
from qdrant_client.models import Distance, PointStruct, VectorParams

from src.config import EMBED_DIM, QDRANT_COLLECTION, QDRANT_URL

client = QdrantClient(url=QDRANT_URL)


def recreate_collection() -> None:
    """Drop and create the collection so re-ingestion is idempotent."""
    if client.collection_exists(QDRANT_COLLECTION):
        client.delete_collection(QDRANT_COLLECTION)
    client.create_collection(
        collection_name=QDRANT_COLLECTION,
        vectors_config=VectorParams(size=EMBED_DIM, distance=Distance.COSINE),
    )


def upsert_chunks(ids: list[int], vectors: list[list[float]], payloads: list[dict]) -> None:
    points = [
        PointStruct(id=i, vector=v, payload=p)
        for i, v, p in zip(ids, vectors, payloads)
    ]
    client.upsert(collection_name=QDRANT_COLLECTION, points=points)


def search(query_vector: list[float], top_k: int):
    """Return the top-k scored points (each has .score and .payload)."""
    result = client.query_points(
        collection_name=QDRANT_COLLECTION,
        query=query_vector,
        limit=top_k,
        with_payload=True,
    )
    return result.points


def count() -> int:
    return client.count(collection_name=QDRANT_COLLECTION, exact=True).count
