import streamlit as st
import os

# --- 1. SAFE IMPORTS (No 'chains' module needed) ---
from langchain_community.llms import Ollama
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_pinecone import PineconeVectorStore

# Safe import for text splitter
try:
    from langchain_text_splitters import RecursiveCharacterTextSplitter
except ImportError:
    from langchain.text_splitter import RecursiveCharacterTextSplitter

# --- 2. CONFIGURATION ---
st.set_page_config(page_title="Jarvis Enterprise", page_icon="🤖")
st.title("🤖 Enterprise Jarvis (Final)")

# --- 3. SIDEBAR ---
with st.sidebar:
    st.header("⚙️ Settings")
    # Pre-filled API Key
    pinecone_api_key = st.text_input(
        "Pinecone API Key", 
        value="pcsk_vtXQq_DZLMnG5eEe2HqPM5ZQUtjtVAZapQHP3HC9peAVKC7TKxZ6XcSyeadnWR6k2KCdv", 
        type="password"
    )
    index_name = "jarvis-demo"
    
    st.divider()
    st.subheader("📁 Knowledge Base")
    uploaded_file = st.file_uploader("Upload Company Policy (txt)", type="txt")

# --- 4. INITIALIZE BRAIN ---
llm = Ollama(model="llama3") 
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

# --- 5. PROCESS DATA ---
if uploaded_file and pinecone_api_key:
    if st.button("Process & Feed to Jarvis"):
        with st.spinner("Ingesting data..."):
            try:
                # Read file
                text = uploaded_file.read().decode("utf-8")
                
                # Split text
                text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
                chunks = text_splitter.create_documents([text])
                
                # Upload to Pinecone
                os.environ['PINECONE_API_KEY'] = pinecone_api_key
                docsearch = PineconeVectorStore.from_documents(
                    documents=chunks, 
                    embedding=embeddings, 
                    index_name=index_name
                )
                st.success("✅ Knowledge Updated!")
                st.session_state['docsearch'] = docsearch
            except Exception as e:
                st.error(f"Error: {e}")

# --- 6. CHAT LOOP ---
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask about the uploaded document..."):
    st.chat_message("user").markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    if 'docsearch' in st.session_state:
        with st.chat_message("assistant"):
            # --- MANUAL RAG LOGIC (Bypasses the error) ---
            # 1. Search Pinecone manually
            docs = st.session_state['docsearch'].similarity_search(prompt)
            
            # 2. Mash the text together
            context_text = "\n\n".join([d.page_content for d in docs])
            
            # 3. Send to Ollama manually
            final_prompt = f"Using this context:\n{context_text}\n\nAnswer this question: {prompt}"
            response = llm.invoke(final_prompt)
            
            st.markdown(response)
            st.session_state.messages.append({"role": "assistant", "content": response})
    else:
        st.warning("⚠️ Please upload a document and click 'Process' first.")