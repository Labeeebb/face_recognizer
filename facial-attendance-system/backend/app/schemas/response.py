# Common response schemas

from pydantic import BaseModel
from typing import Any, List, Optional

class ResponseBase(BaseModel):
    success: bool
    message: str
    data: Optional[Any] = None

class PaginatedResponse(ResponseBase):
    total: int
    page: int
    page_size: int
    items: List[Any]