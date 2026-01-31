from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.patient import PatientCreate,PatientResponse
from app.models.patients import Patient


router = APIRouter(prefix="/patients",tags=["patients"])


@router.post("/create",response_model=PatientResponse)
def create_patient(payload:PatientCreate, db:Session=Depends(get_db)):
    check_existing = db.query(Patient).filter(Patient.user_id == payload.user.id).first()
    if check_existing:
        raise HTTPException(status_code=400,detail="Patient already exits")
    
    patient = Patient(**payload.model_dump())
    db.add(patient)
    db.commit()
    db.refresh(patient)
    return patient