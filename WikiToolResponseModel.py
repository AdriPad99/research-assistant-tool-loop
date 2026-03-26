from pydantic import BaseModel, Field

class WikiToolResponseModel(BaseModel):

    """Schema of how the wiki tool response should look like from the LLM"""

    summary: str = Field(description="Description of the topic at hand that is user-friendly and easy to read")
    lat: str = Field(description="Latitude of the current person of interests birthplace/topics important location")
    lon: str = Field(description="Longitude of the current person of interests birthplace/topics important location")