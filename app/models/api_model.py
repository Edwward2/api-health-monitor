"""
Modelo de datos para las APIs registradas en el sistema
de monitoreo.
"""

from sqlalchemy import Column, Integer, String

from app.database import Base


class API(Base):
    """
    Representa una API que será monitoreada.
    """

    __tablename__ = "apis"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    name = Column(
        String,
        nullable=False
    )

    url = Column(
        String,
        nullable=False
    )