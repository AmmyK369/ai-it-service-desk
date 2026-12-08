from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import uuid
from backend.app.agents.triage import triage_ticket

from backend.app.schemas.ticket import TicketCreate, TicketResponse, TicketStatusUpdate
from backend.app.database.connection import engine, Base, get_db
from backend.app.database import models

Base.metadata.create_all(bind=engine)

app=FastAPI(title="AI IT Service Desk")

@app.get("/")
def home():
    return {"message": "AI IT Service Desk is running!"}

@app.post("/tickets",response_model=TicketResponse)
def create_ticket(ticket:TicketCreate, db: Session = Depends(get_db)):
    
    new_ticket=models.Ticket(  #create ticket object
        employee_name=ticket.employee_name,
        description= ticket.description
    )
    
    try:
        triage_result = triage_ticket(ticket.description)
        
        new_ticket.category = triage_result["category"]
        new_ticket.priority = triage_result["priority"]
        new_ticket.assigned_team = triage_result["assigned_team"]
        new_ticket.reasoning = triage_result["reasoning"]
        
    except Exception:
        new_ticket.category = "Other"
        new_ticket.priority = "Medium"
        new_ticket.assigned_team = "IT Support Team"
        new_ticket.reasoning = (
            "AI triage unavailable. Manual review required."
        )
    db.add(new_ticket)
    db.commit()
    db.refresh(new_ticket)  #Retrieves database-generated values, such as its ID
    
    return new_ticket

@app.get("/tickets",response_model=list[TicketResponse])
def get_tickets(db: Session = Depends(get_db)):
    
    tickets = db.query(models.Ticket).all()  #Retrieves all tickets
    
    return tickets

@app.patch("/tickets/{ticket_id}/status",response_model=TicketResponse)
def update_ticket_status(
    ticket_id:int,
    update:TicketStatusUpdate,
    db: Session = Depends(get_db)
):
    ticket = db.query(models.Ticket).filter(
        models.Ticket.id == ticket_id
    ).first()
    
    if ticket is None:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )
    
    ticket.status=update.status
    
    db.commit()
    db.refresh(ticket)
    
    return ticket
        
    