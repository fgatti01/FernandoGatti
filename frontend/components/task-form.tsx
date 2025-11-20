"use client"

import { useState } from "react"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { Button } from "@/components/ui/button"
import { Textarea } from "@/components/ui/textarea"
import { Send, Loader2 } from "lucide-react"

interface TaskFormProps {
  onSubmit: (request: string) => Promise<void>
  isLoading: boolean
}

const exampleRequests = [
  "Create a momentum strategy using RSI and backtest it",
  "Optimize portfolio weights for maximum Sharpe ratio",
  "Fetch data for AAPL and analyze risk metrics",
  "Build a mean reversion strategy with Bollinger Bands",
]

export function TaskForm({ onSubmit, isLoading }: TaskFormProps) {
  const [request, setRequest] = useState("")

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    if (!request.trim() || isLoading) return

    await onSubmit(request)
    setRequest("")
  }

  const handleExampleClick = (example: string) => {
    setRequest(example)
  }

  return (
    <Card>
      <CardHeader>
        <CardTitle>Submit Task</CardTitle>
        <CardDescription>
          Ask the agent system anything about vectorbtpro
        </CardDescription>
      </CardHeader>
      <CardContent className="space-y-4">
        <form onSubmit={handleSubmit} className="space-y-4">
          <div>
            <Textarea
              placeholder="E.g., Create a momentum strategy using RSI and MACD indicators..."
              value={request}
              onChange={(e) => setRequest(e.target.value)}
              className="min-h-[120px]"
              disabled={isLoading}
            />
          </div>

          <Button
            type="submit"
            className="w-full"
            disabled={!request.trim() || isLoading}
          >
            {isLoading ? (
              <>
                <Loader2 className="mr-2 h-4 w-4 animate-spin" />
                Processing...
              </>
            ) : (
              <>
                <Send className="mr-2 h-4 w-4" />
                Submit Task
              </>
            )}
          </Button>
        </form>

        <div className="space-y-2">
          <p className="text-sm font-medium">Quick Examples:</p>
          <div className="grid grid-cols-1 gap-2">
            {exampleRequests.map((example, idx) => (
              <Button
                key={idx}
                variant="outline"
                size="sm"
                onClick={() => handleExampleClick(example)}
                disabled={isLoading}
                className="justify-start text-left h-auto py-2 px-3"
              >
                <span className="text-xs text-muted-foreground line-clamp-2">
                  {example}
                </span>
              </Button>
            ))}
          </div>
        </div>
      </CardContent>
    </Card>
  )
}
