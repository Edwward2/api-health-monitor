"""
Este módulo define el modelo de base de datos que guarda los resultados
de los chequeos realizados a las APIs registradas.
"""

# Tipos de columnas de SQLAlchemy para definir la estructura de la tabla
from sqlalchemy import Column, Integer, Float, DateTime, ForeignKey

# Librería estándar para manejar fechas y horas
from datetime import datetime

# Clase base donde SQLAlchemy registra todos los modelos
from app.database import Base


class APIcheck(Base):
    """
    Modelo que representa la tabla 'api_checks'.

    Cada fila de esta tabla guarda el resultado de una verificación
    realizada a una API registrada en el sistema.
    """

    # Nombre de la tabla en la base de datos
    __tablename__ = "api_checks"

    # Identificador único del registro
    id = Column(Integer, primary_key=True)

    # ID de la API que fue chequeada
    # ForeignKey conecta esta tabla con la tabla "apis"
    api_id = Column(Integer, ForeignKey("apis.id"))

    # Código de estado HTTP devuelto por la API
    status = Column(Integer)

    # Tiempo de respuesta de la API (latencia) en segundos
    latency = Column(Float)

    # Fecha y hora en que se realizó el chequeo
    # default=datetime.utcnow guarda automáticamente la hora actual
    created_at = Column(DateTime, default=datetime.utcnow)