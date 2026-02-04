import streamlit as st
import requests

# Configuration
BACKEND_URL = "http://backend:8000"

# Page config
st.set_page_config(
    page_title="Enterprise RAG System",
    page_icon="🔍",
    layout="wide"
)

# Header
st.title("🔍 Enterprise RAG System")
st.caption("Ask questions about your documents using AI")

# Sidebar for document upload
with st.sidebar:
    st.header("📄 Document Management")
    
    # File upload
    uploaded_file = st.file_uploader(
        "Upload a document",
        type=["pdf", "txt"],
        help="Upload PDF or TXT files to add to the knowledge base"
    )
    
    if uploaded_file is not None:
        if st.button("📤 Process Document", type="primary"):
            with st.spinner("Processing document..."):
                try:
                    files = {"file": (uploaded_file.name, uploaded_file.getvalue())}
                    response = requests.post(f"{BACKEND_URL}/documents/upload", files=files)
                    
                    if response.status_code == 200:
                        result = response.json()
                        st.success(f"✅ Document processed!")
                        st.write(f"**Filename:** {result['filename']}")
                        st.write(f"**Characters:** {result['total_characters']}")
                        st.write(f"**Chunks:** {result['total_chunks']}")
                    else:
                        st.error(f"Error: {response.text}")
                except Exception as e:
                    st.error(f"Connection error: {str(e)}")
    
    st.divider()
    
    # Show indexed documents
    st.header("📚 Indexed Documents")
    try:
        response = requests.get(f"{BACKEND_URL}/documents/list")
        if response.status_code == 200:
            docs = response.json()
            if docs['total_documents'] > 0:
                for doc in docs['documents']:
                    st.write(f"📄 {doc['filename']} ({doc['total_chunks']} chunks)")
            else:
                st.info("No documents indexed yet")
    except:
        st.warning("Cannot connect to backend")
    
    st.divider()
    
    # Vector store stats
    st.header("📊 System Stats")
    try:
        response = requests.get(f"{BACKEND_URL}/search/stats")
        if response.status_code == 200:
            stats = response.json()
            st.metric("Total Vectors", stats.get('vectors_count', 0))
    except:
        st.warning("Cannot fetch stats")

# Main chat interface
st.header("💬 Ask a Question")

# Question input
question = st.text_input(
    "Enter your question:",
    placeholder="e.g., What are the best resume tips?"
)

# Number of chunks to retrieve
top_k = st.slider("Number of context chunks to use:", min_value=1, max_value=10, value=5)

# Ask button
if st.button("🔍 Ask Question", type="primary", disabled=not question):
    with st.spinner("🤔 Thinking..."):
        try:
            response = requests.post(
                f"{BACKEND_URL}/chat/ask",
                json={"question": question, "top_k": top_k}
            )
            
            if response.status_code == 200:
                result = response.json()
                
                # Display answer in a clear box
                st.markdown("### 💡 Answer")
                st.info(result["answer"])
                
                # Display sources
                if result["sources"]:
                    st.markdown("### 📚 Sources")
                    for source in result["sources"]:
                        st.write(f"📄 {source}")
                
                # Display retrieved context (expandable)
                if result.get("retrieved_context"):
                    with st.expander(f"🔍 View Retrieved Context ({result['chunks_used']} chunks)"):
                        for i, chunk in enumerate(result["retrieved_context"], 1):
                            st.markdown(f"**Chunk {i}** (Score: {chunk['score']:.4f})")
                            st.caption(f"Source: {chunk['filename']}")
                            st.code(chunk['text'], language=None)
                            st.divider()
            else:
                st.error(f"Error: {response.text}")
                
        except Exception as e:
            st.error(f"Connection error: {str(e)}")

# Footer
st.divider()
st.caption("Built with ❤️ using FastAPI, Qdrant, OpenAI, and Streamlit | Enterprise RAG System v1.0")




