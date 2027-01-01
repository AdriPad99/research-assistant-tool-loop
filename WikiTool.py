import os
import anthropic
import instructor
import requests
from dotenv import load_dotenv
from WikiToolResponseModel import WikiToolResponseModel

def wikipedia_tool(topic: str) -> dict:

    headers = {"User-Agent": "personal-research-assistant/1.0 (educational project)"}
    with requests.get(f"https://en.wikipedia.org/api/rest_v1/page/summary/{topic}", headers=headers) as result:
        result = result.json()

    load_dotenv()
    anthropic_api_key = os.getenv("ANTHROPIC_API_KEY")

    claude = instructor.from_anthropic(anthropic.Anthropic(api_key=anthropic_api_key), mode=instructor.Mode.ANTHROPIC_REASONING_TOOLS)

    prompt = f"""
    You are a helpful assistant that excels at taking JSON objects and doing research on the contents within the object.
    Below I am going to provide you with a subject that's within a JSON object, and I want you to do research on the topic.

    <json_subject>
        {result}
    </json_subject>

    Within this research I also want to to take a central figure associated with the research topic and find their birthplace.
    """

    MODEL = "claude-sonnet-5-6"

    response = claude.messages.create(
        model=MODEL,
        max_tokens=8096,
        messages=[{
            "role": "user",
            "content": prompt
        }],
        response_model=WikiToolResponseModel
    )

    return response.model_dump()