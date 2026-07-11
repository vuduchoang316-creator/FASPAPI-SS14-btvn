from sqlalchemy import Column,String,Integer
from sqlalchemy.orm import declarative_base
from database import engine
Base = declarative_base()
class TeamModel(Base):
    __tablename__ = "teams"
    id = Column(Integer,primary_key=True,autoincrement=True)
    country_name = Column(String(100), nullable= False)
    coach_name = Column(String(100),nullable=False)
    group_name = Column(String(50),nullable=False)
    points = Column(Integer,nullable=False)

Base.metadata.create_all(bind=engine)
