from pydantic import BaseModel
from datetime import datetime
from typing import Optional

# Request model
class RewardCreate(BaseModel):
    user_id: int
    stock_symbol: str
    stock_quantity: float
    event_date: Optional[datetime] = None

# Response model
class RewardResponse(BaseModel):
    reward_id: int
    employee_id: int
    stock_symbol: str
    stock_quantity: float
    event_date: datetime

    class Config:
        orm_mode = True
