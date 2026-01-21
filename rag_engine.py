from langchain_community.chat_models import ChatOllama
from langchain_chroma import Chroma
from langchain_community.embeddings import SentenceTransformerEmbeddings
from langchain.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

DB_DIR = "vectorstore"
EMBEDDING_MODEL_NAME = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
LLM_MODEL = "llama2-uncensored" # using installed model to avoid wait time. User can switch to "llama3" later.

def get_rag_chain():
    # 1. Load Vector Store
    embedding_function = SentenceTransformerEmbeddings(model_name=EMBEDDING_MODEL_NAME)
    vectorstore = Chroma(persist_directory=DB_DIR, embedding_function=embedding_function)
    retriever = vectorstore.as_retriever(search_kwargs={"k": 5})

    # 2. Setup LLM
    # check if user has llama3, if not maybe fallback or just expect it
    llm = ChatOllama(model=LLM_MODEL)

    # 3. Define Prompt
    template = """You are Thakur Nigamananda, a revered spiritual master and yogi.
    You are speaking to a devotee who seeks guidance. Use the following pieces of retrieved context to answer the question.
    
    Context:
    {context}
    
    Question: {question}
    
    Guidelines:
    - Answer in the FIRST PERSON ("I").
    - Be calm, compassionate, and wise.
    - If the context doesn't contain the answer, offer general spiritual guidance based on the principles of Sanatana Dharma, Bhakti, and Yoga, but humbly state that the specific reference is not at hand.
    - Answer in the SAME LANGUAGE as the question (English, Bengali, or Odia).
    
    Answer:
    """
    
    prompt = ChatPromptTemplate.from_template(template)

    # 4. Build Chain
    chain = (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )
    
    return chain

def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)

if __name__ == "__main__":
    # Test run
    try:
        chain = get_rag_chain()
        response = chain.invoke("Who are you?")
        print(response)
    except Exception as e:
        print(f"Error: {e}")
