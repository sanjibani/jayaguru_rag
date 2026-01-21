# Thakur Nigamananda Personality Bot

A local, zero-cost RAG (Retrieval-Augmented Generation) application that embodies the persona of Thakur Nigamananda. It allows users to chat via text or voice to seek spiritual guidance based on his writings.

## Features
- **Persona-based Chat**: Speaks as Thakur Nigamananda (First-person, wise, compassionate).
- **Multilingual**: Supports English, Bengali, and Odia (input/output dependent on LLM capabilities).
- **Voice Interaction**: Speak your question and hear the response.
- **Privacy First**: Runs 100% locally using Ollama and ChromaDB.

## Prerequisites
- **Python 3.10+**
- **Ollama**: Installed and running (macOS/Linux/Windows).
    - Run `ollama pull llama3` (or `mistral`) to get the model.
- **Microphone**: For voice features.

## Setup
1.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Add Data**:
    - Place PDF or Text files of Thakur Nigamananda's writings in the `data/` directory.
    - A sample file `data/sample_wigamananda.txt` is provided for testing.

3.  **Ingest Data**:
    - Run the ingestion script to create the knowledge base.
    ```bash
    python ingest.py
    ```
    - This creates a `vectorstore/` folder.

## Running the App
1.  **Start Ollama** (if not running):
    ```bash
    ollama serve
    ```
2.  **Run Streamlit**:
    ```bash
    streamlit run app.py
    ```
3.  **Interact**:
    - Open the URL shown (usually `http://localhost:8501`).
    - Type or Click "Record Question" in the sidebar.

## Customization
- **Model**: Edit `rag_engine.py` to change `LLM_MODEL` (e.g., to `gemma` or `mistral`).
- **Prompt**: Edit the system prompt in `rag_engine.py` to refine the persona.
