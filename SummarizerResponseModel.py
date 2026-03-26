from pydantic import BaseModel, Field

class SummarizerResponseModel(BaseModel):

    """Structure of how the LLM should respond with the contents of the summary"""

    summary: str = Field(description="A cumulative description of all the information provided that's user-friendly and easy to read.")