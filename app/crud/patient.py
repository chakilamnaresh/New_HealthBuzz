from sqlalchemy.orm import Session
from app.models.patients import Patient

def get_user_by_id(db:Session,user_id:str):
    return db.query(Patient).filter(Patient.user_id == user_id).first()

def create_patient(db:Session,user_id:str,data):
    patient = Patient(user_id=user_id,**data.dict())
    db.add(patient)
    db.commit()
    db.refresh(Patient)
    return patient