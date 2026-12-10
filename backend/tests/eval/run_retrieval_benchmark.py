"""Retrieval benchmark on rag_eval.json: BM25 vs dense vs hybrid, plus the similarity gate.

No LLM calls and no reranker. Run from backend/:
    PYTHONPATH=. .venv/bin/python tests/eval/run_retrieval_benchmark.py
"""

import json
import time
from pathlib import Path

from langchain_community.retrievers import BM25Retriever
from langchain_core.documents import Document

from app.core.config import get_settings
from app.harness.rag.retriever import CorpusRetriever, tokenize

EVAL = Path(__file__).with_name("rag_eval.json")
THRESHOLDS = (0.35, 0.45, 0.50)


def phrase_hit(row: dict, doc: Document) -> bool:
    return any(
        g["source"] == doc.metadata["source"] and g["phrase"].lower() in doc.page_content.lower()
        for g in row["gold"]
    )


def source_hit(row: dict, doc: Document) -> bool:
    return any(g["source"] == doc.metadata["source"] for g in row["gold"])


def page_hit(row: dict, doc: Document) -> bool:
    return phrase_hit(row, doc) and any(g["page"] == doc.metadata["page"] for g in row["gold"])


def main() -> None:
    settings = get_settings()
    retriever = CorpusRetriever(settings)
    chunks = list(retriever.store.docstore._dict.values())
    bm25 = BM25Retriever.from_documents(chunks, k=settings.rag_candidates, preprocess_func=tokenize)
    k = settings.rag_top_k

    rows = json.loads(EVAL.read_text(encoding="utf-8"))
    positives = [r for r in rows if r["kind"] == "positive"]
    negatives = [r for r in rows if r["kind"] == "negative"]
    n = len(positives)

    modes = {
        "bm25": lambda q: bm25.invoke(q)[:k],
        "dense": lambda q: retriever.store.similarity_search(q, k=k),
        "hybrid": lambda q: retriever.hybrid.invoke(q)[:k],
    }
    print(f"chunks={len(chunks)} positives={n} negatives={len(negatives)} top_k={k}")
    for name, search in modes.items():
        results = [(row, search(row["input"])) for row in positives]
        scores = []
        for label, hit, cut in (("phrase@1", phrase_hit, 1), ("phrase@k", phrase_hit, k),
                                ("source@k", source_hit, k), ("page@k", page_hit, k)):
            found = sum(any(hit(row, d) for d in docs[:cut]) for row, docs in results)
            scores.append(f"{label}={found}/{n}")
        print(f"  {name:7s} " + "  ".join(scores))

    start = time.perf_counter()
    for row in positives * 5:
        retriever.retrieve(row["input"])
    print(f"retrieve: {(time.perf_counter() - start) / (n * 5) * 1000:.0f} ms per question")

    positive_scores = [retriever.top_similarity(r["input"]) for r in positives]
    negative_scores = [retriever.top_similarity(r["input"]) for r in negatives]
    for threshold in THRESHOLDS:
        kept = sum(s >= threshold for s in positive_scores)
        passed = sum(s >= threshold for s in negative_scores)
        print(f"  gate {threshold:.2f}: positives kept {kept}/{n}, negatives passed {passed}/{len(negatives)}")


if __name__ == "__main__":
    main()
