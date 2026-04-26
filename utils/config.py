"""
Configuration management for the travel planning system.

Handles environment variables, API keys, and application settings.
"""

import os
from typing import Optional
from dotenv import load_dotenv


class Config:
    """Application configuration."""
    
    def __init__(self) -> None:
        """Initialize configuration by loading environment variables."""
        load_dotenv()
        self.validate_environment()
    
    @staticmethod
    def validate_environment() -> None:
        """
        Validate that required environment variables are present.
        
        Raises:
            ValueError: If required configuration is missing.
        """
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError(
                "OPENAI_API_KEY not found in environment variables. "
                "Please set it in .env file or export it as an environment variable."
            )
    
    @staticmethod
    def get_openai_api_key() -> str:
        """
        Get OpenAI API key from environment.
        
        Returns:
            OpenAI API key.
            
        Raises:
            ValueError: If API key is not configured.
        """
        key = os.getenv("OPENAI_API_KEY")
        if not key:
            raise ValueError("OPENAI_API_KEY not configured")
        return key
    
    @staticmethod
    def get_model_name() -> str:
        """
        Get LLM model name from environment or use default.
        
        Returns:
            Model name for LLM.
        """
        return os.getenv("MODEL_NAME", "gpt-4-turbo")
    
    @staticmethod
    def get_log_level() -> str:
        """
        Get logging level from environment or use default.
        
        Returns:
            Log level (DEBUG, INFO, WARNING, ERROR, CRITICAL).
        """
        return os.getenv("LOG_LEVEL", "INFO")
    
    @staticmethod
    def is_debug_mode() -> bool:
        """
        Check if debug mode is enabled.
        
        Returns:
            True if DEBUG_MODE is set to 'true', False otherwise.
        """
        return os.getenv("DEBUG_MODE", "false").lower() == "true"


# Global config instance
config = Config()
