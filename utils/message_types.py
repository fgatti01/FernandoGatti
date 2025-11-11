"""Message types for inter-agent communication."""

from typing import Any, Dict, List, Optional
from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum


class MessageType(Enum):
    """Types of messages that can be exchanged between agents."""
    TASK_REQUEST = "task_request"
    TASK_RESPONSE = "task_response"
    QUERY = "query"
    RESPONSE = "response"
    ERROR = "error"
    STATUS = "status"


class TaskStatus(Enum):
    """Status of a task."""
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    FAILED = "failed"


@dataclass
class Message:
    """Base message class for agent communication."""
    sender: str
    receiver: str
    message_type: MessageType
    content: str
    timestamp: datetime = field(default_factory=datetime.now)
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class TaskRequest:
    """Request for an agent to perform a task."""
    task_id: str
    requester: str
    agent_type: str
    description: str
    parameters: Dict[str, Any] = field(default_factory=dict)
    priority: int = 1
    timestamp: datetime = field(default_factory=datetime.now)


@dataclass
class TaskResponse:
    """Response from an agent after completing a task."""
    task_id: str
    agent_type: str
    status: TaskStatus
    result: Any = None
    error: Optional[str] = None
    metadata: Dict[str, Any] = field(default_factory=dict)
    timestamp: datetime = field(default_factory=datetime.now)


@dataclass
class AgentCapability:
    """Describes what an agent can do."""
    agent_type: str
    description: str
    capabilities: List[str]
    example_tasks: List[str]

    def can_handle(self, task_description: str) -> float:
        """
        Determine if this agent can handle a task.

        Args:
            task_description: Description of the task

        Returns:
            Confidence score (0-1) that this agent can handle the task
        """
        task_lower = task_description.lower()

        # Simple keyword matching for now
        score = 0.0
        max_score = 0.0

        for capability in self.capabilities:
            max_score += 1.0
            if any(keyword in task_lower for keyword in capability.lower().split()):
                score += 1.0

        return score / max_score if max_score > 0 else 0.0
