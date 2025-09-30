from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime

import crud, models, schemas
from database import engine, SessionLocal

# Create tables if not exist
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Stock Rewards API")

# Dependency: get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# --------- ROUTES ---------

# 1. POST /reward
@app.post("/reward", response_model=schemas.RewardResponse)
def create_reward(reward: schemas.RewardCreate, db: Session = Depends(get_db)):
    return crud.create_reward(db=db, reward=reward)


# 2. GET /today-stocks/{userId}
@app.get("/today-stocks/{user_id}", response_model=List[schemas.RewardResponse])
def get_today_rewards(user_id: int, db: Session = Depends(get_db)):
    return crud.get_today_rewards(db=db, user_id=user_id)


# 3. GET /historical-inr/{userId}
@app.get("/historical-inr/{user_id}")
def get_historical_inr(user_id: int, db: Session = Depends(get_db)):
    return crud.get_historical_inr(db=db, user_id=user_id)


# 4. GET /stats/{userId}
@app.get("/stats/{user_id}")
def get_stats(user_id: int, db: Session = Depends(get_db)):
    return crud.get_stats(db=db, user_id=user_id)
