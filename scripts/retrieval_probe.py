"""Zero-Groq retrieval probe: which chunks would each benchmark question get as context?

Repeats `core/rag.py` `query()` steps 0-1 exactly (FAISS similarity_search k=20, cross-encoder
re-rank, top 10) and records source file, page and a content hash for each chunk. No LLM call, no
network, no write to the index. Deterministic: two runs on the same index give identical output.
Golden mappings are not included (they are a separate, fixed block in front of the context).

Run inside the backend image, against the index volume, read-only, offline (PowerShell, from the
repo folder; Git Bash needs MSYS_NO_PATHCONV=1):

  docker run --rm --network none --user root `
    -v grc_command_center_grc-faiss:/app/faiss_index:ro `
    -v "${PWD}/scripts/retrieval_probe.py:/probe.py:ro" `
    -v "${PWD}/backend/tests/rag_benchmark.py:/bench.py:ro" `
    -v "<output folder>:/out" `
    --entrypoint python grc_command_center-backend:latest /probe.py /out/probe.json

To probe a backed-up index, mount the extracted backup folder at /app/faiss_index instead.
See docs/refactors/GDPR_Text_Layer_refactor.md (v14).
"""
import ast
import hashlib
import json
import sys
import warnings

warnings.filterwarnings("ignore")

from langchain_community.vectorstores import FAISS  # noqa: E402
from langchain_huggingface import HuggingFaceEmbeddings  # noqa: E402
from sentence_transformers import CrossEncoder  # noqa: E402


def benchmark_queries(path="/bench.py"):
    """QUERIES from rag_benchmark.py, read without importing it (it needs secrets at import)."""
    tree = ast.parse(open(path, encoding="utf-8").read())
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign) and any(getattr(t, "id", None) == "QUERIES" for t in node.targets):
            return ast.literal_eval(node.value)
    raise SystemExit("QUERIES not found")


def main(out_path):
    queries = benchmark_queries()
    store = FAISS.load_local("/app/faiss_index", HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2"),
                             allow_dangerous_deserialization=True)
    reranker = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")
    out = {}
    for i, q in enumerate(queries, 1):
        candidates = store.similarity_search(q, k=20)
        scores = reranker.predict([(q, d.page_content) for d in candidates])
        top = [d for _, d in sorted(zip(scores, candidates), key=lambda p: p[0], reverse=True)[:10]]
        out[i] = [{"src": d.metadata.get("source", "").rsplit("/", 1)[-1],
                   "page": d.metadata.get("page"),
                   "sha": hashlib.sha256(d.page_content.encode()).hexdigest()[:12]} for d in top]
    with open(out_path, "w") as f:
        json.dump(out, f, indent=1)
    print("probed", len(out), "questions")


if __name__ == "__main__":
    main(sys.argv[1])
