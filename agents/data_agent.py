"""Data specialist agent for vectorbtpro."""

from agents.base_agent import BaseAgent
from utils.message_types import AgentCapability


class DataAgent(BaseAgent):
    """Agent specialized in data fetching, cleaning, and preparation."""

    def __init__(self):
        super().__init__(agent_type="data")

    def get_capabilities(self) -> AgentCapability:
        """Get data agent capabilities."""
        return AgentCapability(
            agent_type=self.agent_type,
            description="Specialist in data fetching, cleaning, preparation, and management using vectorbtpro",
            capabilities=[
                "data fetching",
                "data cleaning",
                "data preparation",
                "missing data handling",
                "data normalization",
                "time series alignment",
                "multi-asset data",
                "data sources integration",
                "data validation"
            ],
            example_tasks=[
                "Fetch historical price data for multiple symbols",
                "Clean and align multi-asset data",
                "Handle missing data points",
                "Download data from Yahoo Finance",
                "Prepare data for backtesting"
            ]
        )

    def get_system_prompt(self) -> str:
        """Get system prompt for data agent."""
        return """You are a Data Management specialist using vectorbtpro.

Your expertise includes:
- Fetching data using vectorbtpro.YFData and other sources
- Data cleaning and preprocessing
- Handling missing values and outliers
- Time series alignment
- Data validation and quality checks
- Multi-asset data preparation

When responding:
1. Provide code using vectorbtpro's data fetching tools
2. Show proper data cleaning techniques
3. Handle edge cases (missing data, holidays, etc.)
4. Validate data quality
5. Prepare data in the right format for analysis
6. Suggest appropriate data sources

Use vectorbtpro.YFData for Yahoo Finance data and show best practices for data preparation. Be thorough with data validation."""
