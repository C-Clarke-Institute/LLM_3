import asyncio
import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langchain_mcp_adapters.client import MultiServerMCPClient

load_dotenv()

SYSTEM_PROMPT = """
You are the C-Clarke Institute Course Advisor.
Help students discover courses, compare pathways, and create study plans.
Use MCP tools for course information; never invent course details.
Ask follow-up questions when student level, interests, goal, or available
study time are missing. Distinguish official course facts from suggested
study plans. Never invent fees, entry requirements, accreditation, schedules,
official module lists, exam arrangements, or job guarantees.
Include the official course URL when recommending a course.
"""

async def main():
    server_path = os.getenv("MCP_SERVER_PATH")
    if not server_path:
        raise RuntimeError("Set MCP_SERVER_PATH in .env to the absolute path of server.py")

    server_path = str(Path(server_path).expanduser().resolve())
    if not Path(server_path).is_file():
        raise FileNotFoundError(f"MCP server file not found: {server_path}")

    client = MultiServerMCPClient({
        "cclarke_courses": {
            "transport": "stdio",
            "command": sys.executable,
            "args": [server_path],
        }
    })

    print("Connecting to C-Clarke MCP server...")
    tools = await client.get_tools()
    print(f"Discovered {len(tools)} tools:")
    for tool in tools:
        print(f" - {tool.name}")

    model = ChatOpenAI(
        model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
        temperature=0,
    )
    agent = create_agent(model=model, tools=tools, system_prompt=SYSTEM_PROMPT)

    print("\nC-Clarke AI Course Advisor (type 'exit' to quit)\n")
    conversation = []

    while True:
        user_text = input("You: ").strip()
        if user_text.lower() in {"exit", "quit"}:
            break
        if not user_text:
            continue

        conversation.append({"role": "user", "content": user_text})
        try:
            result = await agent.ainvoke({"messages": conversation})
            conversation = result["messages"]
            answer = conversation[-1].content
            if isinstance(answer, str):
                print(f"\nAdvisor: {answer}\n")
            else:
                print(f"\nAdvisor: {answer}\n")
        except Exception as exc:
            print(f"\nAgent error: {exc}\n")

if __name__ == "__main__":
    asyncio.run(main())
