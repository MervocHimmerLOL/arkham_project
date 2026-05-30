import os

from sqlalchemy import create_engine, MetaData
from sqlalchemy.orm import sessionmaker

from db.models import Base

DB_URL = os.getenv("DB_URL", "sqlite:///example.db")
engine = create_engine(DB_URL, echo=True)
SessionLocal = sessionmaker(bind=engine)
metadata_obj = MetaData()
# Создание таблиц (вызывай один раз при старте)
Base.metadata.create_all(engine)
