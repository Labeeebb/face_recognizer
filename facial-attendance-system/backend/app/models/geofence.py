from sqlalchemy import Column, Integer, String, Float
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class Geofence(Base):
    __tablename__ = 'geofences'

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    radius = Column(Float, nullable=False)

    def __repr__(self):
        return f"<Geofence(name={self.name}, latitude={self.latitude}, longitude={self.longitude}, radius={self.radius})>"