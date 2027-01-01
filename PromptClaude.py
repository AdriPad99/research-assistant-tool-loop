import os
import json
import instructor
from dotenv import load_dotenv
import anthropic
from ToolSchemas import tools
from ToolCall import tool_call
from ToolCallResultSchema import ToolCallResultSchema

def prompt_claude(chat_history: list[dict], last_tool:list) -> dict:

    load_dotenv()
    anthropic_api_key = os.getenv("ANTHROPIC_API_KEY")

    claude = instructor.from_anthropic(anthropic.Anthropic(api_key=anthropic_api_key), mode=instructor.Mode.ANTHROPIC_REASONING_TOOLS)

    MODEL = "claude-sonnet-5-6"

    response = claude.messages.create(
        model=MODEL,
        max_tokens=8096,
        messages=chat_history,
        tools=tools,
        response_model=ToolCallResultSchema
    )

    chat_history.append({"role": "assistant", "content": json.dumps(response.model_dump())})

    tool_needed = response.tool_name
    tool_input = response.params
    
    print(f"Calling {tool_needed}...")
    
    last_tool[0] = response.tool_name

    result = tool_call(tool_needed, tool_input, chat_history)

    chat_history.append({"role": "user", "content": json.dumps(result, default=str)})

    return response.model_dump()