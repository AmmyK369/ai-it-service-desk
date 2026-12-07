from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
import uuid

from backend.app.schemas.ticket import TicketCreate
from backend.app.database.connection import engine, Base, get_db
from backend.app.database import models

Base.metadata.create_all(bind=engine)

app=FastAPI(title="AI IT Service Desk")

@app.get("/")
def home():
    return {"message": "AI IT Service Desk is running!"}

@app.post("/tickets")
def create_ticket(ticket:TicketCreate, db: Session = Depends(get_db)):
    
    new_ticket=models.Ticket(  #create ticket object
        employee_name=ticket.employee_name,
        description= ticket.description
    )
    
    db.add(new_ticket)
    db.commit()
    db.refresh(new_ticket)  #Retrieves database-generated values, such as its ID
    
    return {
        "ticket_id": new_ticket.id,
        "employee_name": new_ticket.employee_name,
        "description": new_ticket.description,
        "status": new_ticket.status
    }

@app.get("/tickets")
def get_tickets(db: Session = Depends(get_db)):
    
    tickets = db.query(models.Ticket).all()  #Retrieves all tickets
    
    return tickets