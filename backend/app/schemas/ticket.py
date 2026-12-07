from pydantic import BaseModel, Field


class TicketCreate(BaseModel):
    employee_name: str = Field(min_length=2, max_length=50)
    description: str = Field(min_length=10, max_length=500)