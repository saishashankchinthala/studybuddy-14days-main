import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()


def get_llm(temperature: float = 0.3, model: str = "openai/gpt-oss-120b"):
    provider = os.getenv("LLM_PROVIDER", "groq")
    if provider == "groq":
        return ChatGroq(model=model, temperature=temperature)
    if provider == "ollama":
        # langchain-ollama is only needed if LLM_PROVIDER=ollama.
        from langchain_ollama import ChatOllama  # pyright: ignore[reportMissingImports]

        return ChatOllama(model="llama3.2", temperature=temperature)
    raise ValueError('LLM_PROVIDER must be "groq" or "ollama".')

