from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base  # ahora sí funciona

class Equipment(Base):
    __tablename__ = 'flower_equipment'
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(200), nullable=False, index=True)
    quantity = Column(Integer, nullable=False, default=1)

class Reservation(Base):
    __tablename__ = 'flower_reservations'
    id = Column(Integer, primary_key=True, index=True)
    client_name = Column(String(200), nullable=False, index=True)
    equipment_id = Column(Integer, ForeignKey('flower_equipment.id'), nullable=False, index=True)
    quantity = Column(Integer, nullable=False)
    time_slot = Column(DateTime, nullable=False, index=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relación con Equipment
    equipment = relationship('Equipment')
