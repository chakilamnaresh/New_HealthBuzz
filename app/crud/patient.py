from sqlalchemy.orm import Session
from app.models.patients import Patient

def get_user_by_id(db:Session,user_id:str):
    return db.query(Patient).filter(Patient.user_id == user_id).first()

def create_patient(db:Session,user_id:str,data):
    patient_data = data.dict()
    patient_data.pop('user_id', None)
    patient = Patient(user_id=user_id, **patient_data)
    db.add(patient)
    db.commit()
    db.refresh(patient)
    return patient