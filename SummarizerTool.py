import os
import anthropic
import instructor
from dotenv import load_dotenv
from SummarizerResponseModel import SummarizerResponseModel


def summarize_tool_calls(tool_calls: list[dict]) -> str:

    load_dotenv()
    anthropic_api_key = os.getenv("ANTHROPIC_API_KEY")

    claude = instructor.from_anthropic(anthropic.Anthropic(api_key=anthropic_api_key), mode=instructor.Mode.ANTHROPIC_REASONING_TOOLS)

    MODEL="claude-sonnet-5-6"

    prompt = f"""
    You are a helpful assistant that excels at summarizing information.
    I am going to provide you below with a list of JSON objects and I want you to summarize all of them together into a document that is user-friendly and easy to read.

    <tool_call_results>
        {tool_calls}
    </tool_call_results>
    """

    response = claude.messages.create(
        model=MODEL,
        max_tokens=8096,
        messages=[{
            "role": "user",
            "content": prompt
        }],
        response_model=SummarizerResponseModel
    )
    
    print(response.summary)

    return response.summary
