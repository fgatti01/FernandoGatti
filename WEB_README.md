# VectorBT Pro Agent System - Web Interface

Beautiful web interface for the VectorBT Pro Agent System built with Next.js, shadcn/ui, and Tailwind CSS v3.

## Features

- 🎨 **Modern UI** - Built with shadcn/ui and Tailwind CSS
- 🌓 **Dark Mode** - Beautiful dark theme by default
- 📊 **Real-time Stats** - View system statistics and agent usage
- 🤖 **Agent Dashboard** - See all available specialist agents
- 📝 **Task Submission** - Natural language task interface
- 📈 **Results Visualization** - Beautiful display of task results
- 📜 **Task History** - Track all processed tasks
- ⚡ **Fast & Responsive** - Optimized for performance

## Architecture

```
┌─────────────────────┐
│   Next.js Frontend  │
│   (Port 3000)       │
└──────────┬──────────┘
           │
           │ REST API
           │
┌──────────▼──────────┐
│  FastAPI Backend    │
│  (Port 8000)        │
└──────────┬──────────┘
           │
           │
┌──────────▼──────────┐
│   Agent System      │
│  (7 Specialists +   │
│   Master Agent)     │
└─────────────────────┘
```

## Quick Start

### 1. Start the Backend

```bash
# From project root
cd backend

# Install dependencies (first time only)
pip install -r requirements.txt

# Make sure parent requirements are also installed
pip install -r ../requirements.txt

# Start the FastAPI server
python main.py
```

The backend will start on `http://localhost:8000`

### 2. Start the Frontend

```bash
# Open a new terminal
cd frontend

# Install dependencies (first time only)
npm install

# Create environment file
cp .env.local.example .env.local

# Start the development server
npm run dev
```

The frontend will start on `http://localhost:3000`

### 3. Open Your Browser

Navigate to `http://localhost:3000` to see the web interface!

## Environment Setup

### Backend (.env in root directory)

```bash
ANTHROPIC_API_KEY=your_api_key_here
```

### Frontend (.env.local)

```bash
NEXT_PUBLIC_API_URL=http://localhost:8000
```

## Usage Guide

### Dashboard Tab

The main dashboard shows:
- **System Statistics** - Total tasks, success rate, active agents
- **Task Submission Form** - Submit tasks in natural language
- **Quick Examples** - Click to try example requests
- **Results Display** - View task results, plans, and summaries

### Agents Tab

View all 7 specialist agents:
- Portfolio Agent
- Indicator Agent
- Backtest Agent
- Data Agent
- Optimization Agent
- Visualization Agent
- Risk Agent

Each card shows:
- Agent capabilities
- Example tasks
- Current status

### History Tab

View all previously executed tasks:
- Task descriptions
- Agent used
- Status (completed/failed)
- Error messages if any

## Example Workflows

### 1. Simple Request

```
1. Go to Dashboard tab
2. Click an example request or type your own
3. Click "Submit Task"
4. View results in real-time
```

### 2. Complex Multi-Agent Request

```
Type: "I need to:
1. Fetch data for AAPL, GOOGL, MSFT
2. Create RSI and MACD indicators
3. Backtest a momentum strategy
4. Optimize parameters
5. Show risk metrics"

The Master Agent will:
- Analyze your request
- Create a task plan
- Delegate to appropriate agents
- Synthesize the results
```

## API Endpoints

The backend exposes these REST endpoints:

### GET /api/agents
Get all available agents and their capabilities

### GET /api/agents/{agent_type}
Get specific agent information

### POST /api/process
Process a task request
```json
{
  "request": "Your task description"
}
```

### GET /api/history
Get task execution history

### GET /api/stats
Get system statistics

### DELETE /api/history
Clear task history

## Project Structure

```
frontend/
├── app/
│   ├── globals.css          # Tailwind + shadcn theme
│   ├── layout.tsx           # Root layout
│   └── page.tsx             # Main dashboard page
├── components/
│   ├── ui/                  # shadcn/ui components
│   │   ├── button.tsx
│   │   ├── card.tsx
│   │   ├── input.tsx
│   │   ├── textarea.tsx
│   │   ├── badge.tsx
│   │   ├── tabs.tsx
│   │   ├── separator.tsx
│   │   └── scroll-area.tsx
│   ├── agent-card.tsx       # Agent display component
│   ├── task-form.tsx        # Task submission form
│   ├── result-display.tsx   # Results visualization
│   └── stats-card.tsx       # Statistics cards
├── lib/
│   └── utils.ts             # Utility functions
├── package.json
├── tailwind.config.ts
└── tsconfig.json

backend/
├── main.py                  # FastAPI server
└── requirements.txt         # Python dependencies
```

## Customization

### Theme

The theme is configured in `frontend/app/globals.css` with CSS variables. Both light and dark modes are supported (dark mode is default).

To change colors, modify the HSL values in the CSS file:

```css
:root {
  --primary: 0 0% 9%;
  --secondary: 0 0% 96.1%;
  /* ... etc */
}
```

### Components

All components use shadcn/ui and can be customized:
- Edit component files in `frontend/components/`
- Modify variants in component definitions
- Add new components as needed

### Layout

Modify `frontend/app/page.tsx` to change:
- Dashboard layout
- Tab structure
- Component arrangement

## Development

### Frontend Development

```bash
cd frontend

# Development server with hot reload
npm run dev

# Build for production
npm run build

# Start production server
npm start

# Lint code
npm run lint
```

### Backend Development

```bash
cd backend

# Run with auto-reload
uvicorn main:app --reload

# Run on specific port
uvicorn main:app --port 8000 --reload

# View API docs
# Navigate to http://localhost:8000/docs
```

## Deployment

### Frontend (Vercel)

```bash
cd frontend
npm run build
# Deploy to Vercel or your hosting platform
```

### Backend (Any Python hosting)

```bash
cd backend
# Set environment variables
# Deploy with uvicorn or gunicorn
uvicorn main:app --host 0.0.0.0 --port 8000
```

## Troubleshooting

### CORS Errors

If you see CORS errors:
1. Make sure backend is running on port 8000
2. Check `NEXT_PUBLIC_API_URL` in frontend/.env.local
3. Verify CORS settings in backend/main.py

### API Connection Failed

1. Ensure backend is running: `http://localhost:8000`
2. Check if `ANTHROPIC_API_KEY` is set
3. Verify network connectivity

### UI Not Loading

1. Clear Next.js cache: `rm -rf .next`
2. Reinstall dependencies: `rm -rf node_modules && npm install`
3. Check browser console for errors

## Technologies Used

### Frontend
- **Next.js 14** - React framework
- **TypeScript** - Type safety
- **Tailwind CSS v3** - Styling
- **shadcn/ui** - UI components
- **Lucide React** - Icons
- **Radix UI** - Accessible primitives

### Backend
- **FastAPI** - Modern Python web framework
- **Uvicorn** - ASGI server
- **Pydantic** - Data validation
- **Anthropic SDK** - Claude API integration

## Performance

- ⚡ Fast page loads with Next.js
- 🎯 Efficient state management
- 📦 Optimized bundle size
- 🔄 Automatic code splitting
- 💾 API response caching

## Contributing

Improvements welcome:
- Enhanced visualizations
- More statistics
- Agent performance metrics
- Real-time updates with WebSockets
- Export functionality
- Search and filters

## License

MIT License

---

Built with ❤️ using Next.js, shadcn/ui, and FastAPI
