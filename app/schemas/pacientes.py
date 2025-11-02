from pydantic import BaseModel, EmailStr
from datetime import date

class PacienteCreate(BaseModel):
    nombre: str
    email: EmailStr
    password: str
    fecha_nacimiento: date | None = None
    telefono: str | None = None
    direccion: str | None = None

class PacienteOut(BaseModel):
    id: int
    nombre: str
    email: EmailStr
    fecha_nacimiento: date | None = None
    telefono: str | None = None
    direccion: str | None = None
    class Config:
        from_attributes = True
