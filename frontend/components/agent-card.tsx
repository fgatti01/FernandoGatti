"use client"

import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { Badge } from "@/components/ui/badge"
import { Separator } from "@/components/ui/separator"
import { Brain, TrendingUp, BarChart3, Database, Gauge, LineChart, Shield } from "lucide-react"

interface AgentCardProps {
  agent: {
    agent_type: string
    description: string
    model: string
    capabilities: string[]
    example_tasks: string[]
  }
}

const iconMap: Record<string, React.ReactNode> = {
  portfolio: <TrendingUp className="w-5 h-5" />,
  indicator: <LineChart className="w-5 h-5" />,
  backtest: <BarChart3 className="w-5 h-5" />,
  data: <Database className="w-5 h-5" />,
  optimization: <Gauge className="w-5 h-5" />,
  visualization: <LineChart className="w-5 h-5" />,
  risk: <Shield className="w-5 h-5" />,
}

export function AgentCard({ agent }: AgentCardProps) {
  const icon = iconMap[agent.agent_type] || <Brain className="w-5 h-5" />

  return (
    <Card className="hover:shadow-lg transition-shadow">
      <CardHeader>
        <div className="flex items-start justify-between">
          <div className="flex items-center gap-3">
            <div className="p-2 bg-primary/10 rounded-lg">
              {icon}
            </div>
            <div>
              <CardTitle className="text-lg capitalize">{agent.agent_type} Agent</CardTitle>
              <CardDescription className="text-xs mt-1">
                {agent.model}
              </CardDescription>
            </div>
          </div>
          <Badge variant="secondary">Active</Badge>
        </div>
      </CardHeader>
      <CardContent className="space-y-4">
        <p className="text-sm text-muted-foreground">{agent.description}</p>

        <div>
          <h4 className="text-sm font-semibold mb-2">Capabilities</h4>
          <div className="flex flex-wrap gap-1.5">
            {agent.capabilities.slice(0, 5).map((cap, idx) => (
              <Badge key={idx} variant="outline" className="text-xs">
                {cap}
              </Badge>
            ))}
            {agent.capabilities.length > 5 && (
              <Badge variant="outline" className="text-xs">
                +{agent.capabilities.length - 5} more
              </Badge>
            )}
          </div>
        </div>

        <Separator />

        <div>
          <h4 className="text-sm font-semibold mb-2">Example Tasks</h4>
          <ul className="text-xs text-muted-foreground space-y-1">
            {agent.example_tasks.slice(0, 2).map((task, idx) => (
              <li key={idx} className="flex items-start">
                <span className="mr-2">•</span>
                <span>{task}</span>
              </li>
            ))}
          </ul>
        </div>
      </CardContent>
    </Card>
  )
}
