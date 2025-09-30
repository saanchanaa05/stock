from sqlalchemy.orm import Session
from datetime import datetime, date
import models, schemas


# 1. Create reward
def create_reward(db: Session, reward: schemas.RewardCreate):
    db_reward = models.RewardEvent(
        employee_id=reward.user_id,
        stock_symbol=reward.stock_symbol,
        stock_quantity=reward.stock_quantity,
        event_date=reward.event_date or datetime.utcnow(),
    )
    db.add(db_reward)
    db.commit()
    db.refresh(db_reward)
    return db_reward


# 2. Get today's rewards for a user
def get_today_rewards(db: Session, user_id: int):
    today = date.today()
    rewards = (
        db.query(models.RewardEvent)
        .filter(models.RewardEvent.employee_id == user_id)
        .filter(models.RewardEvent.event_date >= datetime.combine(today, datetime.min.time()))
        .all()
    )
    return rewards


# 3. Get historical INR values (before today)
def get_historical_inr(db: Session, user_id: int):
    today = date.today()
    rewards = (
        db.query(models.RewardEvent)
        .filter(models.RewardEvent.employee_id == user_id)
        .filter(models.RewardEvent.event_date < datetime.combine(today, datetime.min.time()))
        .all()
    )

    results = []
    for r in rewards:
        # Stub price: assume 1 share = ₹1000
        results.append({
            "date": r.event_date.date(),
            "stock": r.stock_symbol,
            "quantity": float(r.stock_quantity),
            "inr_value": float(r.stock_quantity) * 1000
        })
    return results


# 4. Get stats (today's shares + portfolio INR value)
def get_stats(db: Session, user_id: int):
    today = date.today()

    # Today's rewards
    rewards_today = (
        db.query(models.RewardEvent)
        .filter(models.RewardEvent.employee_id == user_id)
        .filter(models.RewardEvent.event_date >= datetime.combine(today, datetime.min.time()))
        .all()
    )
    grouped_today = {}
    for r in rewards_today:
        grouped_today[r.stock_symbol] = grouped_today.get(r.stock_symbol, 0) + float(r.stock_quantity)

    # All rewards (portfolio value)
    all_rewards = db.query(models.RewardEvent).filter(models.RewardEvent.employee_id == user_id).all()
    total_inr = sum(float(r.stock_quantity) * 1000 for r in all_rewards)  # stub price

    return {
        "today_shares": grouped_today,
        "portfolio_value_inr": total_inr
    }
