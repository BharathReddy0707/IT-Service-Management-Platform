from datetime import datetime
from enum import Enum
from typing import Optional
from pydantic import BaseModel, Field


class TicketStatus(str, Enum):
    OPEN = "Open"
    ASSIGNED = "Assigned"
    IN_PROGRESS = "In Progress"
    RESOLVED = "Resolved"
    CLOSED = "Closed"


class TicketPriority(str, Enum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"
    CRITICAL = "Critical"


class TicketCreate(BaseModel):
    title: str = Field(..., min_length=3, max_length=120, example="Laptop not connecting to Wi-Fi")
    description: str = Field(..., min_length=5, example="Unable to connect to office Wi-Fi after update.")
    category: str = Field(..., example="Network")
    priority: TicketPriority = TicketPriority.MEDIUM
    created_by: str = Field(..., example="employee@company.com")


class TicketAssign(BaseModel):
    assigned_to: str = Field(..., example="engineer@company.com")


class TicketResponse(BaseModel):
    id: int
    title: str
    description: str
    category: str
    priority: TicketPriority
    status: TicketStatus
    created_by: str
    assigned_to: Optional[str] = None
    created_at: datetime
    resolved_at: Optional[datetime] = None
    resolution_time_minutes: Optional[float] = None
