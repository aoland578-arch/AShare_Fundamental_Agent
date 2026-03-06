from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
from core.state import AShareFundamentalState
from config.prompts import PROMPT_INVESTMENT_STRATEGIST
import os

def investment_logic_node(state: AShareFundamentalState) -> dict:
    """
    Analyzes investment logic based on the news.
    """
    raw_news = state["raw_news"]
    
    # Initialize LLM
    llm = ChatOpenAI(
    model = "qwen-turbo",
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
    )
    
    messages = [
        SystemMessage(content=PROMPT_INVESTMENT_STRATEGIST),
        HumanMessage(content=f"News Content:\n{raw_news}")
    ]
    
    response = llm.invoke(messages)
    
    return {"investment_sectors": response.content}
