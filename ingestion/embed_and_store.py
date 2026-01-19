import chromadb
from sentence_transformers import SentenceTransformer

from ingestion.scraper import scrape_pages
from ingestion.parser import clean_text
from ingestion.chunker import chunk_text
from config import CHROMA_DIR, COLLECTION_NAME, EMBEDDING_MODEL


def run_ingestion():
    print("Loading embedding model...")
    model = SentenceTransformer(EMBEDDING_MODEL)

    client = chromadb.Client(
        chromadb.config.Settings(persist_directory=CHROMA_DIR)
    )

    collection = client.get_or_create_collection(COLLECTION_NAME)

    pages = scrape_pages()

    ids = []
    documents = []
    metadatas = []

    idx = 0

    for page in pages:
        clean = clean_text(page["text"])
        chunks = chunk_text(clean)

        for chunk in chunks:
            ids.append(str(idx))
            documents.append(chunk)
            metadatas.append({"source": page["url"]})
            idx += 1

    print("Creating embeddings...")
    embeddings = model.encode(documents).tolist()

    print("Saving to Chroma in batches...")

    BATCH_SIZE = 1000

    for i in range(0, len(documents), BATCH_SIZE):
        batch_ids = ids[i:i + BATCH_SIZE]
        batch_docs = documents[i:i + BATCH_SIZE]
        batch_meta = metadatas[i:i + BATCH_SIZE]
        batch_embeds = embeddings[i:i + BATCH_SIZE]

        collection.add(
            ids=batch_ids,
            documents=batch_docs,
            metadatas=batch_meta,
            embeddings=batch_embeds
        )

        print(f"Stored {i + len(batch_docs)} / {len(documents)}")

    print("Ingestion complete. Chunks:", len(documents))


if __name__ == "__main__":
    run_ingestion()
