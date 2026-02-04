from fastapi import APIRouter, UploadFile, File, HTTPException
from app.services.document_processor import DocumentProcessor
from app.services.vector_store import VectorStore

router = APIRouter(prefix="/documents", tags=["Documents"])

document_processor = DocumentProcessor()

# Initialize vector store lazily
vector_store = None


def get_vector_store():
    global vector_store
    if vector_store is None:
        vector_store = VectorStore()
    return vector_store


# In-memory storage for document metadata
processed_documents = []


@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    """Upload, process, and index a PDF or TXT document"""
    
    # Validate file type
    if not file.filename.lower().endswith((".pdf", ".txt")):
        raise HTTPException(
            status_code=400,
            detail="Only PDF and TXT files are supported"
        )
    
    try:
        # Read file content
        content = await file.read()
        
        # Process the document
        result = document_processor.process_document(content, file.filename)
        
        # Store chunks in vector database
        vs = get_vector_store()
        vectors_added = vs.add_documents(result["chunks"], file.filename)
        
        # Store metadata in memory
        processed_documents.append({
            "filename": result["filename"],
            "chunks": result["chunks"]
        })
        
        return {
            "message": "Document processed and indexed successfully",
            "filename": result["filename"],
            "total_characters": result["total_characters"],
            "total_chunks": result["total_chunks"],
            "vectors_added": vectors_added,
            "preview": result["preview"]
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/list")
async def list_documents():
    """List all processed documents"""
    return {
        "total_documents": len(processed_documents),
        "documents": [
            {
                "filename": doc["filename"],
                "total_chunks": len(doc["chunks"])
            }
            for doc in processed_documents
        ]
    }


@router.get("/chunks/{filename}")
async def get_document_chunks(filename: str):
    """Get all chunks for a specific document"""
    for doc in processed_documents:
        if doc["filename"] == filename:
            return {
                "filename": filename,
                "total_chunks": len(doc["chunks"]),
                "chunks": doc["chunks"]
            }
    
    raise HTTPException(status_code=404, detail="Document not found")