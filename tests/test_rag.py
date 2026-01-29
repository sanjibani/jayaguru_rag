import os
import pytest
from rag_engine import get_rag_chain
from langchain_core.runnables import Runnable

# Skip this test if NO API KEY is present (to avoid build failure in CI)
@pytest.mark.skipif("OPENAI_API_KEY" not in os.environ, reason="OpenAI API Key not found")
def test_rag_chain_creation():
    """Test if the RAG chain is created successfully"""
    chain = get_rag_chain()
    assert isinstance(chain, Runnable)

@pytest.mark.skipif("OPENAI_API_KEY" not in os.environ, reason="OpenAI API Key not found")
def test_rag_response():
    """end-to-end test of the RAG chain (costs money, so use sparingly)"""
    chain = get_rag_chain()
    response = chain.invoke("Who are you?")
    assert len(response) > 0
    assert "Nigamananda" in response or "I am" in response
