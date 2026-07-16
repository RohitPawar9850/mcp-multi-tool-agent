from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent
from langchain_groq import ChatGroq

from dotenv import load_dotenv
load_dotenv()

import asyncio


async def main():

    client = MultiServerMCPClient(
        {
            "Math": {
                "command": "python",
                "args": ["mathserver.py"],
                "transport": "stdio",
            },
            "Weather": {
                "url": "http://localhost:8000/mcp",
                "transport": "streamable-http",
            },
        }
    )

    tools = await client.get_tools()

    model = ChatGroq(model="openai/gpt-oss-120b")

    agent = create_agent(
        model=model,
        tools=tools,
    )

    # ❌ no await here
    math_response = await agent.ainvoke(
    {
        "messages": [
            {
                "role": "system",
                "content": "Always use math tools for calculations"
            },
            {
                "role": "user",
                "content": "What is 5 + 3 * (10*5)?"
            }
        ]
    }
)

    response =await agent.ainvoke(
    {
        "messages": [
            {
                "role": "user",
                "content": "What is the weather in Solapur?",
            }
        ]
    }
)

    print("=" * 50)
    print("MATH QUERY RESPONSE:")
    print("=" * 50)
    for msg in math_response["messages"]:
        print("TYPE:", type(msg).__name__)

        if hasattr(msg, "content"):
            print("Content:", msg.content)

        if hasattr(msg, "tool_calls") and msg.tool_calls:
            print("Tool calls:", msg.tool_calls)

        if hasattr(msg, "name") and msg.name:
            print("Tool name:", msg.name)

        print("-----")

    print("\n" + "=" * 50)
    print("WEATHER QUERY RESPONSE:")
    print("=" * 50)
    for msg in response["messages"]:
        print("TYPE:", type(msg).__name__)

        if hasattr(msg, "content"):
            print("Content:", msg.content)

        if hasattr(msg, "tool_calls") and msg.tool_calls:
            print("Tool calls:", msg.tool_calls)

        if hasattr(msg, "name") and msg.name:
            print("Tool name:", msg.name)

        print("-----")


asyncio.run(main())