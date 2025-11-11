"""Base agent class for all specialist agents."""

import os
from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional
from anthropic import Anthropic
from utils.message_types import TaskRequest, TaskResponse, TaskStatus, AgentCapability


class BaseAgent(ABC):
    """Base class for all specialist agents."""

    def __init__(self, agent_type: str, model: str = "claude-3-5-sonnet-20241022"):
        """
        Initialize the base agent.

        Args:
            agent_type: Type/name of the agent
            model: Claude model to use for reasoning
        """
        self.agent_type = agent_type
        self.model = model
        self.client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
        self.conversation_history: List[Dict[str, str]] = []

    @abstractmethod
    def get_capabilities(self) -> AgentCapability:
        """
        Get the capabilities of this agent.

        Returns:
            AgentCapability object describing what this agent can do
        """
        pass

    @abstractmethod
    def get_system_prompt(self) -> str:
        """
        Get the system prompt for this agent.

        Returns:
            System prompt string
        """
        pass

    def process_task(self, task: TaskRequest) -> TaskResponse:
        """
        Process a task request.

        Args:
            task: TaskRequest object

        Returns:
            TaskResponse object with results or error
        """
        try:
            # Build the prompt
            prompt = self._build_prompt(task)

            # Call Claude API
            response = self._call_claude(prompt)

            # Parse and validate response
            result = self._parse_response(response, task)

            return TaskResponse(
                task_id=task.task_id,
                agent_type=self.agent_type,
                status=TaskStatus.COMPLETED,
                result=result,
                metadata={"model": self.model}
            )

        except Exception as e:
            return TaskResponse(
                task_id=task.task_id,
                agent_type=self.agent_type,
                status=TaskStatus.FAILED,
                error=str(e),
                metadata={"model": self.model}
            )

    def _build_prompt(self, task: TaskRequest) -> str:
        """
        Build a prompt for the task.

        Args:
            task: TaskRequest object

        Returns:
            Formatted prompt string
        """
        prompt = f"""Task: {task.description}

Parameters:
"""
        for key, value in task.parameters.items():
            prompt += f"- {key}: {value}\n"

        prompt += "\nPlease provide a detailed response with code examples where applicable."

        return prompt

    def _call_claude(self, prompt: str) -> str:
        """
        Call Claude API with the prompt.

        Args:
            prompt: The prompt to send

        Returns:
            Claude's response
        """
        # Add user message to history
        self.conversation_history.append({
            "role": "user",
            "content": prompt
        })

        # Call API
        response = self.client.messages.create(
            model=self.model,
            max_tokens=4096,
            system=self.get_system_prompt(),
            messages=self.conversation_history
        )

        # Extract response text
        response_text = response.content[0].text

        # Add assistant response to history
        self.conversation_history.append({
            "role": "assistant",
            "content": response_text
        })

        return response_text

    def _parse_response(self, response: str, task: TaskRequest) -> Dict[str, Any]:
        """
        Parse the response from Claude.

        Args:
            response: Raw response from Claude
            task: Original task request

        Returns:
            Parsed result dictionary
        """
        # Default implementation - subclasses can override
        return {
            "response": response,
            "task_description": task.description
        }

    def reset_conversation(self):
        """Reset the conversation history."""
        self.conversation_history = []

    def get_info(self) -> Dict[str, Any]:
        """
        Get information about this agent.

        Returns:
            Dictionary with agent information
        """
        capabilities = self.get_capabilities()
        return {
            "agent_type": self.agent_type,
            "model": self.model,
            "description": capabilities.description,
            "capabilities": capabilities.capabilities,
            "example_tasks": capabilities.example_tasks
        }
