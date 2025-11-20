"use client"

import { useEffect, useState } from "react"
import { AgentCard } from "@/components/agent-card"
import { TaskForm } from "@/components/task-form"
import { ResultDisplay } from "@/components/result-display"
import { StatsCard } from "@/components/stats-card"
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { Badge } from "@/components/ui/badge"
import { ScrollArea } from "@/components/ui/scroll-area"
import { Brain, Activity, CheckCircle2, AlertCircle, Clock, TrendingUp } from "lucide-react"

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000"

interface Agent {
  agent_type: string
  description: string
  model: string
  capabilities: string[]
  example_tasks: string[]
}

interface Stats {
  total_tasks: number
  completed_tasks: number
  failed_tasks: number
  success_rate: number
  agent_usage: Record<string, number>
  total_agents: number
}

interface TaskResult {
  user_request: string
  task_plan: {
    analysis?: string
    tasks: Array<{
      agent_type: string
      description: string
      priority: number
    }>
  }
  summary: string
  tasks_executed: number
  timestamp: string
}

interface HistoryItem {
  task: {
    id: string
    agent: string
    description: string
  }
  response: {
    status: string
    error: string | null
  }
}

export default function Home() {
  const [agents, setAgents] = useState<Record<string, Agent>>({})
  const [stats, setStats] = useState<Stats | null>(null)
  const [history, setHistory] = useState<HistoryItem[]>([])
  const [currentResult, setCurrentResult] = useState<TaskResult | null>(null)
  const [isLoading, setIsLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)

  useEffect(() => {
    fetchAgents()
    fetchStats()
    fetchHistory()
  }, [])

  const fetchAgents = async () => {
    try {
      const response = await fetch(`${API_BASE_URL}/api/agents`)
      const data = await response.json()
      setAgents(data)
    } catch (err) {
      console.error("Failed to fetch agents:", err)
    }
  }

  const fetchStats = async () => {
    try {
      const response = await fetch(`${API_BASE_URL}/api/stats`)
      const data = await response.json()
      setStats(data)
    } catch (err) {
      console.error("Failed to fetch stats:", err)
    }
  }

  const fetchHistory = async () => {
    try {
      const response = await fetch(`${API_BASE_URL}/api/history`)
      const data = await response.json()
      setHistory(data.history || [])
    } catch (err) {
      console.error("Failed to fetch history:", err)
    }
  }

  const handleTaskSubmit = async (request: string) => {
    setIsLoading(true)
    setError(null)

    try {
      const response = await fetch(`${API_BASE_URL}/api/process`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ request }),
      })

      if (!response.ok) {
        throw new Error("Failed to process request")
      }

      const data = await response.json()
      setCurrentResult(data)

      // Refresh stats and history
      await fetchStats()
      await fetchHistory()
    } catch (err) {
      setError(err instanceof Error ? err.message : "An error occurred")
      console.error("Failed to process task:", err)
    } finally {
      setIsLoading(false)
    }
  }

  const agentsList = Object.values(agents)

  return (
    <div className="min-h-screen bg-background">
      {/* Header */}
      <header className="border-b">
        <div className="container mx-auto px-4 py-6">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-3">
              <div className="p-2 bg-primary rounded-lg">
                <Brain className="w-6 h-6 text-primary-foreground" />
              </div>
              <div>
                <h1 className="text-2xl font-bold">VectorBT Pro Agent System</h1>
                <p className="text-sm text-muted-foreground">
                  Multi-agent system for trading strategy development
                </p>
              </div>
            </div>
            <Badge variant="secondary" className="gap-2">
              <Activity className="w-3 h-3" />
              {agentsList.length} Agents Active
            </Badge>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="container mx-auto px-4 py-8">
        <Tabs defaultValue="dashboard" className="space-y-6">
          <TabsList>
            <TabsTrigger value="dashboard">Dashboard</TabsTrigger>
            <TabsTrigger value="agents">Agents</TabsTrigger>
            <TabsTrigger value="history">History</TabsTrigger>
          </TabsList>

          {/* Dashboard Tab */}
          <TabsContent value="dashboard" className="space-y-6">
            {/* Stats */}
            {stats && (
              <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-4">
                <StatsCard
                  title="Total Tasks"
                  value={stats.total_tasks}
                  icon={Activity}
                  description="All tasks processed"
                />
                <StatsCard
                  title="Completed"
                  value={stats.completed_tasks}
                  icon={CheckCircle2}
                  description={`${stats.success_rate.toFixed(1)}% success rate`}
                />
                <StatsCard
                  title="Failed"
                  value={stats.failed_tasks}
                  icon={AlertCircle}
                  description="Tasks that encountered errors"
                />
                <StatsCard
                  title="Active Agents"
                  value={stats.total_agents}
                  icon={Brain}
                  description="Specialist agents available"
                />
              </div>
            )}

            {/* Task Submission and Results */}
            <div className="grid gap-6 lg:grid-cols-2">
              <div className="space-y-6">
                <TaskForm onSubmit={handleTaskSubmit} isLoading={isLoading} />

                {error && (
                  <Card className="border-destructive">
                    <CardContent className="pt-6">
                      <div className="flex items-center gap-2 text-destructive">
                        <AlertCircle className="w-4 h-4" />
                        <p className="text-sm font-medium">{error}</p>
                      </div>
                    </CardContent>
                  </Card>
                )}
              </div>

              <ResultDisplay result={currentResult} />
            </div>
          </TabsContent>

          {/* Agents Tab */}
          <TabsContent value="agents" className="space-y-6">
            <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-3">
              {agentsList.map((agent) => (
                <AgentCard key={agent.agent_type} agent={agent} />
              ))}
            </div>
          </TabsContent>

          {/* History Tab */}
          <TabsContent value="history" className="space-y-6">
            <Card>
              <CardHeader>
                <CardTitle>Task History</CardTitle>
                <CardDescription>
                  View all previously executed tasks
                </CardDescription>
              </CardHeader>
              <CardContent>
                {history.length === 0 ? (
                  <div className="text-center py-12 text-muted-foreground">
                    <Clock className="w-12 h-12 mx-auto mb-4 opacity-50" />
                    <p>No tasks in history yet</p>
                  </div>
                ) : (
                  <ScrollArea className="h-[600px]">
                    <div className="space-y-3">
                      {history.map((item, idx) => (
                        <div
                          key={idx}
                          className="p-4 border rounded-lg space-y-2"
                        >
                          <div className="flex items-center justify-between">
                            <div className="flex items-center gap-2">
                              <Badge variant="outline" className="capitalize">
                                {item.task.agent}
                              </Badge>
                              <Badge
                                variant={
                                  item.response.status === "completed"
                                    ? "secondary"
                                    : "destructive"
                                }
                              >
                                {item.response.status}
                              </Badge>
                            </div>
                          </div>
                          <p className="text-sm text-muted-foreground">
                            {item.task.description}
                          </p>
                          {item.response.error && (
                            <p className="text-sm text-destructive">
                              Error: {item.response.error}
                            </p>
                          )}
                        </div>
                      ))}
                    </div>
                  </ScrollArea>
                )}
              </CardContent>
            </Card>
          </TabsContent>
        </Tabs>
      </main>

      {/* Footer */}
      <footer className="border-t mt-12">
        <div className="container mx-auto px-4 py-6">
          <p className="text-center text-sm text-muted-foreground">
            Built with Claude 3.5 Sonnet, Next.js, and vectorbtpro
          </p>
        </div>
      </footer>
    </div>
  )
}
