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

## Technical Implementation

### System Architecture
The application is a **Retrieval-Augmented Generation (RAG)** chatbot built with a Python-centric stack, powered by the OpenAI ecosystem.

```mermaid
graph TD
    User[User] <--> UI[Streamlit Frontend (app.py)]
    UI --> Transliteration[Indic Transliteration]
    UI --> RAG[RAG Logic (rag_engine.py)]
    RAG --> Retrieve[Vector Retrieval (ChromaDB)]
    RAG --> LLM[Cloud LLM (OpenAI gpt-4o-mini)]
    Retrieve <.. Ingest[Data Ingestion (ingest.py)]
    Ingest <-- Docs[PDF/Text Documents]
```

### Component Breakdown
1.  **Frontend (`app.py`)**:
    -   **Streamlit**: Handles UI, session state, and layout.
    -   **Bilingual Logic**: Dynamically switches UI labels between English and Odia.
    -   **Transliteration**: Uses `indic-transliteration` to convert Roman input ("namaskara") to Odia script ("ନମସ୍କାର").

2.  **RAG Engine (`rag_engine.py`)**:
    -   **Intelligence**: Orchestration via LangChain.
    -   **Inference**: Uses **OpenAI `gpt-4o-mini`** for high-speed, accurate multilingual generation.
    -   **Prompts**: Specialized strict prompts to enforce Odia script output.

3.  **Data Ingestion (`ingest.py`)**:
    -   **Embedding**: Uses **OpenAI `text-embedding-3-small`** to vectorize Thakur Nigamananda's writings.
    -   **Storage**: **ChromaDB** stores embeddings locally for fast retrieval.

---

## Product Flow (User Journey)

### 📥 Message Cycle (Odia Mode)
1.  **User Input:** User types `namaskara` in the chat box (using standard English keyboard).
2.  **Transliteration:** The app detects "Odia Mode" and instantly converts `namaskara` -> `ନମସ୍କାର` (Odia Script).
3.  **Retrieval:** The system searches the vector database using `text-embedding-3-small` to find relevant spiritual context (handling semantic matching across languages).
4.  **Generation:** `gpt-4o-mini` receives the context + user question + strict instructions to "Answer ONLY in Odia".
5.  **Output:** The user sees a fluent, spiritually aligned response from "Swami" in Odia script.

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
