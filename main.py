from datetime import datetime
from typing import List
from fastapi import FastAPI, HTTPException
from models import TicketAssign, TicketCreate, TicketResponse, TicketStatus

app = FastAPI(
    title="IT Incident & Service Management Platform",
    description="A Python REST API to manage IT support tickets, assignments, and resolution times.",
    version="1.0.0",
)

# In-memory storage for quick demo and testing
tickets_db: List[dict] = []
ticket_counter = 1


@app.get("/")
def root():
    return {"message": "Welcome to IT Incident & Service Management Platform API"}


@app.post("/api/tickets", response_model=TicketResponse, status_code=201)
def create_ticket(payload: TicketCreate):
    """Employee raises a new IT support ticket."""
    global ticket_counter
    ticket = {
        "id": ticket_counter,
        "title": payload.title,
        "description": payload.description,
        "category": payload.category,
        "priority": payload.priority,
        "status": TicketStatus.OPEN,
        "created_by": payload.created_by,
        "assigned_to": None,
        "created_at": datetime.utcnow(),
        "resolved_at": None,
        "resolution_time_minutes": None,
    }
    tickets_db.append(ticket)
    ticket_counter += 1
    return ticket


@app.get("/api/tickets", response_model=List[TicketResponse])
def list_tickets():
    """List all IT support tickets."""
    return tickets_db


@app.get("/api/tickets/{ticket_id}", response_model=TicketResponse)
def get_ticket(ticket_id: int):
    """Get details of a single ticket by ID."""
    for ticket in tickets_db:
        if ticket["id"] == ticket_id:
            return ticket
    raise HTTPException(status_code=404, detail="Ticket not found")


@app.patch("/api/tickets/{ticket_id}/assign", response_model=TicketResponse)
def assign_ticket(ticket_id: int, payload: TicketAssign):
    """Admin assigns a ticket to an engineer."""
    for ticket in tickets_db:
        if ticket["id"] == ticket_id:
            ticket["assigned_to"] = payload.assigned_to
            ticket["status"] = TicketStatus.ASSIGNED
            return ticket
    raise HTTPException(status_code=404, detail="Ticket not found")


@app.patch("/api/tickets/{ticket_id}/resolve", response_model=TicketResponse)
def resolve_ticket(ticket_id: int):
    """Engineer marks a ticket as resolved and tracks resolution time."""
    for ticket in tickets_db:
        if ticket["id"] == ticket_id:
            resolved_time = datetime.utcnow()
            ticket["status"] = TicketStatus.RESOLVED
            ticket["resolved_at"] = resolved_time
            duration = (resolved_time - ticket["created_at"]).total_seconds() / 60
            ticket["resolution_time_minutes"] = round(duration, 2)
            return ticket
    raise HTTPException(status_code=404, detail="Ticket not found")
