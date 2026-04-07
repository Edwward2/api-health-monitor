"""
api_model.py
Este módulo define el modelo de datos para las APIs que serán monitoreadas
por el sistema.

"""

# Importación de tipos de columnas de SQLAlchemy
from sqlalchemy import Column, Integer, String

# Importación de Base que registra modelos en SQLAlchemy
from app.database import Base


class API(Base):
    """
    Modelo de base de datos que representa una API registrada
    en el sistema de monitoreo.
    """

    # Nombre de la tabla en la base de datos
    __tablename__ = "apis"

    # Identificador, define la clave primaria
    # index mejora la velocidad de búsqueda
    id = Column(Integer, primary_key=True, index=True)

    # Nombre de la API o servicio
    name = Column(String)

    # URL del endpoint que será monitoreado
    url = Column(String)