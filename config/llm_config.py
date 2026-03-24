import os
from abc import ABC, abstractmethod
from typing import Dict, Any

# ==========================================
# Principio de Inversión de Dependencias (DIP)
# ==========================================
class LLMConfig(ABC):
    @abstractmethod
    def get_config(self) -> Dict[str, Any]:
        pass

class OllamaConfig(LLMConfig):
    def __init__(self, model_name: str = "llama3"):
        self.model_name = model_name

    def get_config(self) -> Dict[str, Any]:
        return {
            "config_list": [{
                "model": self.model_name,
                "base_url": "http://localhost:11434/v1",
                "api_key": "ollama",
            }],
            "cache_seed": None,
            "temperature": 0.7,
        }
