# Wedding Planner Agent 💍

A sophisticated Wedding Planner Agent built with [LangGraph](https://github.com/langchain-ai/langgraph). This agent acts as a centralized coordinator that delegates tasks to specialized sub-agents to provide a comprehensive wedding planning experience, including travel, venue selection, and music curation.

## 🤖 Agents & Tools

The system consists of a **Coordinator Agent** and three specialized sub-agents:

- **Travel Agent**: Finds optimal flight options using the **Kiwi MCP** server. It optimizes for price, duration, and wedding-appropriate timelines.
- **Venue Agent**: Discovers perfect wedding venues using **Tavily Web Search**, filtering by location, capacity, and reviews.
- **Playlist Agent**: Curates customized wedding music by querying a **SQLite (Chinook)** database, calculating durations and costs.

## 🚀 Getting Started

### Prerequisites

- [Python 3.13+](https://www.python.org/)
- [uv](https://github.com/astral-sh/uv) (Recommended package manager)

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/mahesh-yadav/wedding_planner_agent.git
   cd wedding_planner_agent
   ```

2. **Install dependencies:**
   ```bash
   uv sync
   ```

3. **Set up environment variables:**
   Copy the example environment file and fill in your API keys:
   ```bash
   cp .env.example .env
   ```
   Required keys:
   - `OPENAI_API_KEY`: For the LLM.
   - `TAVILY_API_KEY`: For web searching venues.

### 💻 Local Development

Run the agent in development mode using LangGraph Dev:

```bash
uv run langgraph dev
```

This will start the LangGraph API server, which you can then connect to via [LangGraph Studio](https://github.com/langchain-ai/langgraph-studio) for visual debugging and interaction.
