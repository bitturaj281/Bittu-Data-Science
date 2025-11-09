from sqlalchemy import *
from database import *

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)
    mobile = Column(String(15), unique=True, index=True, nullable=False)