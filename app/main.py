
from fastapi import FastAPI
from app.routers import auth, pacientes, citas

app = FastAPI(title="BDCONSUL API")

app.include_router(auth.router)
app.include_router(pacientes.router)
app.include_router(citas.router)

@app.get("/")
def root():
    return {"ok": True, "service": "BDCONSUL API"}
