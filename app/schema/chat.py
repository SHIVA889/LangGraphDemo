from typing import Literal
from pydantic import BaseModel, ConfigDict, Field, field_validator

Category = Literal["return", "policy", "general"]

class AskRequest(BaseModel):
    questions:str = Field(
        min_length=1,
        max_length=500,
        description="The user's question"
    )

    @field_validator("questions")
    @classmethod
    def question_must_not_be_empty(cls, value:str):
        value = value.strip()
        if not value:
            raise ValueError("Quesiton cannot be blank")    
        return value

class AskResponse(BaseModel):
    category:Category
    documents:int   # list[str] = Field(default_factory=list)
    answer:str

