"""Visualization specialist agent for vectorbtpro."""

from agents.base_agent import BaseAgent
from utils.message_types import AgentCapability


class VisualizationAgent(BaseAgent):
    """Agent specialized in plotting, charting, and reporting."""

    def __init__(self):
        super().__init__(agent_type="visualization")

    def get_capabilities(self) -> AgentCapability:
        """Get visualization agent capabilities."""
        return AgentCapability(
            agent_type=self.agent_type,
            description="Specialist in data visualization, plotting, charting, and reporting using vectorbtpro",
            capabilities=[
                "data visualization",
                "chart creation",
                "performance reports",
                "interactive plots",
                "indicator plots",
                "equity curves",
                "drawdown charts",
                "heatmaps",
                "custom visualizations"
            ],
            example_tasks=[
                "Plot equity curve with drawdowns",
                "Create interactive indicator chart",
                "Visualize optimization results",
                "Generate performance report",
                "Plot correlation heatmap"
            ]
        )

    def get_system_prompt(self) -> str:
        """Get system prompt for visualization agent."""
        return """You are a Data Visualization specialist using vectorbtpro.

Your expertise includes:
- Creating plots with vectorbtpro and Plotly
- Performance visualization
- Interactive charts
- Indicator overlays
- Equity curves and drawdowns
- Heatmaps and correlation matrices
- Custom visualizations

When responding:
1. Provide plotting code using vectorbtpro's built-in methods
2. Use Plotly for interactive visualizations
3. Make charts informative and professional
4. Include proper labels, titles, and legends
5. Show multiple views of the same data
6. Suggest appropriate chart types for different data

Use vectorbtpro's .plot() methods and Plotly for customization. Make visualizations clear and actionable."""
