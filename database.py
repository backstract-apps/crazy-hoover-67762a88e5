

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-0de6c77c53234ccb8d0c1bee16e8339d-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzQ2MTQyNTIsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQyZjQwLTgwMDEtNzU5YS04NGEwLTY5MjVkYjExMzA3NSJdfSwicnciOnsibnMiOlsiMDE5ZDJmNDAtODAwMS03NTlhLTg0YTAtNjkyNWRiMTEzMDc1Il19fSwicmlkIjoiMGJhNTQwZWQtMDcwNy00NGI2LWEyZWEtMmJlOTkzMDk3ZTk5In0.U2KpZyKuwRXhpQHAQugxBeBwdXok0Fs2f_jMN-FKufStSzg9CfIHpig3SmyUd7XTW3AtsWSKsXHRDXQRG7LsBA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

