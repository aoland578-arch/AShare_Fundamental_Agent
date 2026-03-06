from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
from core.state import AShareFundamentalState
from config.prompts import PROMPT_CAUSE_ANALYST
import os

def cause_analysis_node(state: AShareFundamentalState) -> dict:
    """
    Analyzes the cause of the news.
    """
    raw_news = state["raw_news"]
    
    # Initialize LLM
    model="qwen-turbo",
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
    llm = ChatOpenAI(
        model=model,
        api_key=api_key,
        base_url=base_url
    ).bind_tools(tools)
    
    messages = [
        SystemMessage(content=PROMPT_CAUSE_ANALYST),
        HumanMessage(content=f"News Content:\n{raw_news}")
    ]
    
    response = llm.invoke(messages)
    
    return {"cause_analysis": response.content}
