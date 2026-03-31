

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-8e9cf2497748415380dfabe290bc90c9-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzQ5MzM1NDMsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ0MjQ4LTY4MDEtN2E5Mi04NGMyLTkyZTJjYTJjZWJkMiJdfSwicnciOnsibnMiOlsiMDE5ZDQyNDgtNjgwMS03YTkyLTg0YzItOTJlMmNhMmNlYmQyIl19fSwicmlkIjoiNzI0ZGUxZjEtMjAwYS00YmE0LWI3MzctZDI5MWMwNjNlOWFjIn0._KTLNRAIZlNddwbxSU-v2NFiz3p-5iSc2KHu-Rg5UbQjw9ycu4A5ZSoAPJX2E8HV_qNBzenNFlMvh_eVhPxHDg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

