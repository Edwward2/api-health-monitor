"""
Modelo de datos para almacenar los resultados
de los chequeos realizados a las APIs.
"""

from datetime import datetime

from sqlalchemy import Column, DateTime, Float, ForeignKey, Integer

from app.database import Base


class APIcheck(Base):
    """
    Representa un registro de monitoreo de una API.
    """

    __tablename__ = "api_checks"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    api_id = Column(
        Integer,
        ForeignKey("apis.id"),
        nullable=False
    )

    status = Column(
        Integer,
        nullable=False
    )

    latency = Column(
        Float,
        nullable=False
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )