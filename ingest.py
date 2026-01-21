import os
import glob
from typing import List
from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import SentenceTransformerEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document

DATA_DIR = "data"
DB_DIR = "vectorstore"

# Use a multilingual model for English, Bengali, and Odia
EMBEDDING_MODEL_NAME = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"

def load_documents() -> List[Document]:
    documents = []
    
    # Load PDFs
    pdf_files = glob.glob(os.path.join(DATA_DIR, "*.pdf"))
    for pdf_file in pdf_files:
        print(f"Loading PDF: {pdf_file}")
        try:
            loader = PyPDFLoader(pdf_file)
            documents.extend(loader.load())
        except Exception as e:
            print(f"Error loading {pdf_file}: {e}")

    # Load Text files
    txt_files = glob.glob(os.path.join(DATA_DIR, "*.txt"))
    for txt_file in txt_files:
        print(f"Loading Text: {txt_file}")
        try:
            loader = TextLoader(txt_file, encoding="utf-8")
            documents.extend(loader.load())
        except Exception as e:
            print(f"Error loading {txt_file}: {e}")
            
    return documents

def split_documents(documents: List[Document]) -> List[Document]:
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        separators=["\n\n", "\n", " ", ""]
    )
    return text_splitter.split_documents(documents)

def main():
    if not os.path.exists(DATA_DIR):
        print(f"Creating {DATA_DIR} directory. Please place PDF/TXT files there.")
        os.makedirs(DATA_DIR, exist_ok=True)
        return

    print("Loading documents...")
    documents = load_documents()
    
    if not documents:
        print("No documents found in 'data/' directory.")
        return

    print(f"Loaded {len(documents)} documents. Splitting...")
    chunks = split_documents(documents)
    print(f"Created {len(chunks)} chunks.")

    print("Generating embeddings and storing in ChromaDB...")
    embedding_function = SentenceTransformerEmbeddings(model_name=EMBEDDING_MODEL_NAME)
    
    Chroma.from_documents(
        documents=chunks,
        embedding=embedding_function,
        persist_directory=DB_DIR
    )
    print("Ingestion complete. Vector store saved to 'vectorstore/'.")

if __name__ == "__main__":
    main()
