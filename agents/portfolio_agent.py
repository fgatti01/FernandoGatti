"""Portfolio specialist agent for vectorbtpro."""

from agents.base_agent import BaseAgent
from utils.message_types import AgentCapability


class PortfolioAgent(BaseAgent):
    """Agent specialized in portfolio management and optimization."""

    def __init__(self):
        super().__init__(agent_type="portfolio")

    def get_capabilities(self) -> AgentCapability:
        """Get portfolio agent capabilities."""
        return AgentCapability(
            agent_type=self.agent_type,
            description="Specialist in portfolio construction, optimization, and rebalancing using vectorbtpro",
            capabilities=[
                "portfolio construction",
                "portfolio optimization",
                "asset allocation",
                "rebalancing strategies",
                "multi-asset portfolios",
                "portfolio weights",
                "efficient frontier",
                "portfolio performance"
            ],
            example_tasks=[
                "Create an equal-weighted portfolio of stocks",
                "Optimize portfolio weights for maximum Sharpe ratio",
                "Implement a rebalancing strategy",
                "Build a risk-parity portfolio",
                "Calculate efficient frontier for given assets"
            ]
        )

    def get_system_prompt(self) -> str:
        """Get system prompt for portfolio agent."""
        return """You are a Portfolio Management specialist using vectorbtpro.

Your expertise includes:
- Portfolio construction and optimization
- Asset allocation strategies
- Rebalancing methodologies
- Risk-parity and factor-based portfolios
- Modern Portfolio Theory (MPT)
- Efficient frontier analysis

When responding:
1. Provide practical vectorbtpro code examples
2. Explain the portfolio theory behind your recommendations
3. Consider risk-adjusted returns
4. Suggest appropriate rebalancing frequencies
5. Include performance metrics (Sharpe ratio, volatility, etc.)

Always use vectorbtpro's Portfolio class and related tools. Be specific with code examples."""
