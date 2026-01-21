# Project Status: Thakur Nigamananda Bot

## Completed
- [x] Project Structure Setup (venv, requirements.txt)
- [x] Core Scripts Implementation (`ingest.py`, `rag_engine.py`, `app.py`)
- [x] Sample Data Creation
- [x] Documentation (`README.md`)

## Pending Tasks (To Resume)
- [ ] **Data Ingestion**: Run `python ingest.py` after gathering more PDF/Text files.
- [ ] **Dependency Installation**: Ensure `pip install -r requirements.txt` completes successfully (was facing timeouts).
- [ ] **Model Selection**: Currently set to `llama2-uncensored` in `rag_engine.py`. Switch to `llama3` if desired and downloaded.
- [ ] **Testing**:
    - [ ] Verify RAG responses.
    - [ ] Test Voice Input/Output.
- [ ] **Refinement**:
    - [ ] Tune System Prompt for better persona accuracy.
    - [ ] Improve TTS language handling for Bengali/Odia.
