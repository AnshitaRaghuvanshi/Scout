from dataclasses import dataclass
import os
import requests
from scout.core import MCPServer, Tool, ToolParameter, ToolResult, ServerType

@dataclass
class WeatherServer(MCPServer):
    """MCP Server for fetching weather data via OpenWeatherMap"""

    base_url: str = "https://api.openweathermap.org/data/2.5"

    def __post_init__(self):
        self.api_key = os.getenv("OPENWEATHER_API_KEY")
        if not self.api_key:
            raise ValueError("OPENWEATHER_API_KEY not set")
        
    @property
    def server_type(self):
        return ServerType.WEATHER.value
    
    def get_tools(self) -> list[Tool]:
        return [
            Tool(
                name="get_current_weather",
                description="Get current weather for a city",
                parameters=[
                    ToolParameter(
                        name="city",
                        type="string",
                        description="City name example Jaipur, Tokyo",
                        required=True
                    )
                ],
                server_type=ServerType.WEATHER
            ),
            Tool(
                name="get_weather_forecast",
                description="Get 5 day weather forecast",
                parameters=[
                    ToolParameter(
                        name="city",
                        type="string",
                        description="City name example Tokyo",
                        required=True
                    )
                ],
                server_type=ServerType.WEATHER
            )
        ]
    
    def execute(self, tool_name: str, params: dict):
        if tool_name == "get_current_weather":
            return self._get_current_weather(params["city"])
        elif tool_name == "get_weather_forecast":
            return self._get_weather_forecast(params["city"])
        return ToolResult(
            tool_name=tool_name,
            success=False,
            data=None,
            error=f"Unknown tool: {tool_name}"
        )
    
    def _get_current_weather(self, city: str) -> ToolResult:
        try:
            response = requests.get(
                f"{self.base_url}/weather",
                params={
                    "q": city,
                    "appid": self.api_key,
                    "units": "metric",
                },
            )
            response.raise_for_status()
            data = response.json()
            return ToolResult(
                tool_name="get_current_weather",
                success=True,
                data={
                    "city": city,
                    "temperature": data["main"]["temp"],
                    "feels_like": data["main"]["feels_like"],
                    "humidity": data["main"]["humidity"],
                    "description": data["weather"][0]["description"],
                    "wind_speed": data["wind"]["speed"]
                }
            )
        except Exception as e:
            return ToolResult(
                tool_name="get_current_weather",
                success=False,
                data=None,
                error=str(e)
            )
    
    def _get_weather_forecast(self, city: str) -> ToolResult:
        try:
            response = requests.get(
                f"{self.base_url}/forecast",
                params={
                    "q": city,
                    "appid": self.api_key,
                    "units": "metric",
                    "cnt": 40
                }
            )
            response.raise_for_status()
            data = response.json()
            forecasts = [
                {
                    "datetime": item["dt_txt"],
                    "temperature": item["main"]["temp"],
                    "description": item["weather"][0]["description"],
                    "humidity": item["main"]["humidity"]
                }
                for item in data["list"]
            ]
            return ToolResult(
                tool_name="get_weather_forecast",
                success=True,
                data={
                    "city": city,
                    "forecasts": forecasts
                }
            )
        except Exception as e:
            return ToolResult(
                tool_name="get_weather_forecast",
                success=False,
                data=None,
                error=str(e)
            )


