from pydantic import BaseModel
from typing import List

class RoutineRequest(BaseModel):
    user_input: str

class RoutineSection(BaseModel):
    title: str
    steps: List[str]

class RoutineResponse(BaseModel):
    sections: List[RoutineSection]
    notes: List[str]
