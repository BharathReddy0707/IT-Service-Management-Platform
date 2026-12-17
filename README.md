# IT Incident & Service Management Platform

A Python-based REST API for managing company IT support tickets, engineer assignments, status tracking, and incident resolution times.

## Key Features
1. **Create Ticket** – Employees can raise IT support tickets with category and priority.
2. **Assign Ticket** – Admins can assign open tickets to IT support engineers.
3. **Resolve Ticket** – Engineers can mark tickets as resolved.
4. **Track Resolution Time** – Automatically calculates ticket resolution duration in minutes.

## Tech Stack
- **Python 3**
- **FastAPI**
- **Pydantic**
- **Uvicorn**

## API Endpoints
| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/` | Health check / welcome message |
| `POST` | `/api/tickets` | Create a new support ticket |
| `GET` | `/api/tickets` | List all tickets |
| `GET` | `/api/tickets/{id}` | Get details of a specific ticket |
| `PATCH` | `/api/tickets/{id}/assign` | Assign a ticket to an engineer |
| `PATCH` | `/api/tickets/{id}/resolve` | Resolve a ticket and calculate resolution time |

## How to Run Locally
```bash
# 1. Create and activate virtual environment
python -m venv venv
venv\Scripts\activate  # On Windows

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the server
uvicorn main:app --reload
