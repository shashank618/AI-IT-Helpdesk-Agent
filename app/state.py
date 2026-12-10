
from typing import TypedDict


class HelpdeskState(TypedDict):
    user_query: str
    category: str
    priority: str
    response: str
    status: str
