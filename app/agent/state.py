# ========== state ========== 
from typing import TypedDict
from typing import Literal

class AgentState(TypedDict):
    questions:list[str]
    category:Literal["return","general","policy"]
    documents:list[str]
    answer:str


