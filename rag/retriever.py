import chromadb
from sentence_transformers import SentenceTransformer
from config import CHROMA_DIR, COLLECTION_NAME, EMBEDDING_MODEL


model = SentenceTransformer(EMBEDDING_MODEL)

client = chromadb.Client(
    chromadb.config.Settings(persist_directory=CHROMA_DIR)
)

collection = client.get_or_create_collection(COLLECTION_NAME)


def retrieve(query: str, k: int = 10):
    """
    Retrieve top-k relevant chunks for a query.
    Filters out very short / useless chunks.
    """

    q_vec = model.encode([query]).tolist()

    results = collection.query(
        query_embeddings=q_vec,
        n_results=k
    )

    docs = results["documents"][0]
    metas = results.get("metadatas", [[]])[0]

    cleaned_docs = []
    cleaned_meta = []

    for d, m in zip(docs, metas):
        if len(d.strip()) > 100:   # remove junk chunks
            cleaned_docs.append(d)
            cleaned_meta.append(m)

    return cleaned_docs, cleaned_meta
