# 🔍 Enterprise RAG System

A production-ready Retrieval-Augmented Generation (RAG) system for document Q&A, built with modern AI/ML stack.

![Python](https://img.shields.io/badge/Python-3.11-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.109-green)
![Docker](https://img.shields.io/badge/Docker-Compose-blue)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT--3.5-orange)

## 🎯 Features

- **Document Upload**: Support for PDF and TXT files
- **Intelligent Chunking**: Automatic text splitting for optimal retrieval
- **Vector Search**: Semantic search using Qdrant vector database
- **AI-Powered Answers**: GPT-3.5 generates answers from retrieved context
- **Beautiful UI**: Streamlit-based user interface
- **Fully Dockerized**: One-command deployment

## 🏗️ Architecture

```
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
│   Streamlit     │────▶│    FastAPI      │────▶│     Qdrant      │
│   Frontend      │     │    Backend      │     │   Vector DB     │
│   (Port 8501)   │     │   (Port 8000)   │     │   (Port 6333)   │
└─────────────────┘     └────────┬────────┘     └─────────────────┘
                                 │
                                 ▼
                        ┌─────────────────┐
                        │     OpenAI      │
                        │   GPT-3.5 API   │
                        └─────────────────┘
```

## 🛠️ Tech Stack

| Component | Technology |
|-----------|------------|
| Backend | FastAPI, Python 3.11 |
| Frontend | Streamlit |
| Vector DB | Qdrant |
| Embeddings | Sentence-Transformers (all-MiniLM-L6-v2) |
| LLM | OpenAI GPT-3.5-Turbo |
| Containerization | Docker, Docker Compose |

## 🚀 Quick Start

### Prerequisites
- Docker Desktop installed
- OpenAI API key

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/enterprise-rag-system.git
cd enterprise-rag-system
```

### 2. Add your OpenAI API key
Edit `docker-compose.yml` and add your key:
```yaml
- OPENAI_API_KEY=your_openai_api_key_here
```

### 3. Run the application
```bash
docker-compose up --build
```

### 4. Access the application
- **Frontend UI**: http://localhost:8501
- **Backend API**: http://localhost:8000/docs
- **Qdrant Dashboard**: http://localhost:6333/dashboard

## 📁 Project Structure

```
enterprise-rag-system/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   ├── chat.py          # Chat endpoints
│   │   │   ├── documents.py     # Document upload
│   │   │   └── search.py        # Search endpoints
│   │   ├── services/
│   │   │   ├── document_processor.py  # PDF/TXT processing
│   │   │   ├── vector_store.py        # Qdrant operations
│   │   │   └── llm_service.py         # OpenAI integration
│   │   └── main.py
│   ├── Dockerfile
│   └── requirements.txt
├── frontend/
│   ├── app.py                   # Streamlit UI
│   ├── Dockerfile
│   └── requirements.txt
└── docker-compose.yml
```

## 🔌 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/documents/upload` | Upload and process document |
| GET | `/documents/list` | List all documents |
| POST | `/search/` | Semantic search |
| GET | `/search/stats` | Vector store statistics |
| POST | `/chat/ask` | Ask question, get AI answer |

## 📊 How It Works

1. **Upload**: User uploads PDF/TXT document
2. **Process**: Document is chunked into smaller pieces
3. **Embed**: Each chunk is converted to vector embeddings
4. **Store**: Vectors stored in Qdrant database
5. **Query**: User asks a question
6. **Retrieve**: Semantic search finds relevant chunks
7. **Generate**: GPT-3.5 generates answer from context
8. **Display**: Answer shown with sources

## 🎓 Learning Outcomes

This project demonstrates:
- Building REST APIs with FastAPI
- Vector databases and semantic search
- RAG (Retrieval-Augmented Generation) architecture
- LLM integration (OpenAI)
- Docker containerization
- Microservices architecture

## 📝 License

MIT License

## 👩‍💻 Author

**Radhika**

---

⭐ Star this repo if you found it helpful!
