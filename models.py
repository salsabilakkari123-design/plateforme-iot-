from sqlalchemy import Column, Integer, Float, DateTime
from database import Base
from datetime import datetime 

class Donnee(Base):
    __tablename__ = "donnees"

    id = Column(Integer, primary_key=True, index=True)
    temperature = Column(Float)
    date_heure = Column(DateTime, default=datetime.utcnow) 