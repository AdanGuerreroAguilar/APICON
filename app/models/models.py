
from sqlalchemy import Column, Integer, String, Date, DateTime, Text, Boolean, ForeignKey, Enum, DECIMAL
from sqlalchemy.orm import relationship, Mapped, mapped_column
from datetime import datetime
from app.db.base import Base

class Rol(Base):
    __tablename__ = "roles"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    nombre: Mapped[str] = mapped_column(String(50), nullable=False)

class Usuario(Base):
    __tablename__ = "usuarios"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    nombre: Mapped[str] = mapped_column(String(100), nullable=False)
    email: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    contrasena: Mapped[str] = mapped_column("contraseña", String(255), nullable=False)  # mapeo a columna con acento
    rol_id: Mapped[int] = mapped_column(Integer, ForeignKey("roles.id"), nullable=False)
    modo_oscuro: Mapped[bool] = mapped_column(Boolean, default=False)
    creado_en: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    rol = relationship("Rol")

class Paciente(Base):
    __tablename__ = "pacientes"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    usuario_id: Mapped[int] = mapped_column(Integer, ForeignKey("usuarios.id"), nullable=False)
    fecha_nacimiento: Mapped[Date | None] = mapped_column(Date, nullable=True)
    telefono: Mapped[str | None] = mapped_column(String(15))
    direccion: Mapped[str | None] = mapped_column(String(255))

    usuario = relationship("Usuario")

class Medico(Base):
    __tablename__ = "medicos"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    usuario_id: Mapped[int] = mapped_column(Integer, ForeignKey("usuarios.id"), nullable=False)
    especialidad: Mapped[str | None] = mapped_column(String(100))

    usuario = relationship("Usuario")

class Cita(Base):
    __tablename__ = "citas"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    paciente_id: Mapped[int] = mapped_column(Integer, ForeignKey("pacientes.id"), nullable=False)
    medico_id: Mapped[int] = mapped_column(Integer, ForeignKey("medicos.id"), nullable=False)
    inicia_en: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    termina_en: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    motivo: Mapped[str | None] = mapped_column(String(255))
    estado: Mapped[str] = mapped_column(Enum("programada","reprogramada","cancelada","finalizada", name="estado_cita"), default="programada")
    creado_por: Mapped[int] = mapped_column(Integer, ForeignKey("usuarios.id"), nullable=False)

    paciente = relationship("Paciente")
    medico = relationship("Medico")
    creador = relationship("Usuario")

class NotaMedica(Base):
    __tablename__ = "notas_medicas"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    cita_id: Mapped[int] = mapped_column(Integer, ForeignKey("citas.id"), nullable=False)
    medico_id: Mapped[int] = mapped_column(Integer, ForeignKey("medicos.id"), nullable=False)
    descripcion: Mapped[str] = mapped_column(Text, nullable=False)
    creada_en: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

class SignoVital(Base):
    __tablename__ = "signos_vitales"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    paciente_id: Mapped[int] = mapped_column(Integer, ForeignKey("pacientes.id"), nullable=False)
    peso: Mapped[DECIMAL | None] = mapped_column(DECIMAL(5,2))
    presion_sistolica: Mapped[int | None] = mapped_column(Integer)
    presion_diastolica: Mapped[int | None] = mapped_column(Integer)
    frecuencia_cardiaca: Mapped[int | None] = mapped_column(Integer)
    temperatura: Mapped[DECIMAL | None] = mapped_column(DECIMAL(4,1))
    fecha_registro: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

class ArchivoMedico(Base):
    __tablename__ = "archivos_medicos"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    paciente_id: Mapped[int] = mapped_column(Integer, ForeignKey("pacientes.id"), nullable=False)
    ruta_archivo: Mapped[str] = mapped_column(String(255), nullable=False)
    descripcion: Mapped[str | None] = mapped_column(Text)
    fecha_subida: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
