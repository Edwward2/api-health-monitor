"""
Define los endpoints relacionados con el registro y consulta
de APIs monitoreadas.

Gestiona las operaciones mediante FastAPI y SQLAlchemy.
"""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models.api_model import API
from app.models.check_model import APIcheck
from app.schemas.api_schema import ApiCreate


router = APIRouter()


def get_db():
    """
    Crea una sesión de base de datos para cada petición
    y la cierra al finalizar.
    """

    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


@router.get("/checks")
def get_checks(db: Session = Depends(get_db)):
    """
    Obtiene todos los registros de chequeos realizados.
    """

    results = (
        db.query(APIcheck, API)
        .join(API, APIcheck.api_id == API.id)
        .all()
    )

    return [
        {
            "id": check.id,
            "api_id": check.api_id,
            "api_name": api.name,
            "api_url": api.url,
            "status": check.status,
            "latency": check.latency,
            "created_at": check.created_at
        }
        for check, api in results
    ]


@router.post("/api")
def create_api(
    api_data: ApiCreate,
    db: Session = Depends(get_db)
):
    """
    Registra una nueva API en el sistema de monitoreo.

    Recibe:
    - name: nombre de la API.
    - url: dirección del endpoint a monitorear.
    """

    new_api = API(
        name=api_data.name,
        url=str(api_data.url)
    )

    db.add(new_api)
    db.commit()
    db.refresh(new_api)

    return {
        "message": "API registrada",
        "id": new_api.id
    }