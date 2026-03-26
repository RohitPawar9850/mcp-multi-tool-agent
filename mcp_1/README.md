# MCP Multi-Tool Agent Demo (Math + Weather)

This project demonstrates how to use **MCP (Model Context Protocol)** with
LangChain, LangGraph, and Groq model to call multiple tools from different servers.

We created:

* Math MCP server (stdio transport)
* Weather MCP server (streamable-http transport)
* MCP Client using MultiServerMCPClient
* LangGraph Agent using Groq LLM
* Tool calling with automatic selection

---

## 📂 Project Structure

```
mcp_demo/
│
├── mathserver.py
├── weather_server.py
├── client.py
├── .env
└── README.md
```

---

## ⚙️ Requirements

Install dependencies:

```
pip install langchain
pip install langgraph
pip install langchain-groq
pip install langchain-mcp-adapters
pip install python-dotenv
pip install mcp
```

Python version recommended:

```
Python 3.10+
```

---

## 🔑 Environment Variables

Create `.env` file

```
GROQ_API_KEY=your_api_key_here
```

---

## ➗ Math MCP Server

File: `mathserver.py`

```
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Math")

@mcp.tool()
def add(a:int, b:int) -> int:
    """Add two numbers"""
    return a + b

@mcp.tool()
def subtract(a:int, b:int) -> int:
    """Subtract two numbers"""
    return a - b

@mcp.tool()
def multiply(a:int, b:int) -> int:
    """Multiply two numbers"""
    return a * b


if __name__ == "__main__":
    mcp.run(transport="stdio")
```

Run:

```
python mathserver.py
```

---

## 🌤 Weather MCP Server

File: `weather_server.py`

```
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Weather")

@mcp.tool()
async def get_weather(city: str) -> str:
    """Get weather of location"""
    return f"The weather in {city} is sunny with a high of 25°C and a low of 15°C."


if __name__ == "__main__":
    mcp.run(transport="streamable-http")
```

Run:

```
python weather_server.py
```

Server runs on:

```
http://localhost:8000/mcp
```

---

## 🤖 MCP Client with LangGraph Agent

File: `client.py`

```
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent
from langchain_groq import ChatGroq

from dotenv import load_dotenv
import asyncio

load_dotenv()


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

    model = ChatGroq(model="llama3-8b-8192")

    agent = create_agent(
        model=model,
        tools=tools,
    )

    response = await agent.ainvoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": "Use tools to calculate 5 + 3 * (10*5)",
                }
            ]
        }
    )

    for m in response["messages"]:
        print(type(m).__name__, ":", getattr(m, "content", ""))

    print("\nFinal Answer:")
    print(response["messages"][-1].content)


asyncio.run(main())
```

Run:

```
python client.py
```

---

## 🔍 Example Queries

```
What is the weather in Delhi?
```

```
Use math tools to calculate 10 * 5 then add 3
```

```
Use tools to calculate 5 + 3 * (10*5)
```

---

## 🧠 Features

✅ Multi MCP servers
✅ stdio transport
✅ streamable-http transport
✅ LangGraph agent
✅ Tool calling
✅ Async tools
✅ Groq LLM
✅ Debug tool calls

---

## 🧪 Debug Tool Calls

```
for msg in response["messages"]:
    print(type(msg).__name__)
    print(msg.content)
```

---

## 🚀 Use Cases

* MCP learning
* Tool calling agents
* AI assistants
* Interview demo
* LangGraph practice
* Multi-tool orchestration

---

## ✅ Author

Rohit Pawar
