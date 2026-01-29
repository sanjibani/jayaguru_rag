import re

def validate_topic(text):
    """
    Checks if the input text is related to spiritual/philosophical topics.
    Returns True if valid, False if blocked.
    """
    # Block list: coding, politics, toxicity
    block_keywords = [
        "python", "code", "programming", "java", "script",
        "vote", "politics", "election", "bjp", "congress",
        "kill", "hate", "idiot"
    ]
    
    # Allow list (if needed, but usually we just block specific off-topic things)
    # Ideally, we'd use a classifier model, but keyword matching is a fast V1.
    
    text_lower = text.lower()
    for word in block_keywords:
        if word in text_lower:
            return False
            
    return True

def validate_language(text, expected_language="odia"):
    """
    Checks if the output text matches the expected language script.
    """
    if expected_language != "odia":
        return True
        
    # Check for presence of Odia Unicode characters (U+0B00 to U+0B7F)
    # If the response is mostly Roman characters in Odia mode, it fails.
    
    odia_char_count = len(re.findall(r'[\u0b00-\u0b7f]', text))
    total_char_count = len(text.replace(" ", ""))
    
    if total_char_count == 0:
        return False
        
    # Threshold: If < 50% of characters are Odia, consider it invalid (hallucinated English)
    if (odia_char_count / total_char_count) < 0.5:
        return False
        
    return True

def check_persona(text):
    """
    Basic check to ensure the bot isn't identifying as an AI.
    """
    forbidden_phrases = [
        "as an ai", "i am an ai", "large language model",
        "chatgpt", "openai"
    ]
    
    text_lower = text.lower()
    for phrase in forbidden_phrases:
        if phrase in text_lower:
            return False
            
    return True
