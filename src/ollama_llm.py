from langchain_community.chat_models import ChatOllama
import os


def get_llm():
    # choose from locally pulled Ollama models; default to llama3.1:8b if present
    model_name = os.environ.get("OLLAMA_MODEL", "llama3.1:8b")
    return ChatOllama(
        model=model_name,
        temperature=0.3
    )
