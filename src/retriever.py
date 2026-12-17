
import ollama
import faiss
import numpy as np
import json
from pathlib import Path

# Project paths
PROJECT_DIR = Path(__file__).resolve().parent.parent
DB_DIR = PROJECT_DIR / "faiss_db"

INDEX_PATH = DB_DIR / "climate.index"
METADATA_PATH = DB_DIR / "metadata.json"


def retrieve_documents(question, top_k=3):

    # Check that the database exists
    if not INDEX_PATH.exists() or not METADATA_PATH.exists():
        raise FileNotFoundError(
            "Database not found. Run ingest.py first."
        )

    # Load FAISS index
    index = faiss.read_index(str(INDEX_PATH))

    # Load document text and metadata
    with open(METADATA_PATH, "r", encoding="utf-8") as file:
        data = json.load(file)

    documents = data["documents"]
    metadata = data["metadata"]

    # Convert the question into an embedding
    result = ollama.embed(
        model="nomic-embed-text",
        input=question
    )

    query_vector = np.array(
        [result["embeddings"][0]],
        dtype="float32"
    )

    # Normalise for cosine similarity
    faiss.normalize_L2(query_vector)

    # Search for the most relevant passages
    scores, indices = index.search(query_vector, top_k)

    results = []

    for score, idx in zip(scores[0], indices[0]):

        if idx == -1:
            continue

        results.append({
            "text": documents[idx],
            "source": metadata[idx]["source"],
            "page": metadata[idx]["page"],
            "similarity": float(score)
        })

    return results


if __name__ == "__main__":

    question = input("Ask a question about your climate report: ")

    results = retrieve_documents(question)

    for number, result in enumerate(results, start=1):

        print(f"\n--- Result {number} ---")
        print("Source:", result["source"])
        print("Page:", result["page"])
        print("Similarity:", round(result["similarity"], 3))
        print("Text:", result["text"][:500])
