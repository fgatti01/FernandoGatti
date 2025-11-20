"""Basic usage examples for the VectorBT Pro Agent System."""

import os
from dotenv import load_dotenv
from agents import MasterAgent

# Load environment variables
load_dotenv()

def main():
    """Run basic examples."""

    # Initialize the master agent
    print("Initializing Master Agent...")
    master = MasterAgent()

    # Display available agents
    print("\n" + "="*80)
    master.display_agents()

    # Example 1: Simple backtest request
    print("\n" + "="*80)
    print("EXAMPLE 1: Simple Backtest Request")
    print("="*80)

    request1 = "Create a simple moving average crossover strategy and backtest it"
    result1 = master.process_request(request1)

    print("\n[SUMMARY]")
    print(result1["summary"])

    # Example 2: Portfolio optimization
    print("\n" + "="*80)
    print("EXAMPLE 2: Portfolio Optimization")
    print("="*80)

    request2 = "Optimize a portfolio of tech stocks for maximum Sharpe ratio"
    result2 = master.process_request(request2)

    print("\n[SUMMARY]")
    print(result2["summary"])

    # Example 3: Multi-agent workflow
    print("\n" + "="*80)
    print("EXAMPLE 3: Multi-Agent Workflow")
    print("="*80)

    request3 = """
    I want to:
    1. Fetch data for AAPL, GOOGL, and MSFT
    2. Create RSI and MACD indicators
    3. Backtest a strategy using these indicators
    4. Optimize the parameters
    5. Show risk metrics and visualizations
    """
    result3 = master.process_request(request3)

    print("\n[SUMMARY]")
    print(result3["summary"])

    # Show task history
    print("\n" + "="*80)
    print("TASK HISTORY")
    print("="*80)
    history = master.get_task_history()
    for i, item in enumerate(history, 1):
        print(f"\n{i}. {item['task']['agent'].upper()} Agent")
        print(f"   Task: {item['task']['description'][:80]}...")
        print(f"   Status: {item['response']['status']}")


if __name__ == "__main__":
    main()
