# C-Clarke LangChain MCP Agent

A terminal LangChain agent that discovers and uses tools from the C-Clarke MCP server.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Edit `.env` with your OpenAI API key and the absolute path to the MCP server's `server.py`.

Example:
```env
OPENAI_API_KEY=sk-...
OPENAI_MODEL=gpt-4o-mini
MCP_SERVER_PATH=/Users/your-user/PycharmProjects/cclarke_course_mcp/server.py
```

Run:
```bash
python main.py
```

The agent starts the MCP server as a subprocess over stdio, discovers its tools,
and makes them available to LangChain. You do not need to start the MCP server separately.

## Example questions
- Show me all available courses.
- I know basic Python and want to become an AI engineer. Which course fits me?
- Compare AI Solution Developer and Advanced AI & Software Engineering.
- Create a 12-week Python and LLM study plan. I can study 6 hours per week.

OpenAI API usage may incur charges. Study-plan topics are suggestions, not the institute's
official syllabus or timetable.\n