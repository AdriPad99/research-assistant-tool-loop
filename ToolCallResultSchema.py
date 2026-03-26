from pydantic import BaseModel, Field
from typing import Dict, Literal

class ToolCallResultSchema(BaseModel):

    """Schema of how the LLM should output the call for a tool call"""

    tool_name: Literal["wikipedia_tool", "weather_tool", "summarize_tool_calls"] = Field(description="Name of the tool being called — must exactly match one of the available tool names")
    params: Dict[str, str] = Field(description="The parameters for the tool, using the exact parameter names defined in the tool's input_schema")