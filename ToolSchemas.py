tools = [
    {
        "name": "wikipedia_tool",
        "description": "This tool calls the wikipedia API over a specific topic and gathers the response. The response is then given to a LLM that then does research on the topic",
        "input_schema": {
            "type": "object",
            "properties": {
                "topic": {
                    "type": "string",
                    "description": "The name of a topic that someone would search in Wikipedia"
                }
            },
            "required": ["topic"]
        }
    },
    {
        "name": "weather_tool",
        "description": "Weather tool that contacts a third party API, and given a latitude and longitude provides a weekly forecast of the given locations area.",
        "input_schema": {
            "type": "object",
            "properties": {
                "lat": {
                    "type": "string",
                    "description": "The latitude of the provided location"
                },
                "lon": {
                    "type": "string",
                    "description": "The longitude of the provided location"
                }
            },
            "required": ["lat", "lon"]
        }
    },
    {
        "name": "summarize_tool_calls",
        "description": "Function that takes results of multiple tool calls that have returned dicts that then takes all dicts and sends them through a LLM that summarizes the results.",
        "input_schema": {
            "type": "object",
            "properties": {
                "tool_calls": {
                    "type": "list[dict]",
                    "description": "contains all the resulting dictionaries of all tool calls"
                }
            },
            "required": ["tool_calls"]
        }
    }
]