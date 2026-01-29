# Thakur Nigamananda Personality Bot

A local, zero-cost RAG (Retrieval-Augmented Generation) application that embodies the persona of Thakur Nigamananda. It allows users to chat via text or voice to seek spiritual guidance based on his writings.

## Features
- **Persona-based Chat**: Speaks as Thakur Nigamananda (First-person, wise, compassionate).
- **Multilingual**: Supports English, Bengali, and Odia (input/output dependent on LLM capabilities).
- **Voice Interaction**: Speak your question and hear the response.
- **Privacy First**: Runs 100% locally using Ollama and ChromaDB.

## Visuals

### Bilingual Interface (Odia Mode)
![Odia Interface](docs/images/odia_ui.png)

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

## Technical Architecture

The application uses a **Retrieval-Augmented Generation (RAG)** architecture powered by the OpenAI stack.

### System Flow
1.  **Ingestion**: 
    - Documents (PDF/TXT) are loaded and split into chunks using `RecursiveCharacterTextSplitter`.
    - Chunks are embedded using **OpenAI `text-embedding-3-small`**.
    - Embeddings are stored locally in **ChromaDB**.
2.  **Retrieval**:
    - User query is embedded using the same model.
    - Top 5 relevant chunks are retrieved via semantic search.
3.  **Generation**:
    - Retrieved context + User Query + Persona Instructions are packed into a prompt.
    - **OpenAI `gpt-4o-mini`** generates the response in the requested language (English/Odia).

---

## Model Selection & Rationale

### Current Stack (Cost-Efficient High Performance)
*   **Inference Model:** `gpt-4o-mini`
    *   **Why:** It offers an unbeatable balance of speed, intelligence, and cost ($0.15/1M tokens). It handles multilingual tasks (like Odia script) significantly better than local models (Llama 2, Gemma) and legacy cheap models (GPT-3.5).
*   **Embeddings:** `text-embedding-3-small`
    *   **Why:** Far superior semantic understanding compared to local `SentenceTransformers`, ensuring better retrieval of relevant spiritual concepts.

### "No Cost Constraints" Alternatives
If budget were unlimited, we could upgrade to:
*   **Inference:** `gpt-4o` (or `Claude 3.5 Sonnet`)
    *   **Benefit:** Deeper nuance in spiritual interpretation and even more flawless Odia grammar/syntax.
*   **Embeddings:** `text-embedding-3-large`
    *   **Benefit:** Higher dimensional embeddings for capturing subtle semantic relationships in complex philosophical texts.

## Customization
- **Model**: Edit `rag_engine.py` to change `LLM_MODEL`.
- **Prompt**: Edit the system prompt in `rag_engine.py` to refine the persona.
