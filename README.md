# ✨ Aura AI – Intelligent Multi-Industry AI Assistant

Aura AI is an intelligent, multi-industry AI assistant built with Python and Streamlit. It combines Generative AI, Retrieval-Augmented Generation (RAG), document intelligence, data analytics and machine learning in one application.

The system helps users interact with documents, retrieve relevant knowledge, analyze datasets and explore industry-specific information.

## 🚀 Key Features

### 1. AI Chat Assistant
- Conversational AI powered by Google Gemini.
- Conversation history stored in PostgreSQL.
- Industry-aware responses.
- General AI chat and knowledge-base chat modes.

### 2. Retrieval-Augmented Generation (RAG)
- Document embedding using FastEmbed.
- Vector storage and similarity search using Qdrant Cloud.
- Context-aware responses using retrieved document chunks.
- Source references for knowledge-base answers.
- Industry-based document filtering.

### 3. Document Intelligence
- PDF, DOCX and TXT document processing.
- CSV and Excel ingestion.
- Automatic text extraction and chunking.
- Document library with search, filtering and deletion.
- Document-based question answering.

### 4. Data Analytics
- CSV and Excel dataset analysis.
- Dataset overview and descriptive statistics.
- Missing-value and duplicate detection.
- Interactive charts using Plotly.

### 5. Machine Learning
- Classification and regression workflows.
- Scikit-learn model training.
- Model comparison and evaluation.
- Prediction support.

### 6. Multi-Industry Intelligence
Supports:
- Manufacturing
- Automotive
- Healthcare
- Finance
- Education
- Retail
- Information Technology
- General Business

### 7. Conversation Management
- Create and reopen conversations.
- Search conversation titles and messages.
- Rename and delete conversations.
- Persist messages and RAG sources in PostgreSQL.

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Frontend | Streamlit |
| Generative AI | Google Gemini |
| RAG | Retrieval-Augmented Generation |
| Embeddings | FastEmbed |
| Vector Database | Qdrant Cloud |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Data Analysis | Pandas, NumPy |
| Machine Learning | Scikit-learn |
| Visualization | Plotly, Matplotlib |
| Document Processing | PyPDF, python-docx, openpyxl |
| Testing | Pytest |
| Version Control | Git, GitHub |

## 🏗️ Architecture

```text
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

```text
aura-ai-python/
│
├── config/
├── dashboard/
│   └── app.py
│
├── data/
├── documents/
├── logs/
├── models/
├── reports/
├── tests/
│   ├── conftest.py
│   └── test_core_services.py
│
├── .streamlit/
│   └── config.toml
│
├── src/
│   ├── ai/
│   ├── chat/
│   ├── rag/
│   ├── database/
│   ├── document_processing/
│   ├── data_analysis/
│   ├── ml/
│   └── utils/
│
├── .env.example
├── .gitignore
├── requirements.txt
├── README.md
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

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```cmd
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create `.env` in the project root using `.env.example` as a template.

Configure:
- GEMINI_API_KEY
- GEMINI_MODEL
- QDRANT_URL
- QDRANT_API_KEY
- DATABASE_URL

Never commit your actual `.env` file.

### 5. Initialize the database

Run your project's database initialization command:

```bash
python -m src.database.init_db
```

Ensure your Qdrant collection is initialized using your project's collection setup.

### 6. Launch Aura AI

```bash
python -m streamlit run dashboard/app.py
```

Alternatively, on Windows, double-click:

```text
run_aura.bat
```

## 🧪 Testing

Run the core tests:

```bash
pytest tests/test_core_services.py -v
```

Run the complete test suite:

```bash
pytest -v
```

Check Python syntax:

```bash
python -m py_compile dashboard/app.py
```

## 🔐 Security

- Keep API keys in environment variables.
- Never commit `.env` or database credentials.
- Keep database and Qdrant credentials private.
- Validate uploaded files and their sizes.
- Do not expose PostgreSQL or Qdrant credentials in screenshots.
- Use a controlled environment for public demonstrations.

## 🎯 Project Objective

The objective of Aura AI is to demonstrate practical implementation of Generative AI, RAG pipelines, vector databases, document intelligence, machine learning and data analytics in a unified Python application.

## 👨‍💻 Developer

**Lokesh S**

B.E. – Electrical and Electronics Engineering

Interested in Generative AI, Python Development, Machine Learning and Intelligent Applications.

GitHub: https://github.com/Slokesh1403

LinkedIn: https://www.linkedin.com/in/slokesh4677/

## 📌 Project Status

Core development completed. Testing, documentation and local portfolio demonstration preparation are in progress.
