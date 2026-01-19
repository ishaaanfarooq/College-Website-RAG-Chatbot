🎓 College Website RAG Chatbot (Offline & Free)

This project is a Retrieval-Augmented Generation (RAG) chatbot that answers questions using a college website as its knowledge base.
It crawls the website, stores embeddings in a vector database, and uses a local offline LLM (Mistral via Ollama) to generate answers.

✅ Fully offline after setup
✅ No API keys required
✅ Uses open-source models
✅ Web UI using Streamlit

✨ Features

🌐 Multi-page website crawler

🧹 Text cleaning and chunking

🧠 Embeddings using Sentence Transformers (MiniLM)

🗃 Vector database using ChromaDB

🤖 Local LLM using Ollama (Mistral)

💬 Chat UI using Streamlit

🖥 CLI chatbot also available

🏗 Project Structure
RAG/
│
├── app.py                  # CLI chatbot
├── ui.py                   # Streamlit web UI
├── config.py               # Website URLs and settings
│
├── ingestion/
│   ├── scraper.py          # Website crawler
│   ├── parser.py           # Text cleaning
│   ├── chunker.py          # Text chunking
│   └── embed_and_store.py  # Ingestion pipeline
│
├── rag/
│   ├── retriever.py        # Vector similarity search
│   ├── prompt.py           # Prompt construction
│   └── generator.py        # Local LLM (Ollama)
│
├── vector_db/
│   └── chroma/             # Vector DB (auto-generated)
│
├── requirements.txt
└── README.md

⚙️ Requirements

Python 3.9+

Linux / Ubuntu recommended

Minimum 8 GB RAM (16 GB recommended)

📦 Setup Instructions
1️⃣ Clone the Repository
git clone <your-repository-url>
cd RAG

2️⃣ Create Virtual Environment
python3 -m venv .venv
source .venv/bin/activate

3️⃣ Install Python Dependencies
pip install -r requirements.txt

🤖 Install Local LLM (Ollama)
Install Ollama
curl -fsSL https://ollama.com/install.sh | sh

Download Mistral Model
ollama pull mistral

Start Ollama Server
ollama serve


Keep this running in one terminal window.

🌐 Configure Website to Crawl

Edit config.py:

START_URLS = [
    "https://jyothyit.ac.in/"
]


You can replace this with any public website you want to build a chatbot for.

📥 Ingest Website Data

⚠️ This step is mandatory before running the chatbot.

Delete Old Vector Database
rm -rf vector_db/chroma

Run Ingestion Pipeline
python -m ingestion.embed_and_store


This will:

Crawl website pages

Clean text

Chunk documents

Generate embeddings

Store them in ChromaDB

💬 Run Chatbot (Command Line)
python -m app


Example questions:

What courses are offered?

Is hostel facility available?

What departments are there?

🌐 Run Web Chatbot (Streamlit UI)
streamlit run ui.py


Then open in browser:

👉 http://localhost:8501

🔁 Updating Website Data

If you change website URLs in config.py, you must re-ingest:

rm -rf vector_db/chroma
python -m ingestion.embed_and_store


Then restart the chatbot or UI.

🧠 System Architecture
Website
   ↓
Crawler (scraper.py)
   ↓
Cleaner + Chunker
   ↓
Embeddings (MiniLM)
   ↓
Chroma Vector DB
   ↓
Retriever
   ↓
Prompt Builder
   ↓
Local LLM (Mistral via Ollama)
   ↓
Answer


This follows standard industry RAG architecture.