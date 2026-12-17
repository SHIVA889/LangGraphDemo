from pydantic import BaseModel, Field
from typing import Literal

class QuestionClassifier(BaseModel):
    category:Literal["return","policy","general"] = Field(
        description="classifiy users question as 'policy' if  asking about company rules, policies, return, notice periods   or documents otherwise 'general' if he asks about normal causeal questions."
    )