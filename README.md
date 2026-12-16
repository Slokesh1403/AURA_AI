# ✨ Aura AI – Intelligent Multi-Industry AI Assistant

**Aura AI is a RAG-based AI assistant that answers questions from your own documents, analyzes datasets and trains machine learning models, all in one Streamlit app.**

Built with Python, Google Gemini, Qdrant and PostgreSQL. It supports industries such as manufacturing, automotive, healthcare, finance, education, retail and IT.

<!--
ADD SCREENSHOTS HERE (this is the most important part of the README).
1. Create the folder docs/screenshots/ in your repo.
2. Save screenshots of: AI chat, document Q&A with sources, data analytics charts.
3. Delete this comment and uncomment the lines below.

## 📸 Demo

![AI chat](docs/screenshots/chat.png)
![Document Q&A with sources](docs/screenshots/document-qa.png)
![Data analytics](docs/screenshots/analytics.png)
-->

## 🧠 How It Works

1. **Upload** a document (PDF, DOCX, TXT, CSV or Excel).
2. **Extract and chunk** the text into smaller passages.
3. **Embed** each chunk with FastEmbed and **store** the vectors in Qdrant Cloud.
4. **Retrieve** the most relevant chunks for a user's question using similarity search.
5. **Answer** with Google Gemini, using the retrieved context, and show the source references.
6. **Save** conversations and sources in PostgreSQL so users can reopen them later.

## 🚀 Key Features

### 1. AI Chat Assistant
- Conversational AI powered by Google Gemini
- Industry-aware responses
- General AI chat and knowledge-base chat modes
- Conversation history stored in PostgreSQL

### 2. Retrieval-Augmented Generation (RAG)
- Document embeddings using FastEmbed
- Vector storage and similarity search using Qdrant Cloud
- Context-aware answers from retrieved document chunks
- Source references for knowledge-base answers
- Industry-based document filtering

### 3. Document Intelligence
- PDF, DOCX and TXT processing, plus CSV and Excel ingestion
- Automatic text extraction and chunking
- Document library with search, filtering and deletion
- Document-based question answering

### 4. Data Analytics
- CSV and Excel dataset analysis
- Dataset overview and descriptive statistics
- Missing-value and duplicate detection
- Interactive charts using Plotly

### 5. Machine Learning
- Classification and regression workflows
- Scikit-learn model training
- Model comparison and evaluation
- Prediction support

### 6. Conversation Management
- Create and reopen conversations
- Search conversation titles and messages
- Rename and delete conversations
- Persist messages and RAG sources in PostgreSQL

## 🛠️ Tech Stack

| Category            | Technologies                   |
| ------------------- | ------------------------------ |
| Programming         | Python                         |
| Frontend            | Streamlit                      |
| Generative AI       | Google Gemini                  |
| RAG                 | Retrieval-Augmented Generation |
| Embeddings          | FastEmbed                      |
| Vector Database     | Qdrant Cloud                   |
| Database            | PostgreSQL, SQLAlchemy         |
| Data Analysis       | Pandas, NumPy                  |
| Machine Learning    | Scikit-learn                   |
| Visualization       | Plotly, Matplotlib             |
| Document Processing | PyPDF, python-docx, openpyxl   |
| Testing             | Pytest                         |
| Version Control     | Git, GitHub                    |

## 🏗️ Architecture

```
                  USER
                    |
                    v
             STREAMLIT UI
                    |
          +---------+---------+
          |                   |
          v                   v
       AI CHAT            DOCUMENT Q&A
          |                   |
          v                   v
     CHAT SERVICE       DOCUMENT PROCESSING
          |                   |
          v                   v
      GEMINI API          TEXT EXTRACTION
          |                   |
          |                   v
          |              GEMINI API
          |
          v
       RAG SERVICE
          |
          v
     EMBEDDING SERVICE
          |
          v
      QDRANT CLOUD
          |
          v
     RETRIEVED CONTEXT

       POSTGRESQL
    CONVERSATIONS / MESSAGES

       DATA ANALYSIS
    PANDAS / NUMPY / PLOTLY

       MACHINE LEARNING
       SCIKIT-LEARN
```

## 📁 Project Structure

```
AURA_AI/
├── dashboard/
│   └── app.py              # Streamlit app entry point
├── src/
│   ├── ai/                 # Gemini integration
│   ├── chat/               # Chat service
│   ├── rag/                # RAG pipeline
│   ├── database/           # PostgreSQL models and setup
│   ├── document_processing/
│   ├── data_analysis/
│   ├── ml/
│   └── utils/
├── tests/                  # Pytest tests
├── .streamlit/config.toml
├── .github/workflows/      # CI pipeline
├── .env.example
├── requirements.txt
└── run_aura.bat
```

## ⚙️ Installation and Setup

### Prerequisites
- Python 3.12
- PostgreSQL
- Gemini API key
- Qdrant Cloud account
- Git

### 1. Clone the repository
```bash
git clone https://github.com/Slokesh1403/AURA_AI.git
cd AURA_AI
```

### 2. Create and activate a virtual environment
```bash
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS / Linux
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure environment variables
Copy `.env.example` to `.env` and fill in:

| Variable          | Description                          |
| ----------------- | ------------------------------------ |
| `GEMINI_API_KEY`  | Your Google Gemini API key           |
| `GEMINI_MODEL`    | Gemini model name to use             |
| `QDRANT_URL`      | Your Qdrant Cloud cluster URL        |
| `QDRANT_API_KEY`  | Your Qdrant Cloud API key            |
| `DATABASE_URL`    | PostgreSQL connection string         |

> Never commit your real `.env` file.

### 5. Initialize the database
```bash
python -m src.database.init_db
```

### 6. Run the app
```bash
python -m streamlit run dashboard/app.py
```
On Windows you can also double-click `run_aura.bat`.

## 🧪 Testing

```bash
pytest -v
```

## 🔐 Security

- API keys and database credentials are kept in environment variables, never in the code.
- `.env` is excluded through `.gitignore`.
- Uploaded files are validated for type and size.

## 🔮 Future Improvements

- Deploy the app online with a public demo link
- Add retrieval evaluation to measure answer quality
- Support more document formats and larger knowledge bases

## 📌 Project Status

Core development completed. Testing, documentation and portfolio demonstration preparation are in progress.

## 👨‍💻 Developer

**Lokesh S** – B.E. Electrical and Electronics Engineering, building Generative AI and machine learning applications with Python.

- GitHub: [Slokesh1403](https://github.com/Slokesh1403)
- LinkedIn: [slokesh4677](https://www.linkedin.com/in/slokesh4677/)
