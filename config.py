# Website URLs to ingest
START_URLS = [
    "https://jyothyit.ac.in/"
]

# Chunking
CHUNK_SIZE = 500
CHUNK_OVERLAP = 80

# Vector DB
CHROMA_DIR = "vector_db/chroma"
COLLECTION_NAME = "website_docs"

# Embedding model
EMBEDDING_MODEL = "all-MiniLM-L6-v2"

# Grok API
GROK_MODEL = "grok-beta"
