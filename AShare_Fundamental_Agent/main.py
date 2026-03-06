import os
import sys
from dotenv import load_dotenv

# Ensure the current directory is in the python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from core.graph import build_graph

# Load environment variables
load_dotenv()

def main():
    print("🚀 Starting A-Share Fundamental Analysis System...")
    
    # Check if OPENAI_API_KEY is set
    if not os.getenv("OPENAI_API_KEY"):
        print("⚠️ OPENAI_API_KEY not found in environment variables. Please set it in .env file.")
        print("Note: You can still run the code structure, but LLM calls will fail.")
        # We continue to let the user see the structure working until it hits the LLM
    
    # Build the graph
    try:
        app = build_graph()
    except Exception as e:
        print(f"❌ Error building graph: {e}")
        return

    # Invoke the graph
    print("Running the analysis pipeline...")
    try:
        # Initial state with empty raw_news (will be populated by news_fetcher)
        initial_state = {"raw_news": ""}
        
        # Use invoke to run the graph
        result = app.invoke(initial_state)
        
        # Extract the final report
        final_report = result.get("final_report", "No report generated.")
        
        # Print the report nicely
        print("\n" + "="*50)
        print("🎉 Final Investment Report Generated:")
        print("="*50 + "\n")
        print(final_report)
        print("\n" + "="*50)
        
        # Save to file
        output_dir = "output/reports"
        os.makedirs(output_dir, exist_ok=True)
        report_path = os.path.join(output_dir, "latest_report.md")
        with open(report_path, "w", encoding="utf-8") as f:
            f.write(final_report)
        print(f"Report saved to: {report_path}")
        
    except Exception as e:
        print(f"❌ An error occurred during execution: {e}")

if __name__ == "__main__":
    main()
