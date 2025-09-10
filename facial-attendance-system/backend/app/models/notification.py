from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.models.base import Base

class Notification(Base):
    __tablename__ = 'notifications'

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey('users.id'))
    message = Column(String, nullable=False)
    is_read = Column(Integer, default=0)  # 0 for unread, 1 for read
    created_at = Column(Integer)  # Timestamp for when the notification was created

    user = relationship("User", back_populates="notifications")