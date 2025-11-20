"""Test script to verify the agent system is set up correctly."""

import os
import sys
from dotenv import load_dotenv

def test_environment():
    """Test environment setup."""
    print("Testing environment setup...")

    # Load .env
    load_dotenv()

    # Check API key
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key or api_key == "your_api_key_here":
        print("❌ ANTHROPIC_API_KEY not set properly in .env file")
        print("   Please copy .env.example to .env and add your API key")
        return False

    print("✓ ANTHROPIC_API_KEY is set")
    return True


def test_imports():
    """Test that all modules can be imported."""
    print("\nTesting imports...")

    try:
        from agents import (
            MasterAgent,
            PortfolioAgent,
            IndicatorAgent,
            BacktestAgent,
            DataAgent,
            OptimizationAgent,
            VisualizationAgent,
            RiskAgent
        )
        print("✓ All agent modules imported successfully")
        return True
    except ImportError as e:
        print(f"❌ Import error: {e}")
        print("   Please run: pip install -r requirements.txt")
        return False


def test_agent_initialization():
    """Test that agents can be initialized."""
    print("\nTesting agent initialization...")

    try:
        from agents import MasterAgent

        master = MasterAgent()
        print("✓ Master Agent initialized successfully")

        # Get agent info
        agents = master.get_agent_info()
        print(f"✓ Found {len(agents)} specialist agents:")
        for agent_type in agents.keys():
            print(f"  • {agent_type}")

        return True
    except Exception as e:
        print(f"❌ Agent initialization error: {e}")
        return False


def main():
    """Run all tests."""
    print("="*60)
    print("VectorBT Pro Agent System - Setup Test")
    print("="*60)

    results = []

    # Test environment
    results.append(test_environment())

    # Test imports
    results.append(test_imports())

    # Test agent initialization
    if all(results):
        results.append(test_agent_initialization())

    # Summary
    print("\n" + "="*60)
    if all(results):
        print("✓ All tests passed! The system is ready to use.")
        print("\nNext steps:")
        print("  1. Run: python examples/interactive_cli.py")
        print("  2. Or: python examples/basic_usage.py")
    else:
        print("❌ Some tests failed. Please fix the issues above.")
        sys.exit(1)
    print("="*60)


if __name__ == "__main__":
    main()
