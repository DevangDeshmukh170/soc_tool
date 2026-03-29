from pydantic import BaseModel
from typing import List

class IOC(BaseModel):
    type: str
    indicator: str
    source: str
    title: str
    created: str
    tags: List[str]