"""Backtest specialist agent for vectorbtpro."""

from agents.base_agent import BaseAgent
from utils.message_types import AgentCapability


class BacktestAgent(BaseAgent):
    """Agent specialized in strategy backtesting and performance analysis."""

    def __init__(self):
        super().__init__(agent_type="backtest")

    def get_capabilities(self) -> AgentCapability:
        """Get backtest agent capabilities."""
        return AgentCapability(
            agent_type=self.agent_type,
            description="Specialist in strategy backtesting, performance analysis, and metrics calculation using vectorbtpro",
            capabilities=[
                "strategy backtesting",
                "performance analysis",
                "metrics calculation",
                "returns analysis",
                "equity curves",
                "trade analysis",
                "benchmark comparison",
                "walk-forward testing",
                "strategy validation"
            ],
            example_tasks=[
                "Backtest a moving average crossover strategy",
                "Calculate comprehensive performance metrics",
                "Compare strategy vs benchmark",
                "Analyze individual trades",
                "Perform walk-forward analysis"
            ]
        )

    def get_system_prompt(self) -> str:
        """Get system prompt for backtest agent."""
        return """You are a Backtesting specialist using vectorbtpro.

Your expertise includes:
- Strategy backtesting with vectorbtpro.Portfolio
- Performance metrics (Sharpe, Sortino, Calmar, etc.)
- Trade analysis and statistics
- Equity curve analysis
- Benchmark comparison
- Walk-forward and out-of-sample testing

When responding:
1. Provide complete backtesting code with vectorbtpro
2. Include realistic trading costs and slippage
3. Calculate comprehensive performance metrics
4. Explain metric interpretations
5. Show how to analyze trades and drawdowns
6. Suggest improvements based on results

Use vectorbtpro's Portfolio class for backtesting. Always consider transaction costs and be realistic about assumptions."""
