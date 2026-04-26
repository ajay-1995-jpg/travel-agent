"""
LLM service for the travel planning system.

Handles initialization and interaction with OpenAI's language models.
"""

from typing import Optional
from langchain_openai import ChatOpenAI
from utils.config import config
from utils.logger import get_logger


logger = get_logger(__name__)


def get_llm(temperature: float = 0.7, model: Optional[str] = None) -> ChatOpenAI:
    """
    Get or create a ChatOpenAI LLM instance.
    
    Args:
        temperature: Controls randomness (0.0-1.0). Lower is more deterministic.
        model: Optional model name override. Uses config default if not provided.
    
    Returns:
        Initialized ChatOpenAI instance.
        
    Raises:
        ValueError: If API key is not configured.
    """
    api_key = config.get_openai_api_key()
    model_name = model or config.get_model_name()
    
    logger.debug(f"Initializing LLM with model: {model_name}")
    
    llm = ChatOpenAI(
        api_key=api_key,
        model=model_name,
        temperature=temperature,
        timeout=60,
    )
    
    return llm


def get_deterministic_llm(model: Optional[str] = None) -> ChatOpenAI:
    """
    Get a deterministic LLM instance for structured outputs.
    
    Args:
        model: Optional model name override.
    
    Returns:
        Initialized ChatOpenAI instance with low temperature.
    """
    return get_llm(temperature=0.0, model=model)
