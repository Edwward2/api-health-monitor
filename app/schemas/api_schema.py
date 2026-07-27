"""
Esquemas Pydantic utilizados para validar
las entradas y respuestas de la API.
"""

from pydantic import BaseModel, HttpUrl


class ApiCreate(BaseModel):
    """
    Datos necesarios para registrar una nueva API.
    """

    name: str
    url: HttpUrl


class ApiResponse(BaseModel):
    """
    Representa una API registrada en el sistema.
    """

    id: int
    name: str
    url: HttpUrl

    model_config = {
        "from_attributes": True
    }