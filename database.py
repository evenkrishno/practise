from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "postgresql+psycopg2://student_database_g5g9_user:16jpb8wo626JOZRFqykUIFVrbuVPOjrw@dpg-dcq9mhbrjlhs73fl12v0-a.virginia-postgres.render.com/student_database_g5g9"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()