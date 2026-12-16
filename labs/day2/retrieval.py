"""Retrieval for the Day 2 lab. Parts marked EXERCISE are yours to write.

Keyword search is provided. Dense search uses the local embedding model in labs/day2/embedder.py
(it ships inside the repo; nothing is downloaded). The permission filter must
sit INSIDE search(), before ranking: a prompt that says "do not reveal" is not a control (deck slides 20 and 21).
"""
from demos.day2.fusion import rrf


def _words(text: str) -> set[str]:
    return set(text.lower().replace(",", " ").replace(".", " ").split())


def keyword_search(query: str, chunks: list[dict], k: int = 5) -> list[dict]:
    """Provided: rank chunks by how many query words they contain."""
    q = _words(query)
    scored = [(len(q & _words(c["text"])), c) for c in chunks]
    ranked = sorted([s for s in scored if s[0] > 0], key=lambda s: -s[0])
    return [c for _, c in ranked[:k]]


def dense_search(query: str, chunks: list[dict], k: int = 5) -> list[dict]:
    """EXERCISE 2: rank chunks by cosine similarity to the embedded query."""
    if not chunks:
        return []
    from labs.day2.embedder import cosine, embed

    vectors = embed([query] + [c["text"] for c in chunks])
    query_vector = vectors[0]
    scored = [(cosine(query_vector, vector), index, c) for index, (c, vector) in enumerate(zip(chunks, vectors[1:]))]
    scored.sort(key=lambda item: (-item[0], item[1]))
    return [item[2] for item in scored[:k]]


def hybrid_search(query: str, chunks: list[dict], k: int = 5) -> list[dict]:
    """Provided: fuse keyword and dense rankings with Reciprocal Rank Fusion."""
    keyword = [c["id"] for c in keyword_search(query, chunks, k)]
    dense = [c["id"] for c in dense_search(query, chunks, k)]
    by_id = {c["id"]: c for c in chunks}
    return [by_id[i] for i, _ in rrf(keyword, dense)][:k]


def search(query: str, chunks: list[dict], roles: set[str], k: int = 5) -> list[dict]:
    """EXERCISE 3: filter by permissions before keyword ranking."""
    allowed = [c for c in chunks if roles.intersection(set(c.get("roles", [])))]
    return keyword_search(query, allowed, k)
