"use client"

import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { Badge } from "@/components/ui/badge"
import { Separator } from "@/components/ui/separator"
import { ScrollArea } from "@/components/ui/scroll-area"
import { CheckCircle2, Clock, AlertCircle } from "lucide-react"

interface ResultDisplayProps {
  result: {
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
  } | null
}

export function ResultDisplay({ result }: ResultDisplayProps) {
  if (!result) {
    return (
      <Card className="h-full">
        <CardHeader>
          <CardTitle>Results</CardTitle>
          <CardDescription>
            Submit a task to see results here
          </CardDescription>
        </CardHeader>
        <CardContent className="flex items-center justify-center py-12">
          <div className="text-center text-muted-foreground">
            <Clock className="w-12 h-12 mx-auto mb-4 opacity-50" />
            <p>No results yet</p>
          </div>
        </CardContent>
      </Card>
    )
  }

  return (
    <Card className="h-full">
      <CardHeader>
        <div className="flex items-start justify-between">
          <div className="space-y-1">
            <CardTitle>Results</CardTitle>
            <CardDescription className="text-xs">
              {new Date(result.timestamp).toLocaleString()}
            </CardDescription>
          </div>
          <Badge variant="secondary" className="gap-1">
            <CheckCircle2 className="w-3 h-3" />
            {result.tasks_executed} tasks executed
          </Badge>
        </div>
      </CardHeader>
      <CardContent className="space-y-4">
        <ScrollArea className="h-[600px] pr-4">
          <div className="space-y-4">
            {/* User Request */}
            <div>
              <h4 className="text-sm font-semibold mb-2">Your Request</h4>
              <p className="text-sm bg-muted p-3 rounded-lg">
                {result.user_request}
              </p>
            </div>

            <Separator />

            {/* Task Plan */}
            <div>
              <h4 className="text-sm font-semibold mb-2">Task Plan</h4>
              {result.task_plan.analysis && (
                <p className="text-sm text-muted-foreground mb-3">
                  {result.task_plan.analysis}
                </p>
              )}
              <div className="space-y-2">
                {result.task_plan.tasks.map((task, idx) => (
                  <div
                    key={idx}
                    className="flex items-start gap-3 p-3 bg-muted/50 rounded-lg"
                  >
                    <Badge variant="outline" className="mt-0.5">
                      {idx + 1}
                    </Badge>
                    <div className="flex-1">
                      <div className="flex items-center gap-2 mb-1">
                        <span className="text-sm font-medium capitalize">
                          {task.agent_type} Agent
                        </span>
                      </div>
                      <p className="text-xs text-muted-foreground">
                        {task.description}
                      </p>
                    </div>
                  </div>
                ))}
              </div>
            </div>

            <Separator />

            {/* Summary */}
            <div>
              <h4 className="text-sm font-semibold mb-2">Summary</h4>
              <div className="prose prose-sm max-w-none">
                <div className="text-sm whitespace-pre-wrap bg-muted p-4 rounded-lg">
                  {result.summary}
                </div>
              </div>
            </div>
          </div>
        </ScrollArea>
      </CardContent>
    </Card>
  )
}
