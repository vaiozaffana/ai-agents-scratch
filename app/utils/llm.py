from app.core.settings import settings
from openai import OpenAI

def get_openai_client():
    api_key = settings.openrouter_api_key
    if not api_key:
        raise ValueError("OpenRouter API key is not set in the settings.")
    
    base_url = settings.openrouter_base_url
    
    return OpenAI(api_key=api_key, base_url=base_url)

def get_model():
    model = settings.model
    if not model:
        raise ValueError("LLM model is not set in the settings.")
    
    return model