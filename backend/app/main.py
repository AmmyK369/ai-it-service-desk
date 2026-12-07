from fastapi import FastAPI
from backend.app.schemas.ticket import TicketCreate
import uuid

app=FastAPI(title="AI IT Service Desk")

@app.get("/")
def home():
    return {"message": "AI IT Service Desk is running!"}

@app.post("/tickets")
def create_ticket(ticket:TicketCreate):
    ticket_id = str(uuid.uuid4())
    
    return {
        "ticket_id": ticket_id,
        "employee_name": ticket.employee_name,
        "description": ticket.description,
        "status": "Open"
    }

