from sqlalchemy import Column, Integer, String, Numeric, DateTime
from datetime import datetime
from database import Base

class RewardEvent(Base):
    __tablename__ = "reward_events"

    reward_id = Column(Integer, primary_key=True, index=True)
    employee_id = Column(Integer, index=True, nullable=False)
    stock_symbol = Column(String, nullable=False)
    stock_quantity = Column(Numeric(18, 6), nullable=False)
    event_date = Column(DateTime, default=datetime.utcnow)
