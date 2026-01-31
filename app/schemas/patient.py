from pydantic import BaseModel
from datetime import date

class PatientCreate(BaseModel):
    user_id:str
    dob:date
    gender:str
    address:str

class PatientResponse(BaseModel):
    id:str
    user_id:str
    dob:date
    gender:str
    address:str

    class Config:
        orm_mode = True