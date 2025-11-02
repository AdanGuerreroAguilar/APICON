from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import and_
from app.core.security import get_db, get_current_user
from app.models.models import Cita, Medico, Paciente
from app.schemas.citas import CitaCreate, CitaOut

router = APIRouter(prefix="/citas", tags=["citas"])

@router.get("/", response_model=list[CitaOut])
def list_citas(db: Session = Depends(get_db), user=Depends(get_current_user)):
    return db.query(Cita).all()

@router.post("/", response_model=CitaOut, status_code=201)
def create_cita(data: CitaCreate, db: Session = Depends(get_db), user=Depends(get_current_user)):
    if not db.get(Paciente, data.paciente_id):
        raise HTTPException(404, "Paciente no existe")
    if not db.get(Medico, data.medico_id):
        raise HTTPException(404, "Médico no existe")
    if data.termina_en <= data.inicia_en:
        raise HTTPException(400, "La hora de término debe ser mayor a inicio")

    overlap = db.query(Cita).filter(
        Cita.medico_id == data.medico_id,
        Cita.estado.in_(["programada","reprogramada","finalizada"]),
        and_(Cita.inicia_en < data.termina_en, Cita.termina_en > data.inicia_en)
    ).first()
    if overlap:
        raise HTTPException(409, "Conflicto de agenda del médico")

    c = Cita(
        paciente_id=data.paciente_id,
        medico_id=data.medico_id,
        inicia_en=data.inicia_en,
        termina_en=data.termina_en,
        motivo=data.motivo,
        estado="programada",
        creado_por=user.id
    )
    db.add(c); db.commit(); db.refresh(c)
    return c
