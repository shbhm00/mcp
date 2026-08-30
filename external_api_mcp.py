from mcp.server.fastmcp import FastMCP
import httpx

mcp = FastMCP(name="Weather-api-mcp")

@mcp.tool()
def get_weather(city: str) -> dict:
    """Get the current weather for a given city."""
    url = f"https://wttr.in/{city}?format=j1" 

    try:
        response = httpx.get(url)
        response.raise_for_status()
        data = response.json()
        current_condition = data['current_condition'][0]
        return {
            "city": city,
            "temp": current_condition['temp_C'],
            "feels_like": current_condition['FeelsLikeC'],
            "humidity": current_condition['humidity'],
            "desc": current_condition['weatherDesc'][0]['value'],
        }
    except httpx.RequestError as e:
        return {"error": f"An error occurred while requesting weather data: {e}"}


@mcp.tool()
def get_simple_weather(city: str) -> dict:
    """Get a simple weather summary for a given city."""
    url = f"https://wttr.in/{city}?format=j1"

    try:
        response = httpx.get(url)
        response.raise_for_status()
        data = response.json()
        current_condition = data['current_condition'][0]
        return {
            "temp": current_condition['temp_F'],
            "desc": current_condition['weatherDesc'][0]['value'],
        }
    except httpx.RequestError as e:
        return {"error": f"An error occurred while requesting weather data: {e}"}


if __name__ == "__main__":
    mcp.run()