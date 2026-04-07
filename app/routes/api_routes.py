"""
Este módulo define un endpoint de la API que permite registrar nuevas APIs
en el sistema de monitoreo.

Usa FastAPI para manejar las peticiones HTTP y SQLAlchemy para interactuar
con la base de datos.
"""

# Importa el router de FastAPI para crear endpoints
from fastapi import APIRouter, Depends

# Session es el objeto que maneja las operaciones con la base de datos
from sqlalchemy.orm import Session

# SessionLocal crea nuevas sesiones de conexión a la base de datos
from app.database import SessionLocal

# Importa el modelo de base de datos que representa la tabla "apis"
from app.models.api_model import API

from app.models.check_model import APIcheck

from app.schemas.api_schema import ApiCreate

# Crea un router donde se registrarán los endpoints de este módulo
router = APIRouter()


def get_db():
    """
    Cada vez que un endpoint necesita acceder a la base de datos,
    FastAPI llamará a esta función.
    """

    # Crea una nueva sesión de base de datos
    db = SessionLocal()

    try:
        # Entrega la sesión al endpoint que la solicitó yield convierte funcione en generador
        yield db

    finally:
        # Cierra la conexión después de usarla
        db.close()

@router.get("/checks")
def get_checks(db: Session = Depends(get_db)):

    checks = db.query(APIcheck).all()


    return checks 
@router.post("/api")
def create_api(name: str, url: str, db: Session = Depends(get_db)):
    """
    Endpoint que permite registrar una nueva API en el sistema.

    Parámetros:
    name : nombre de la API
    url : dirección del endpoint de la API
    db : sesión de base de datos (inyectada automáticamente por FastAPI)
    """

    # Crea una nueva instancia del modelo API con los datos recibidos
    api = API(name=name, url=url)

    # Agrega el nuevo registro a la sesión de base de datos
    db.add(api)

    # Guarda los cambios en la base de datos
    db.commit()

    # Respuesta simple indicando que la API fue registrada
    return {"message": "API registrada"}