# retriever.py
from embedder import model, collection
from rank_bm25 import BM25Okapi
from sentence_transformers import CrossEncoder
from storage import get_chunks

DISTANCE_THRESHOLD = 1.0
RERANK_TOP_N = 10
FINAL_TOP_N = 3

reranker = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")

def tokenize(text: str) -> list[str]:
    return text.lower().split()

def semantic_search(question: str, n_results: int = RERANK_TOP_N) -> list[tuple[str, float]]:
    question_embedding = model.encode(question).tolist()
    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=n_results,
        include=["documents", "distances"]
    )
    documents = results["documents"][0]
    distances = results["distances"][0]
    return [(doc, dist) for doc, dist in zip(documents, distances)]

def keyword_search(question: str, n_results: int = RERANK_TOP_N) -> list[tuple[str, float]]:
    all_chunks = get_chunks()
    tokenized_chunks = [tokenize(chunk) for chunk in all_chunks]
    bm25 = BM25Okapi(tokenized_chunks)
    tokenized_question = tokenize(question)
    scores = bm25.get_scores(tokenized_question)
    top_indices = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)[:n_results]
    return [(all_chunks[i], scores[i]) for i in top_indices]

def rerank(question: str, chunks: list[str]) -> list[str]:
    pairs = [(question, chunk) for chunk in chunks]
    scores = reranker.predict(pairs)
    ranked = sorted(zip(chunks, scores), key=lambda x: x[1], reverse=True)
    return [chunk for chunk, score in ranked[:FINAL_TOP_N]]

def retrieve(question: str) -> list[str]:
    semantic_results = semantic_search(question)
    keyword_results = keyword_search(question)

    seen = set()
    combined = []

    for doc, score in semantic_results:
        if doc not in seen:
            seen.add(doc)
            combined.append(doc)

    for doc, score in keyword_results:
        if doc not in seen:
            seen.add(doc)
            combined.append(doc)

    relevant = [doc for doc in combined if doc in [d for d, _ in semantic_results if _ < DISTANCE_THRESHOLD]]

    if not relevant:
        relevant = combined[:RERANK_TOP_N]

    return rerank(question, relevant)