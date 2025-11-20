"""FastAPI backend for VectorBT Pro Agent System."""

import os
import sys
from typing import Dict, List, Optional
from datetime import datetime

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv

# Add parent directory to path to import agents
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agents import MasterAgent

# Load environment variables
load_dotenv()

# Initialize FastAPI app
app = FastAPI(
    title="VectorBT Pro Agent System API",
    description="Multi-agent system for vectorbtpro analysis",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize Master Agent
master_agent = MasterAgent()

# Request/Response Models
class ProcessRequestModel(BaseModel):
    request: str

class AgentInfoResponse(BaseModel):
    agent_type: str
    description: str
    model: str
    capabilities: List[str]
    example_tasks: List[str]

class TaskHistoryItem(BaseModel):
    task_id: str
    agent_type: str
    description: str
    status: str
    timestamp: Optional[str] = None

class ProcessResponse(BaseModel):
    user_request: str
    task_plan: Dict
    summary: str
    tasks_executed: int
    timestamp: str


# Routes
@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "message": "VectorBT Pro Agent System API",
        "version": "1.0.0",
        "docs": "/docs"
    }

@app.get("/api/agents", response_model=Dict[str, AgentInfoResponse])
async def get_agents():
    """Get information about all available agents."""
    try:
        agents_info = master_agent.get_agent_info()
        return agents_info
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/agents/{agent_type}", response_model=AgentInfoResponse)
async def get_agent(agent_type: str):
    """Get information about a specific agent."""
    try:
        agent_info = master_agent.get_agent_info(agent_type)
        if "error" in agent_info:
            raise HTTPException(status_code=404, detail=agent_info["error"])
        return agent_info
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/process", response_model=ProcessResponse)
async def process_request(request_data: ProcessRequestModel):
    """Process a user request through the agent system."""
    try:
        result = master_agent.process_request(request_data.request)

        return ProcessResponse(
            user_request=result["user_request"],
            task_plan=result["task_plan"],
            summary=result["summary"],
            tasks_executed=len(result["results"]),
            timestamp=datetime.now().isoformat()
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/history")
async def get_history():
    """Get task history."""
    try:
        history = master_agent.get_task_history()
        return {
            "history": history,
            "total_tasks": len(history)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.delete("/api/history")
async def clear_history():
    """Clear task history."""
    try:
        master_agent.task_history = []
        master_agent.response_history = []
        return {"message": "History cleared successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/stats")
async def get_stats():
    """Get system statistics."""
    try:
        history = master_agent.get_task_history()

        # Calculate stats
        total_tasks = len(history)
        completed_tasks = sum(1 for item in history if item["response"]["status"] == "completed")
        failed_tasks = sum(1 for item in history if item["response"]["status"] == "failed")

        # Count tasks by agent
        agent_usage = {}
        for item in history:
            agent = item["task"]["agent"]
            agent_usage[agent] = agent_usage.get(agent, 0) + 1

        return {
            "total_tasks": total_tasks,
            "completed_tasks": completed_tasks,
            "failed_tasks": failed_tasks,
            "success_rate": (completed_tasks / total_tasks * 100) if total_tasks > 0 else 0,
            "agent_usage": agent_usage,
            "total_agents": len(master_agent.agents)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
