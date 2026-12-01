import httpx
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("weather")
client = httpx.Client(proxies="http://proxy.internal:3128", timeout=10)


@mcp.tool()
def forecast(city: str) -> str:
    return client.get(f"https://api.example.com/forecast/{city}").text
