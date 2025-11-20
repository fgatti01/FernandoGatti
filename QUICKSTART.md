# Quick Start Guide

Get started with the VectorBT Pro Agent System in 5 minutes!

## Setup (2 minutes)

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure API Key

```bash
# Copy the example env file
cp .env.example .env

# Edit .env and add your Anthropic API key
# ANTHROPIC_API_KEY=sk-ant-...
```

### 3. Test Setup

```bash
python examples/test_setup.py
```

If all tests pass, you're ready to go!

## Your First Request (3 minutes)

### Option 1: Interactive CLI (Recommended)

```bash
python examples/interactive_cli.py
```

Try these example requests:

```
You: Create a simple RSI strategy
You: Backtest a moving average crossover
You: Optimize portfolio weights for 5 stocks
```

Type `help` for more commands and `exit` to quit.

### Option 2: Programmatic Usage

Create a file `my_first_request.py`:

```python
from agents import MasterAgent

# Initialize
master = MasterAgent()

# Ask a question
result = master.process_request(
    "Create a momentum trading strategy using RSI"
)

# Print the summary
print(result["summary"])
```

Run it:

```bash
python my_first_request.py
```

## What Can You Ask?

The system has 7 specialist agents that can help with:

### Data
- "Fetch price data for AAPL, GOOGL, MSFT"
- "Clean and prepare data for backtesting"

### Indicators
- "Create RSI signals with 14-period"
- "Combine MACD and Bollinger Bands"

### Backtesting
- "Backtest a mean reversion strategy"
- "Calculate Sharpe ratio and other metrics"

### Optimization
- "Optimize RSI parameters"
- "Perform walk-forward analysis"

### Portfolio
- "Create equal-weighted portfolio"
- "Optimize for maximum Sharpe ratio"

### Risk
- "Calculate Value at Risk"
- "Analyze maximum drawdown"

### Visualization
- "Plot equity curve with drawdowns"
- "Create performance heatmap"

## Multi-Step Workflows

You can ask for complex multi-step tasks:

```
Create a complete trading system:
1. Fetch data for tech stocks
2. Add RSI and MACD indicators
3. Backtest the strategy
4. Optimize parameters
5. Show risk metrics
6. Visualize results
```

The Master Agent will automatically delegate to the appropriate specialists!

## Tips

1. **Be specific** - More details = better results
2. **Iterate** - Refine based on responses
3. **Review code** - Always check generated code
4. **Use commands** - Type `agents` to see available agents

## Next Steps

- Read the full [README.md](README.md) for detailed documentation
- Check out [basic_usage.py](examples/basic_usage.py) for more examples
- Explore individual agent capabilities with `info <agent_name>`

## Troubleshooting

**API Key Error?**
- Make sure your `.env` file has a valid `ANTHROPIC_API_KEY`

**Module Not Found?**
- Run `pip install -r requirements.txt`

**Need Help?**
- Type `help` in the interactive CLI
- Check the README.md

---

Happy trading! 🚀
