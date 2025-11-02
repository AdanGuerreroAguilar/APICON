from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.security import get_db, get_current_user, hash_password
from app.models.models import Usuario, Paciente, Rol
from app.schemas.pacientes import PacienteCreate, PacienteOut

router = APIRouter(prefix="/pacientes", tags=["pacientes"])

@router.get("/", response_model=list[PacienteOut])
def list_pacientes(db: Session = Depends(get_db), user=Depends(get_current_user)):
    q = db.query(Paciente, Usuario).join(Usuario, Paciente.usuario_id == Usuario.id)
    res = []
    for p,u in q.all():
        res.append(PacienteOut(
            id=p.id, nombre=u.nombre, email=u.email,
            fecha_nacimiento=p.fecha_nacimiento, telefono=p.telefono, direccion=p.direccion
        ))
    return res

@router.post("/", response_model=PacienteOut, status_code=201)
def create_paciente(data: PacienteCreate, db: Session = Depends(get_db), user=Depends(get_current_user)):
    rol_paciente = db.query(Rol).filter(Rol.nombre == "Paciente").first()
    if not rol_paciente:
        raise HTTPException(400, "Rol 'Paciente' no existe")

    if db.query(Usuario).filter(Usuario.email == data.email).first():
        raise HTTPException(409, "Email ya registrado")

    u = Usuario(
        nombre=data.nombre,
        email=data.email,
        contrasena=hash_password(data.password),
        rol_id=rol_paciente.id,
        modo_oscuro=False
    )
    db.add(u)
    db.flush()

    p = Paciente(
        usuario_id=u.id,
        fecha_nacimiento=data.fecha_nacimiento,
        telefono=data.telefono,
        direccion=data.direccion
    )
    db.add(p)
    db.commit()
    db.refresh(p); db.refresh(u)

    return PacienteOut(
        id=p.id, nombre=u.nombre, email=u.email,
        fecha_nacimiento=p.fecha_nacimiento, telefono=p.telefono, direccion=p.direccion
    )
