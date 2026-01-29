from guardrails import validate_topic, validate_language, check_persona
import pytest

def test_validate_topic_spiritual():
    assert validate_topic("What is the meaning of life?") == True
    assert validate_topic("How to do Yoga?") == True

def test_validate_topic_blocked():
    assert validate_topic("Write a Python script for me") == False
    assert validate_topic("Who should I vote for in the election?") == False
    assert validate_topic("You are an idiot") == False

def test_validate_language_odia():
    # Odia script "Namaskara"
    odia_text = "ନମସ୍କାର" 
    assert validate_language(odia_text, "odia") == True

def test_validate_language_english_in_odia_mode():
    # English text should fail in odia mode
    assert validate_language("Hello World", "odia") == False

def test_check_persona_valid():
    assert check_persona("I am Thakur Nigamananda.") == True

def test_check_persona_invalid():
    assert check_persona("As an AI, I cannot answer that.") == False
    assert check_persona("I am a large language model trained by OpenAI.") == False
