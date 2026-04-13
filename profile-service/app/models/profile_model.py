from sqlalchemy import Column, Integer, String
from app.core.database import Base

class Profile(Base):
    __tablename__ = "profiles"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, nullable=False)
    bio = Column(String, nullable=True)
    foto = Column(String, nullable=True)