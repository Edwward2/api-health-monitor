"""
Punto de entrada de la aplicación.

Inicializa FastAPI, crea las tablas, registra las rutas
e inicia el monitor automático.
"""

from fastapi import FastAPI

from app.database import engine
from app.models import api_model, check_model
from app.routes.api_routes import router
from app.scheduler.monitor_job import start_scheduler
from datetime import datetime
from sqlalchemy import text

app = FastAPI()


@app.on_event("startup")
def startup_event():
    """Inicializa la aplicación."""

    api_model.Base.metadata.create_all(bind=engine)
    check_model.Base.metadata.create_all(bind=engine)

    start_scheduler()


app.include_router(router)


@app.get("/health")
def health():
    """
    Verifica el estado del servicio y la conexión con la base de datos.
    """

    database_status = "disconnected"

    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
            database_status = "connected"

    except Exception:
        database_status = "error"

    return {
        "service": "api-health-monitor",
        "status": "healthy",
        "database": database_status,
        "timestamp": datetime.utcnow()
    }