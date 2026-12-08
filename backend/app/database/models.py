from sqlalchemy import Column, Integer, String, Text
from backend.app.database.connection import Base

class Ticket(Base):
    __tablename__="tickets"
    
    id=Column(Integer,primary_key=True,index=True)
    employee_name=Column(String(50),nullable=False)
    description=Column(Text,nullable=False)
    status=Column(String(20),default="Open")
    
    category = Column(String(30), nullable=True)
    priority = Column(String(20), nullable=True)
    assigned_team = Column(String(50), nullable=True)
    reasoning = Column(Text, nullable=True)
    