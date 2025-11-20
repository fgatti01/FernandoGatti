"""Master coordinator agent that delegates to specialist agents."""

import os
import uuid
from typing import Any, Dict, List, Optional
from anthropic import Anthropic
from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown

from agents.portfolio_agent import PortfolioAgent
from agents.indicator_agent import IndicatorAgent
from agents.backtest_agent import BacktestAgent
from agents.data_agent import DataAgent
from agents.optimization_agent import OptimizationAgent
from agents.visualization_agent import VisualizationAgent
from agents.risk_agent import RiskAgent
from utils.message_types import TaskRequest, TaskResponse, TaskStatus


class MasterAgent:
    """Master agent that coordinates specialist agents."""

    def __init__(self, model: str = "claude-3-5-sonnet-20241022"):
        """
        Initialize the master agent.

        Args:
            model: Claude model to use for coordination
        """
        self.model = model
        self.client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
        self.console = Console()

        # Initialize all specialist agents
        self.agents = {
            "portfolio": PortfolioAgent(),
            "indicator": IndicatorAgent(),
            "backtest": BacktestAgent(),
            "data": DataAgent(),
            "optimization": OptimizationAgent(),
            "visualization": VisualizationAgent(),
            "risk": RiskAgent()
        }

        # Track tasks
        self.task_history: List[TaskRequest] = []
        self.response_history: List[TaskResponse] = []

    def process_request(self, user_request: str) -> Dict[str, Any]:
        """
        Process a user request by delegating to appropriate agents.

        Args:
            user_request: The user's request/question

        Returns:
            Dictionary with results and summary
        """
        self.console.print(Panel(
            f"[bold cyan]Processing request:[/bold cyan]\n{user_request}",
            title="Master Agent"
        ))

        # Analyze request and create task plan
        task_plan = self._analyze_and_plan(user_request)

        # Execute tasks
        results = []
        for task in task_plan["tasks"]:
            self.console.print(f"\n[yellow]→ Delegating to {task['agent_type']} agent...[/yellow]")

            task_request = TaskRequest(
                task_id=str(uuid.uuid4()),
                requester="master",
                agent_type=task["agent_type"],
                description=task["description"],
                parameters=task.get("parameters", {}),
                priority=task.get("priority", 1)
            )

            self.task_history.append(task_request)

            # Execute task
            response = self._execute_task(task_request)
            self.response_history.append(response)
            results.append(response)

            # Display result
            if response.status == TaskStatus.COMPLETED:
                self.console.print(f"[green]✓ {task['agent_type']} agent completed[/green]")
            else:
                self.console.print(f"[red]✗ {task['agent_type']} agent failed: {response.error}[/red]")

        # Synthesize results
        summary = self._synthesize_results(user_request, results)

        return {
            "user_request": user_request,
            "task_plan": task_plan,
            "results": results,
            "summary": summary
        }

    def _analyze_and_plan(self, user_request: str) -> Dict[str, Any]:
        """
        Analyze user request and create a task plan.

        Args:
            user_request: The user's request

        Returns:
            Task plan dictionary
        """
        # Get capabilities of all agents
        agent_capabilities = {}
        for agent_type, agent in self.agents.items():
            cap = agent.get_capabilities()
            agent_capabilities[agent_type] = {
                "description": cap.description,
                "capabilities": cap.capabilities,
                "examples": cap.example_tasks
            }

        # Create planning prompt
        prompt = f"""Analyze this user request and create a task plan:

USER REQUEST: {user_request}

AVAILABLE AGENTS:
"""
        for agent_type, info in agent_capabilities.items():
            prompt += f"\n{agent_type.upper()} AGENT:"
            prompt += f"\n- Description: {info['description']}"
            prompt += f"\n- Capabilities: {', '.join(info['capabilities'])}"

        prompt += """

Create a task plan by:
1. Identifying which agents are needed
2. Breaking down the request into specific tasks
3. Ordering tasks logically (e.g., data before backtest)

Return a JSON-like structure with:
{
    "analysis": "Brief analysis of the request",
    "tasks": [
        {
            "agent_type": "agent_name",
            "description": "Specific task description",
            "parameters": {},
            "priority": 1
        }
    ]
}

Be specific and actionable. Order tasks logically."""

        # Call Claude for planning
        response = self.client.messages.create(
            model=self.model,
            max_tokens=2048,
            messages=[{"role": "user", "content": prompt}]
        )

        plan_text = response.content[0].text

        # Parse the plan (simplified - you might want more robust parsing)
        import json
        import re

        # Try to extract JSON from response
        json_match = re.search(r'\{[\s\S]*\}', plan_text)
        if json_match:
            try:
                plan = json.loads(json_match.group())
            except:
                # Fallback: create simple plan
                plan = {
                    "analysis": "Using default planning",
                    "tasks": self._create_default_plan(user_request)
                }
        else:
            plan = {
                "analysis": "Using default planning",
                "tasks": self._create_default_plan(user_request)
            }

        return plan

    def _create_default_plan(self, user_request: str) -> List[Dict[str, Any]]:
        """
        Create a default task plan based on keyword matching.

        Args:
            user_request: The user's request

        Returns:
            List of task dictionaries
        """
        request_lower = user_request.lower()
        tasks = []

        # Simple keyword-based routing
        keywords_map = {
            "portfolio": ["portfolio", "allocation", "weights", "rebalance"],
            "indicator": ["indicator", "signal", "rsi", "macd", "bollinger"],
            "backtest": ["backtest", "test strategy", "performance", "returns"],
            "data": ["data", "fetch", "download", "load", "price"],
            "optimization": ["optimize", "best parameters", "tune", "grid search"],
            "visualization": ["plot", "chart", "visualize", "show", "graph"],
            "risk": ["risk", "drawdown", "var", "position size", "stop loss"]
        }

        for agent_type, keywords in keywords_map.items():
            if any(kw in request_lower for kw in keywords):
                tasks.append({
                    "agent_type": agent_type,
                    "description": user_request,
                    "parameters": {},
                    "priority": 1
                })

        # If no matches, use a general agent
        if not tasks:
            tasks.append({
                "agent_type": "backtest",
                "description": user_request,
                "parameters": {},
                "priority": 1
            })

        return tasks

    def _execute_task(self, task: TaskRequest) -> TaskResponse:
        """
        Execute a task using the appropriate agent.

        Args:
            task: TaskRequest object

        Returns:
            TaskResponse object
        """
        agent = self.agents.get(task.agent_type)
        if not agent:
            return TaskResponse(
                task_id=task.task_id,
                agent_type=task.agent_type,
                status=TaskStatus.FAILED,
                error=f"Unknown agent type: {task.agent_type}"
            )

        return agent.process_task(task)

    def _synthesize_results(self, user_request: str, results: List[TaskResponse]) -> str:
        """
        Synthesize results from multiple agents into a coherent summary.

        Args:
            user_request: Original user request
            results: List of TaskResponse objects

        Returns:
            Summary string
        """
        # Build synthesis prompt
        prompt = f"""Synthesize the following results into a coherent summary:

ORIGINAL REQUEST: {user_request}

AGENT RESULTS:
"""
        for i, result in enumerate(results, 1):
            prompt += f"\n{i}. {result.agent_type.upper()} AGENT:"
            if result.status == TaskStatus.COMPLETED:
                prompt += f"\n{result.result.get('response', 'No response')}\n"
            else:
                prompt += f"\nFailed: {result.error}\n"

        prompt += """
Create a comprehensive summary that:
1. Directly answers the user's request
2. Combines insights from all agents
3. Provides actionable recommendations
4. Highlights key code examples or findings
5. Suggests next steps

Be clear, concise, and practical."""

        # Call Claude for synthesis
        response = self.client.messages.create(
            model=self.model,
            max_tokens=3072,
            messages=[{"role": "user", "content": prompt}]
        )

        return response.content[0].text

    def get_agent_info(self, agent_type: Optional[str] = None) -> Dict[str, Any]:
        """
        Get information about available agents.

        Args:
            agent_type: Specific agent type, or None for all agents

        Returns:
            Dictionary with agent information
        """
        if agent_type:
            agent = self.agents.get(agent_type)
            if agent:
                return agent.get_info()
            else:
                return {"error": f"Unknown agent type: {agent_type}"}

        # Return info for all agents
        return {
            agent_type: agent.get_info()
            for agent_type, agent in self.agents.items()
        }

    def display_agents(self):
        """Display information about all available agents."""
        self.console.print("\n[bold cyan]Available Specialist Agents:[/bold cyan]\n")

        for agent_type, agent in self.agents.items():
            info = agent.get_info()
            self.console.print(Panel(
                f"[bold]{info['description']}[/bold]\n\n"
                f"[yellow]Capabilities:[/yellow]\n" +
                "\n".join(f"  • {cap}" for cap in info['capabilities'][:5]) +
                f"\n\n[yellow]Example Tasks:[/yellow]\n" +
                "\n".join(f"  • {ex}" for ex in info['example_tasks'][:3]),
                title=f"[green]{agent_type.upper()} Agent[/green]",
                border_style="green"
            ))

    def get_task_history(self) -> List[Dict[str, Any]]:
        """Get history of all tasks and responses."""
        return [
            {
                "task": {
                    "id": task.task_id,
                    "agent": task.agent_type,
                    "description": task.description
                },
                "response": {
                    "status": resp.status.value,
                    "error": resp.error
                }
            }
            for task, resp in zip(self.task_history, self.response_history)
        ]
