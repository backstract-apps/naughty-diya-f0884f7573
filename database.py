

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-8a5c70bb17df47b393c7d1fb4efd973b-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzQ5NDgwNzQsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ0MzI2LTIyMDEtN2VkYy05Mzg4LTJkYjVmZmQzYTY0YSJdfSwicnciOnsibnMiOlsiMDE5ZDQzMjYtMjIwMS03ZWRjLTkzODgtMmRiNWZmZDNhNjRhIl19fSwicmlkIjoiYmIwYjllMTEtN2Y2My00NjcxLWI4NGQtMmIyZDE1ODc2MjQwIn0.y2AHDL16WQltHFBHYtl194S7zY5cBb35BWEPn2QUHivzjmrx_HZVrsIgl1tf3Y0IEdIvwjm4Afa0DnTKIBDVAQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

