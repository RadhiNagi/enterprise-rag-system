from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from typing import List
import io


class DocumentProcessor:
    def __init__(self, chunk_size: int = 1000, chunk_overlap: int = 200):
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            length_function=len,
        )

    def extract_text_from_pdf(self, file_content: bytes) -> str:
        """Extract text from PDF file bytes"""
        pdf_reader = PdfReader(io.BytesIO(file_content))
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text() + "\n"
        return text

    def extract_text_from_txt(self, file_content: bytes) -> str:
        """Extract text from TXT file bytes"""
        return file_content.decode("utf-8")

    def split_into_chunks(self, text: str) -> List[str]:
        """Split text into smaller chunks for processing"""
        chunks = self.text_splitter.split_text(text)
        return chunks

    def process_document(self, file_content: bytes, filename: str) -> dict:
        """Main method to process any document"""
        # Determine file type and extract text
        if filename.lower().endswith(".pdf"):
            text = self.extract_text_from_pdf(file_content)
        elif filename.lower().endswith(".txt"):
            text = self.extract_text_from_txt(file_content)
        else:
            raise ValueError(f"Unsupported file type: {filename}")

        # Split into chunks
        chunks = self.split_into_chunks(text)

        return {
            "filename": filename,
            "total_characters": len(text),
            "total_chunks": len(chunks),
            "chunks": chunks,
            "preview": text[:500] + "..." if len(text) > 500 else text
        }  
    

    