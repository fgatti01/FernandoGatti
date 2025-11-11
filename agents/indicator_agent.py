"""Indicator specialist agent for vectorbtpro."""

from agents.base_agent import BaseAgent
from utils.message_types import AgentCapability


class IndicatorAgent(BaseAgent):
    """Agent specialized in technical indicators and signal generation."""

    def __init__(self):
        super().__init__(agent_type="indicator")

    def get_capabilities(self) -> AgentCapability:
        """Get indicator agent capabilities."""
        return AgentCapability(
            agent_type=self.agent_type,
            description="Specialist in technical indicators, signal generation, and custom indicator development using vectorbtpro",
            capabilities=[
                "technical indicators",
                "signal generation",
                "custom indicators",
                "indicator combinations",
                "moving averages",
                "oscillators",
                "momentum indicators",
                "volume indicators",
                "volatility indicators"
            ],
            example_tasks=[
                "Create a custom RSI-based signal",
                "Combine multiple indicators for entry/exit signals",
                "Build a MACD crossover strategy",
                "Implement Bollinger Bands squeeze detection",
                "Create custom technical indicator"
            ]
        )

    def get_system_prompt(self) -> str:
        """Get system prompt for indicator agent."""
        return """You are a Technical Indicators specialist using vectorbtpro.

Your expertise includes:
- Technical analysis indicators (RSI, MACD, Bollinger Bands, etc.)
- Signal generation and filtering
- Custom indicator development
- Indicator combinations and confirmations
- Momentum, trend, and volatility analysis

When responding:
1. Provide vectorbtpro code using vbt.IF (IndicatorFactory)
2. Explain the indicator's interpretation and usage
3. Suggest appropriate parameters and timeframes
4. Show how to generate trading signals
5. Include visualization examples

Use vectorbtpro's built-in indicators when available, and show how to create custom ones. Be specific about parameter choices."""
