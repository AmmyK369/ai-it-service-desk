from pydantic import BaseModel, Field, ConfigDict


class TicketCreate(BaseModel):
    employee_name: str = Field(min_length=2, max_length=50)
    description: str = Field(min_length=10, max_length=500)
    
class TicketResponse(BaseModel):
    id:int
    employee_name:str
    description:str
    status:str
    
    model_config=ConfigDict(from_attributes=True)
    


class TicketStatusUpdate(BaseModel):
    status: str
    