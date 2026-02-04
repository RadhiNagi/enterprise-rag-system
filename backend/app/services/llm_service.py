from openai import OpenAI
import os
from typing import List


class LLMService:
    def __init__(self):
        # Configure OpenAI API
        api_key = os.getenv("OPENAI_API_KEY")
        print(f"DEBUG: API Key found: {api_key[:20] if api_key else 'None'}...")
        
        if not api_key:
            raise ValueError("OPENAI_API_KEY not found in environment variables")
        
        try:
            self.client = OpenAI(api_key=api_key)
            self.model = "gpt-3.5-turbo"
            print("DEBUG: OpenAI client created successfully")
        except Exception as e:
            print(f"DEBUG: Failed to create OpenAI client: {type(e).__name__}: {str(e)}")
            raise

    def generate_answer(self, query: str, context_chunks: List[dict]) -> dict:
        """Generate answer using retrieved context"""
        
        # Build context from retrieved chunks
        context_text = "\n\n---\n\n".join([
            f"[Source: {chunk['filename']}]\n{chunk['text']}"
            for chunk in context_chunks
        ])
        
        # Limit context to avoid token limits
        if len(context_text) > 10000:
            context_text = context_text[:10000] + "..."
        
        system_prompt = """You are a helpful assistant that answers questions based on the provided context.
Answer based ONLY on the provided context. Be concise but complete."""

        user_prompt = f"""CONTEXT:
{context_text}

QUESTION: {query}

ANSWER:"""

        try:
            print(f"DEBUG: Sending request to OpenAI...")
            print(f"DEBUG: Context length: {len(context_text)} characters")
            
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.7,
                max_tokens=500
            )
            
            print(f"DEBUG: Got response from OpenAI")
            
            return {
                "answer": response.choices[0].message.content,
                "sources": list(set([chunk['filename'] for chunk in context_chunks])),
                "chunks_used": len(context_chunks)
            }
            
        except Exception as e:
            error_msg = f"{type(e).__name__}: {str(e)}"
            print(f"DEBUG: OpenAI Error: {error_msg}")
            return {
                "answer": f"Error: {error_msg}",
                "sources": [],
                "chunks_used": 0
            }