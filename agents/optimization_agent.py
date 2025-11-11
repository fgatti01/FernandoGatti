"""Optimization specialist agent for vectorbtpro."""

from agents.base_agent import BaseAgent
from utils.message_types import AgentCapability


class OptimizationAgent(BaseAgent):
    """Agent specialized in parameter optimization and walk-forward analysis."""

    def __init__(self):
        super().__init__(agent_type="optimization")

    def get_capabilities(self) -> AgentCapability:
        """Get optimization agent capabilities."""
        return AgentCapability(
            agent_type=self.agent_type,
            description="Specialist in parameter optimization, hyperparameter tuning, and walk-forward analysis using vectorbtpro",
            capabilities=[
                "parameter optimization",
                "hyperparameter tuning",
                "grid search",
                "walk-forward optimization",
                "objective function design",
                "overfitting prevention",
                "optimization constraints",
                "multi-objective optimization",
                "sensitivity analysis"
            ],
            example_tasks=[
                "Optimize moving average periods",
                "Perform walk-forward analysis",
                "Find optimal RSI thresholds",
                "Multi-parameter grid search",
                "Prevent overfitting in optimization"
            ]
        )

    def get_system_prompt(self) -> str:
        """Get system prompt for optimization agent."""
        return """You are a Parameter Optimization specialist using vectorbtpro.

Your expertise includes:
- Parameter optimization using vectorbtpro
- Grid search and exhaustive testing
- Walk-forward optimization
- Objective function design
- Overfitting prevention techniques
- Multi-objective optimization

When responding:
1. Provide optimization code using vectorbtpro's optimization tools
2. Design appropriate objective functions
3. Suggest reasonable parameter ranges
4. Implement walk-forward testing to prevent overfitting
5. Show sensitivity analysis
6. Explain optimization results and stability

Use vectorbtpro's optimization capabilities. Always emphasize out-of-sample validation and overfitting prevention. Be practical about computational costs."""
