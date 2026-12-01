# C-Clarke Institute Course Advisor MCP Server

An MCP server that lets compatible AI agents discover C-Clarke Institute courses, retrieve course details, recommend pathways, and generate indicative student study plans.

## Architecture

```text
AI Agent / MCP Client
        |
        | Model Context Protocol
        v
C-Clarke Course Advisor MCP Server
        |
        +-- Tools
        |    +-- list_courses
        |    +-- search_courses
        |    +-- get_course_details
        |    +-- recommend_courses
        |    +-- create_study_plan
        |
        +-- Resource: cclarke://catalog
        +-- Prompt: student_course_advisor
        |
        v
JSON course catalog + study-plan templates
```

## Requirements

- Python 3.11+
- `uv` (recommended) or `pip`

## Run locally

```bash
uv sync
uv run python server.py
```

Using pip:

```bash
python -m venv .venv
source .venv/bin/activate       # macOS/Linux
# .venv\Scripts\activate      # Windows
pip install -e .
python server.py
```

The server uses **stdio** by default, which is appropriate when an MCP client launches it as a local subprocess. Do not run it in a normal terminal and expect a human-readable console; stdio is the protocol channel.

## Test with MCP Inspector

With the environment active, run:

```bash
npx -y @modelcontextprotocol/inspector
```

Configure the Inspector to launch the server using:

- Command: `python`
- Arguments: `/absolute/path/to/cclarke_course_mcp/server.py`

You can then list tools and call them interactively.

## MCP tools

| Tool | Purpose |
|---|---|
| `list_courses` | List all six programs |
| `search_courses` | Search by topic, level, or audience |
| `get_course_details` | Retrieve one course by ID |
| `recommend_courses` | Rank courses against a student's goals |
| `create_study_plan` | Generate a personalized learning roadmap |

Also exposed:
- Resource: `cclarke://catalog`
- Prompt: `student_course_advisor`

## Example tool inputs

Search:

```json
{
  "query": "Python LLM",
  "level": "beginner",
  "audience": "students"
}
```

Recommend:

```json
{
  "student_goal": "I want to become an AI application developer and build LLM-powered apps",
  "current_level": "beginner",
  "preferred_topics": ["Python", "LLM applications", "APIs"]
}
```

Create a study plan:

```json
{
  "course_id": "ai-solution-developer",
  "student_name": "Amal",
  "current_level": "beginner",
  "hours_per_week": 8,
  "duration_weeks": 24,
  "goal": "Build and deploy AI-powered applications using Python and LLMs"
}
```

## Connect from an MCP-compatible agent

Add the server to your MCP client's configuration using the absolute path to your Python executable and `server.py`. Example configuration shape:

```json
{
  "mcpServers": {
    "cclarke-course-advisor": {
      "command": "/absolute/path/to/project/.venv/bin/python",
      "args": ["/Users/c-clarke/PycharmProjects/weekday_batch_03/batch_3_llm_engineering/mcp-integration/cclarke_course_mcp/app/server.py"]
    }
  }
}
```

Use the equivalent MCP server configuration supported by your agent framework/client.

## Important data note

The initial catalog is based on the course summaries supplied for this implementation. The public-facing descriptions did not provide complete module syllabi, entry requirements, fees, schedules, or assessment structures. The study-plan topics are therefore **suggested learning sequences**, not official C-Clarke course modules. Confirm official details with the institute before publishing recommendations as admissions or curriculum facts.

## Next production steps

1. Move the JSON catalog into PostgreSQL or an institute-managed CMS.
2. Add an admin workflow to update course descriptions and availability.
3. Add approved module outlines, prerequisites, fees, intakes, and schedules.
4. Add student consent and authentication before saving personal study plans.
5. Add remote Streamable HTTP deployment with authentication and rate limiting.
6. Add automated tests and deployment monitoring.
