import os
from dotenv import load_dotenv

load_dotenv()


def get_llm():
    provider = os.getenv("LLM_PROVIDER", "ollama").lower()

    if provider == "ollama":
        from langchain_ollama import ChatOllama

        model_name = os.getenv("OLLAMA_MODEL", "llama3.1")
        return ChatOllama(model=model_name, temperature=0.2)

    if provider == "mock":
        return None

    raise ValueError(f"Unsupported LLM_PROVIDER: {provider}")
