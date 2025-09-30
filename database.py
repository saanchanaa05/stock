from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# For local testing with SQLite
DATABASE_URL = "sqlite:///./rewards.db"

# 👉 Change to PostgreSQL if needed:
# DATABASE_URL = "postgresql://user:password@localhost:5432/yourdb"

engine = create_engine(
    DATABASE_URL, connect_args={"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()
