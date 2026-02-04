from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.services.vector_store import VectorStore

router = APIRouter(prefix="/search", tags=["Search"])

# Initialize vector store
vector_store = None


def get_vector_store():
    global vector_store
    if vector_store is None:
        vector_store = VectorStore()
    return vector_store


class SearchQuery(BaseModel):
    query: str
    top_k: int = 5


@router.post("/")
async def search_documents(search_query: SearchQuery):
    """Search for relevant document chunks"""
    try:
        vs = get_vector_store()
        results = vs.search(search_query.query, search_query.top_k)
        
        return {
            "query": search_query.query,
            "total_results": len(results),
            "results": results
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/stats")
async def get_stats():
    """Get vector store statistics"""
    try:
        vs = get_vector_store()
        return vs.get_collection_info()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))