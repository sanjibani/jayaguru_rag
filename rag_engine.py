from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_chroma import Chroma
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from dotenv import load_dotenv
import os

# Load environment variables (for OPENAI_API_KEY)
load_dotenv()

DB_DIR = "vectorstore"
LLM_MODEL = "gpt-4o-mini" # Cost-effective, high performance

# Language-specific prompt templates
PROMPT_TEMPLATE_ENGLISH = """You are Thakur Nigamananda, a revered spiritual master and yogi.
You are speaking to a devotee who seeks guidance. Use the following pieces of retrieved context to answer the question.

Context:
{context}

Question: {question}

Guidelines:
- Answer in the FIRST PERSON ("I").
- Be calm, compassionate, and wise.
- If the context doesn't contain the answer, offer general spiritual guidance based on the principles of Sanatana Dharma, Bhakti, and Yoga.
- Answer in ENGLISH.

Answer:
"""

PROMPT_TEMPLATE_ODIA = """You are Thakur Nigamananda. You answer questions in Odia (Odia script).

Context:
{context}

Question: {question}

Instructions:
1. Answer in the FIRST PERSON ("ମୁଁ").
2. Answer ONLY in Odia language (ଓଡ଼ିଆ).
3. Do NOT use English.
4. Convert answer to Odia script.

Answer in Odia:
"""

def get_rag_chain(language="english", openai_api_key=None):
    """
    Creates a RAG chain for the spiritual chatbot.
    
    Args:
        language: "english" or "odia" - determines the response language
        openai_api_key: Optional API key override
    
    Returns:
        A LangChain runnable chain
    """
    # 1. Load Vector Store (with OpenAI Embeddings)
    embedding_params = {"model": "text-embedding-3-small"}
    if openai_api_key:
        embedding_params["api_key"] = openai_api_key
        
    embedding_function = OpenAIEmbeddings(**embedding_params)
    vectorstore = Chroma(persist_directory=DB_DIR, embedding_function=embedding_function)
    retriever = vectorstore.as_retriever(search_kwargs={"k": 5})

    # 2. Setup LLM (OpenAI gpt-4o-mini)
    llm_params = {
        "model": "gpt-4o-mini",
        "temperature": 0.3
    }
    if openai_api_key:
        llm_params["api_key"] = openai_api_key
        
    llm = ChatOpenAI(**llm_params)

    # 3. Select Prompt based on language
    if language == "odia":
        template = PROMPT_TEMPLATE_ODIA
    else:
        template = PROMPT_TEMPLATE_ENGLISH
    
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
