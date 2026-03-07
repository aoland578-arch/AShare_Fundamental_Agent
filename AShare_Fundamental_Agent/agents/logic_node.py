from langchain_core.messages import SystemMessage, HumanMessage
from core.state import AShareFundamentalState
from config.prompts import PROMPT_INVESTMENT_STRATEGIST
from config.llm import create_llm

def investment_logic_node(state: AShareFundamentalState) -> dict:
    """
    Analyzes investment logic based on the news.
    """
    raw_news = state["raw_news"]
    
    llm = create_llm(model="qwen-turbo", temperature=0)
    
    messages = [
        SystemMessage(content=PROMPT_INVESTMENT_STRATEGIST),
        HumanMessage(content=f"News Content:\n{raw_news}")
    ]
    
    response = llm.invoke(messages)
    
    return {"investment_sectors": response.content}
