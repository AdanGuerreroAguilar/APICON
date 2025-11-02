from pydantic import BaseModel
from datetime import datetime

class CitaCreate(BaseModel):
    paciente_id: int
    medico_id: int
    inicia_en: datetime
    termina_en: datetime
    motivo: str | None = None

class CitaOut(BaseModel):
    id: int
    paciente_id: int
    medico_id: int
    inicia_en: datetime
    termina_en: datetime
    motivo: str | None = None
    estado: str
    class Config:
        from_attributes = True
