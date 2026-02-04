from fastapi import FastAPI
from app.api.documents import router as documents_router
from app.api.search import router as search_router
from app.api.chat import router as chat_router

app = FastAPI(
    title="Enterprise RAG System",
    description="RAG system for internal document Q&A",
    version="1.0.0"
)

# Include routers
app.include_router(documents_router)
app.include_router(search_router)
app.include_router(chat_router)


@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "rag-backend"}


@app.get("/")
async def root():
    return {"message": "Enterprise RAG System API"}

