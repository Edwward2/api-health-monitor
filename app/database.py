from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "postgresql://monitor:monitor@db:5432/monitor"

engine = create_engine(DATABASE_URL)

Sessionmaker = sessionmaker(
	autocommit=false,
	autoflush=false,
	bind=engine
	)

base = declarative_base()