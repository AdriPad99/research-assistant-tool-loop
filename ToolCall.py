from WikiTool import wikipedia_tool
from WeatherTool import weather_tool
from SummarizerTool import summarize_tool_calls

def tool_call(tool_name: str, tool_params: dict, chat_history: list[dict]) -> dict:

    if tool_name == "wikipedia_tool":
        topic = tool_params.get("topic") or tool_params.get("query")
        return wikipedia_tool(topic)

    if tool_name == "weather_tool":
        lat = tool_params.get("lat") or tool_params.get("latitude")
        lon = tool_params.get("lon") or tool_params.get("longitude")
        return weather_tool(lat, lon)
    
    if tool_name == "summarize_tool_calls":
        return summarize_tool_calls(chat_history)