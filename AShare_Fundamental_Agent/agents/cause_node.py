from langchain_core.messages import SystemMessage, HumanMessage
from core.state import AShareFundamentalState
from config.prompts import PROMPT_CAUSE_ANALYST
from config.llm import create_llm

def cause_analysis_node(state: AShareFundamentalState) -> dict:
    """
    Analyzes the cause of the news.
    """
    raw_news = state["raw_news"]
    
    llm = create_llm(model="qwen-turbo", temperature=0)
    
    messages = [
        SystemMessage(content=PROMPT_CAUSE_ANALYST),
        HumanMessage(content=f"News Content:\n{raw_news}")
    ]
    
    response = llm.invoke(messages)
    
    return {"cause_analysis": response.content}
