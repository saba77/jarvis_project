# 🤖 Enterprise Jarvis (Local RAG)

**A secure, privacy-focused AI assistant that chats with your private documents using a local LLaMA 3 model.**

This project demonstrates a fully functional **RAG (Retrieval-Augmented Generation)** pipeline. It allows users to upload a PDF or text file, processes the data into vector embeddings, and uses a local LLM to answer questions based *only* on that document.

## 🚀 Key Features
* **Privacy First:** Runs locally using Ollama (LLaMA 3), ensuring data never leaves the machine.
* **Smart Memory:** Uses **Pinecone** vector database for semantic search and retrieval.
* **Instant Answers:** Retrieves exact context from uploaded policy documents to answer user queries.
* **Interactive UI:** Built with **Streamlit** for a clean, chat-like experience.

## 🛠️ Tech Stack
* **LLM:** Meta LLaMA 3 (via Ollama)
* **Vector DB:** Pinecone
* **Frameworks:** LangChain, Streamlit
* **Embeddings:** HuggingFace (`all-MiniLM-L6-v2`)
* **Language:** Python 3.11

## ⚙️ How to Run Locally

1.  **Clone the Repository**
    ```bash
    git clone [https://github.com/saba77/jarvis_project.git](https://github.com/saba77/jarvis_project.git)
    cd jarvis_project
    ```

2.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```
    *(Note: You need `langchain`, `streamlit`, `pinecone-client`, and `langchain-community`)*

3.  **Install & Serve Ollama**
    * Download Ollama from [ollama.com](https://ollama.com)
    * Run in terminal: `ollama run llama3`

4.  **Run the App**
    ```bash
    streamlit run app.py
    ```

5.  **Use the App**
    * Enter your **Pinecone API Key**.
    * Upload a text file (e.g., `company_policy.txt`).
    * Click **"Process"**.
    * Start chatting!


