from sqlalchemy import Column, Integer, Float, String, DateTime
from sqlalchemy.ext.declarative import declarative_base
from geoalchemy2 import Geometry
import datetime

Base = declarative_base()

class MicroClimateData(Base):
    __tablename__ = 'microclimate_data'
    id = Column(Integer, primary_key=True, index=True)
    webcam_url = Column(String, index=True)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)
    sunlight = Column(Float)
    rain = Column(Float)
    wind = Column(Float)
    location = Column(Geometry('POINT'))
