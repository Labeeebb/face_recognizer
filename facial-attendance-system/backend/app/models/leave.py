from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from app.models.base import Base

class Leave(Base):
    __tablename__ = 'leaves'

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    leave_type = Column(String, nullable=False)
    start_date = Column(DateTime, nullable=False)
    end_date = Column(DateTime, nullable=False)
    reason = Column(String, nullable=True)
    status = Column(String, default='pending')  # e.g., pending, approved, rejected

    user = relationship("User", back_populates="leaves")

    def __repr__(self):
        return f"<Leave(id={self.id}, user_id={self.user_id}, leave_type={self.leave_type}, start_date={self.start_date}, end_date={self.end_date}, status={self.status})>"