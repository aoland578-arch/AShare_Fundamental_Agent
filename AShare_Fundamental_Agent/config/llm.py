import os

from langchain_openai import ChatOpenAI


def create_llm(model: str = "qwen-turbo", temperature: float = 0) -> ChatOpenAI:
    if model.startswith("qwen"):
        return ChatOpenAI(
            model=model,
            temperature=temperature,
            api_key=os.getenv("DASHSCOPE_API_KEY"),
            base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
        )
    return ChatOpenAI(model=model, temperature=temperature)
