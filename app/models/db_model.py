from sqlalchemy import Column, Integer, String
from app.base import Base

# am creat tabela requests din bd SQLite
class MathRequest(Base):
    __tablename__ = "requests"

    id = Column(Integer, primary_key=True, index=True)
    operation = Column(String, nullable=False)
    input = Column(String, nullable=False)
    result = Column(String, nullable=False)