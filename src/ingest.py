
import ollama
import faiss
import numpy as np
import json
from pypdf import PdfReader
from pathlib import Path

# Project folders
PROJECT_DIR = Path(__file__).resolve().parent.parent
REPORTS_DIR = PROJECT_DIR / "data" / "reports"
DB_DIR = PROJECT_DIR / "faiss_db"

DB_DIR.mkdir(exist_ok=True)

INDEX_PATH = DB_DIR / "climate.index"
METADATA_PATH = DB_DIR / "metadata.json"


def split_text(text, chunk_size=1000, overlap=150):
    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        start += chunk_size - overlap

    return chunks


documents = []
metadata = []
embeddings = []

# Read PDF reports
pdf_files = list(REPORTS_DIR.glob("*.pdf"))

if not pdf_files:
    print("No PDF files found in data/reports.")

else:
    for pdf_path in pdf_files:

        print("Reading:", pdf_path.name)

        reader = PdfReader(str(pdf_path))

        for page_number, page in enumerate(reader.pages, start=1):

            text = page.extract_text()

            if not text:
                continue

            chunks = split_text(text)

            for chunk in chunks:

                result = ollama.embed(
                    model="nomic-embed-text",
                    input=chunk
                )

                embedding = result["embeddings"][0]

                documents.append(chunk)

                metadata.append({
                    "source": pdf_path.name,
                    "page": page_number
                })

                embeddings.append(embedding)


    if embeddings:

        # Convert embeddings to NumPy array
        vectors = np.array(
            embeddings,
            dtype="float32"
        )

        # Normalise vectors for cosine similarity
        faiss.normalize_L2(vectors)

        # Create FAISS index
        dimension = vectors.shape[1]

        index = faiss.IndexFlatIP(dimension)

        index.add(vectors)

        # Save index
        faiss.write_index(index, str(INDEX_PATH))

        # Save document text and metadata
        with open(METADATA_PATH, "w", encoding="utf-8") as file:

            json.dump(
                {
                    "documents": documents,
                    "metadata": metadata
                },
                file,
                ensure_ascii=False,
                indent=2
            )

        print("Document ingestion completed.")
        print("Total chunks:", len(documents))

    else:
        print("No readable text found in the PDF files.")




