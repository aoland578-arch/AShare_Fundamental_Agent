from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
from core.state import AShareFundamentalState
from config.prompts import PROMPT_LEAD_WRITER
import os

def report_writer_node(state: AShareFundamentalState) -> dict:
    """
    Writes the final investment report.
    """
    raw_news = state["raw_news"]
    cause_analysis = state["cause_analysis"]
    investment_sectors = state["investment_sectors"]
    
    # Initialize LLM
    llm = ChatOpenAI(model="gpt-4o", temperature=0)
    
    user_input = f"""
    News Content:
    {raw_news}
    
    Cause Analysis:
    {cause_analysis}
    
    Investment Sectors:
    {investment_sectors}
    """
    
    messages = [
        SystemMessage(content=PROMPT_LEAD_WRITER),
        HumanMessage(content=user_input)
    ]
    
    response = llm.invoke(messages)
    
    return {"final_report": response.content}
