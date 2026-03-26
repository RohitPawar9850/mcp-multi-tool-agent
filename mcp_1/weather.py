from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Weather")

@mcp.tool()
async def get_weather(city : str) -> str :
    """Get the weather of location"""
    return f"The weather in {city} is sunny with a high of 25°C and a low of 15°C."


if __name__ == "__main__":
    mcp.run(transport="streamable-http")