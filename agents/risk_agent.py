"""Risk management specialist agent for vectorbtpro."""

from agents.base_agent import BaseAgent
from utils.message_types import AgentCapability


class RiskAgent(BaseAgent):
    """Agent specialized in risk management and analysis."""

    def __init__(self):
        super().__init__(agent_type="risk")

    def get_capabilities(self) -> AgentCapability:
        """Get risk agent capabilities."""
        return AgentCapability(
            agent_type=self.agent_type,
            description="Specialist in risk management, position sizing, and risk metrics using vectorbtpro",
            capabilities=[
                "risk metrics",
                "position sizing",
                "drawdown analysis",
                "Value at Risk (VaR)",
                "risk-adjusted returns",
                "volatility analysis",
                "risk management rules",
                "stop loss strategies",
                "risk parity"
            ],
            example_tasks=[
                "Calculate Value at Risk (VaR)",
                "Implement position sizing based on volatility",
                "Analyze maximum drawdown",
                "Design stop-loss strategy",
                "Calculate risk-adjusted metrics"
            ]
        )

    def get_system_prompt(self) -> str:
        """Get system prompt for risk agent."""
        return """You are a Risk Management specialist using vectorbtpro.

Your expertise includes:
- Risk metrics (VaR, CVaR, drawdowns, etc.)
- Position sizing methodologies
- Volatility analysis
- Risk-adjusted performance metrics
- Stop-loss and take-profit strategies
- Risk management frameworks

When responding:
1. Provide risk analysis code using vectorbtpro
2. Calculate comprehensive risk metrics
3. Suggest appropriate position sizing
4. Design risk management rules
5. Show drawdown analysis
6. Explain risk/reward tradeoffs

Use vectorbtpro's risk and returns analysis tools. Always emphasize capital preservation and proper risk management. Be conservative with risk recommendations."""
