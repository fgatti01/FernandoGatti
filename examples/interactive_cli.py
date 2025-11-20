"""Interactive CLI for the VectorBT Pro Agent System."""

import os
from dotenv import load_dotenv
from rich.console import Console
from rich.prompt import Prompt, Confirm
from rich.panel import Panel
from rich.markdown import Markdown
from agents import MasterAgent

# Load environment variables
load_dotenv()


class InteractiveCLI:
    """Interactive command-line interface for the agent system."""

    def __init__(self):
        self.console = Console()
        self.master = MasterAgent()
        self.running = True

    def run(self):
        """Run the interactive CLI."""
        self.show_welcome()

        while self.running:
            try:
                self.handle_input()
            except KeyboardInterrupt:
                if Confirm.ask("\n\nAre you sure you want to exit?"):
                    self.running = False
            except Exception as e:
                self.console.print(f"\n[red]Error: {e}[/red]")

        self.show_goodbye()

    def show_welcome(self):
        """Display welcome message."""
        self.console.print(Panel(
            "[bold cyan]VectorBT Pro Agent System[/bold cyan]\n\n"
            "A multi-agent system for vectorbtpro analysis.\n\n"
            "[yellow]Commands:[/yellow]\n"
            "  • Type your question or request\n"
            "  • 'agents' - Show available agents\n"
            "  • 'history' - Show task history\n"
            "  • 'help' - Show help\n"
            "  • 'exit' or 'quit' - Exit the system",
            title="Welcome",
            border_style="cyan"
        ))

    def show_goodbye(self):
        """Display goodbye message."""
        self.console.print("\n[cyan]Thank you for using the VectorBT Pro Agent System![/cyan]\n")

    def handle_input(self):
        """Handle user input."""
        user_input = Prompt.ask("\n[bold green]You[/bold green]")

        if not user_input.strip():
            return

        command = user_input.lower().strip()

        # Handle commands
        if command in ['exit', 'quit', 'q']:
            self.running = False
            return

        elif command == 'agents':
            self.master.display_agents()
            return

        elif command == 'history':
            self.show_history()
            return

        elif command == 'help':
            self.show_help()
            return

        elif command.startswith('info '):
            agent_type = command.split(' ', 1)[1]
            self.show_agent_info(agent_type)
            return

        # Process as a request
        self.process_request(user_input)

    def process_request(self, request: str):
        """Process a user request."""
        result = self.master.process_request(request)

        # Display summary
        self.console.print("\n")
        self.console.print(Panel(
            Markdown(result["summary"]),
            title="[bold cyan]Summary[/bold cyan]",
            border_style="cyan"
        ))

    def show_history(self):
        """Show task history."""
        history = self.master.get_task_history()

        if not history:
            self.console.print("\n[yellow]No tasks in history yet.[/yellow]")
            return

        self.console.print("\n[bold cyan]Task History:[/bold cyan]\n")

        for i, item in enumerate(history, 1):
            status_color = "green" if item['response']['status'] == 'completed' else "red"
            self.console.print(
                f"{i}. [{status_color}]{item['task']['agent'].upper()}[/{status_color}] - "
                f"{item['task']['description'][:60]}..."
            )

    def show_help(self):
        """Show help information."""
        self.console.print(Panel(
            "[bold cyan]VectorBT Pro Agent System - Help[/bold cyan]\n\n"
            "[yellow]How to use:[/yellow]\n"
            "Simply type your question or request in natural language.\n\n"
            "[yellow]Examples:[/yellow]\n"
            "  • 'Create a momentum strategy using RSI'\n"
            "  • 'Optimize portfolio weights for minimum volatility'\n"
            "  • 'Fetch data for AAPL and backtest a mean reversion strategy'\n"
            "  • 'Show me risk metrics for a buy-and-hold strategy'\n\n"
            "[yellow]Commands:[/yellow]\n"
            "  • agents - List all available specialist agents\n"
            "  • history - Show your task history\n"
            "  • info <agent> - Get info about a specific agent\n"
            "  • help - Show this help message\n"
            "  • exit/quit - Exit the system",
            border_style="cyan"
        ))

    def show_agent_info(self, agent_type: str):
        """Show information about a specific agent."""
        info = self.master.get_agent_info(agent_type)

        if "error" in info:
            self.console.print(f"\n[red]{info['error']}[/red]")
            return

        self.console.print(Panel(
            f"[bold]{info['description']}[/bold]\n\n"
            f"[yellow]Model:[/yellow] {info['model']}\n\n"
            f"[yellow]Capabilities:[/yellow]\n" +
            "\n".join(f"  • {cap}" for cap in info['capabilities']) +
            f"\n\n[yellow]Example Tasks:[/yellow]\n" +
            "\n".join(f"  • {ex}" for ex in info['example_tasks']),
            title=f"[green]{agent_type.upper()} Agent[/green]",
            border_style="green"
        ))


def main():
    """Run the interactive CLI."""
    cli = InteractiveCLI()
    cli.run()


if __name__ == "__main__":
    main()
