from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional

router = APIRouter(prefix="/chat", tags=["Chat"])

# Initialize services lazily
vector_store = None
llm_service = None


def get_vector_store():
    global vector_store
    if vector_store is None:
        from app.services.vector_store import VectorStore
        vector_store = VectorStore()
    return vector_store


def get_llm_service():
    global llm_service
    if llm_service is None:
        from app.services.llm_service import LLMService
        llm_service = LLMService()
    return llm_service


class ChatQuery(BaseModel):
    question: str
    top_k: int = 5


class ChatResponse(BaseModel):
    question: str
    answer: str
    sources: List[str]
    chunks_used: int
    retrieved_context: Optional[List[dict]] = []


@router.post("/ask", response_model=ChatResponse)
async def ask_question(chat_query: ChatQuery):
    """Ask a question and get AI-generated answer based on documents"""
    
    try:
        # Step 1: Retrieve relevant chunks
        vs = get_vector_store()
        retrieved_chunks = vs.search(chat_query.question, chat_query.top_k)
        
        if not retrieved_chunks:
            return ChatResponse(
                question=chat_query.question,
                answer="I couldn't find any relevant information in the uploaded documents.",
                sources=[],
                chunks_used=0,
                retrieved_context=[]
            )
        
        # Step 2: Generate answer using LLM
        try:
            llm = get_llm_service()
            result = llm.generate_answer(chat_query.question, retrieved_chunks)
        except Exception as llm_error:
            print(f"DEBUG: LLM Service Error: {str(llm_error)}")
            return ChatResponse(
                question=chat_query.question,
                answer=f"LLM Error: {str(llm_error)}",
                sources=[],
                chunks_used=0,
                retrieved_context=[]
            )
        
        return ChatResponse(
            question=chat_query.question,
            answer=result["answer"],
            sources=result["sources"],
            chunks_used=result["chunks_used"],
            retrieved_context=[
                {
                    "text": chunk["text"][:200] + "...",
                    "filename": chunk["filename"],
                    "score": chunk["score"]
                }
                for chunk in retrieved_chunks
            ]
        )
        
    except Exception as e:
        print(f"DEBUG: General Error: {type(e).__name__}: {str(e)}")
        return ChatResponse(
            question=chat_query.question,
            answer=f"Error: {type(e).__name__}: {str(e)}",
            sources=[],
            chunks_used=0,
            retrieved_context=[]
        )


@router.get("/health")
async def chat_health():
    """Check if chat service is configured"""
    try:
        llm = get_llm_service()
        return {"status": "healthy", "llm": "gpt-3.5-turbo"}
    except Exception as e:
        return {"status": "unhealthy", "error": str(e)}