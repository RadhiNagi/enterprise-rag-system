from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct
from sentence_transformers import SentenceTransformer
from typing import List
import os
import uuid


class VectorStore:
    def __init__(self):
        # Connect to Qdrant
        self.client = QdrantClient(
            host=os.getenv("QDRANT_HOST", "localhost"),
            port=int(os.getenv("QDRANT_PORT", 6333))
        )
        
        # Load embedding model (runs locally, no API key needed!)
        self.embedding_model = SentenceTransformer('all-MiniLM-L6-v2')
        self.vector_size = 384  # Size for all-MiniLM-L6-v2
        
        # Collection name
        self.collection_name = "documents"
        
        # Create collection if not exists
        self._create_collection()

    def _create_collection(self):
        """Create Qdrant collection if it doesn't exist"""
        collections = self.client.get_collections().collections
        collection_names = [c.name for c in collections]
        
        if self.collection_name not in collection_names:
            self.client.create_collection(
                collection_name=self.collection_name,
                vectors_config=VectorParams(
                    size=self.vector_size,
                    distance=Distance.COSINE
                )
            )
            print(f"Created collection: {self.collection_name}")

    def create_embeddings(self, texts: List[str]) -> List[List[float]]:
        """Convert texts to vector embeddings"""
        embeddings = self.embedding_model.encode(texts)
        return embeddings.tolist()

    def add_documents(self, chunks: List[str], filename: str) -> int:
        """Add document chunks to vector store"""
        # Create embeddings for all chunks
        embeddings = self.create_embeddings(chunks)
        
        # Create points for Qdrant
        points = []
        for i, (chunk, embedding) in enumerate(zip(chunks, embeddings)):
            point = PointStruct(
                id=str(uuid.uuid4()),
                vector=embedding,
                payload={
                    "text": chunk,
                    "filename": filename,
                    "chunk_index": i
                }
            )
            points.append(point)
        
        # Upload to Qdrant
        self.client.upsert(
            collection_name=self.collection_name,
            points=points
        )
        
        return len(points)

    def search(self, query: str, top_k: int = 5) -> List[dict]:
        """Search for similar documents"""
        # Create embedding for query
        query_embedding = self.create_embeddings([query])[0]
        
        # Search in Qdrant
        results = self.client.search(
            collection_name=self.collection_name,
            query_vector=query_embedding,
            limit=top_k
        )
        
        # Format results
        formatted_results = []
        for result in results:
            formatted_results.append({
                "text": result.payload["text"],
                "filename": result.payload["filename"],
                "chunk_index": result.payload["chunk_index"],
                "score": result.score
            })
        
        return formatted_results

    def get_collection_info(self) -> dict:
        """Get information about the collection"""
        collection = self.client.get_collection(self.collection_name)
        return {
            "name": self.collection_name,
            "vectors_count": collection.vectors_count,
            "points_count": collection.points_count
        }