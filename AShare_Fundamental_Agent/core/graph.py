from langgraph.graph import StateGraph, START, END
from core.state import AShareFundamentalState
from agents.news_node import news_fetcher_node
from agents.cause_node import cause_analysis_node
from agents.logic_node import investment_logic_node
from agents.writer_node import report_writer_node

def build_graph():
    # Initialize the graph with the state definition
    workflow = StateGraph(AShareFundamentalState)

    # Add nodes
    workflow.add_node("news_fetcher", news_fetcher_node)
    workflow.add_node("cause_analyst", cause_analysis_node)
    workflow.add_node("investment_strategist", investment_logic_node)
    workflow.add_node("report_writer", report_writer_node)

    # Add edges
    # Start -> News Fetcher
    workflow.add_edge(START, "news_fetcher")
    
    # News Fetcher -> Cause Analyst AND Investment Strategist (Fan-out)
    workflow.add_edge("news_fetcher", "cause_analyst")
    workflow.add_edge("news_fetcher", "investment_strategist")
    
    # Cause Analyst AND Investment Strategist -> Report Writer (Fan-in)
    workflow.add_edge("cause_analyst", "report_writer")
    workflow.add_edge("investment_strategist", "report_writer")
    
    # Report Writer -> End
    workflow.add_edge("report_writer", END)

    # Compile the graph
    app = workflow.compile()
    
    return app
