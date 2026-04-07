"""
Este módulo configura la conexión con la base de datos y define
las herramientas necesarias para que la aplicación pueda interactuar
con ella mediante SQLAlchemy.
"""

# Importa la función para crear el motor de conexión a la base de datos
from sqlalchemy import create_engine

# Importa herramientas del ORM para manejar sesiones y modelos
from sqlalchemy.orm import sessionmaker, declarative_base


# URL de conexión a la base de datos PostgreSQL
DATABASE_URL = "postgresql://monitor:monitor@db:5432/monitor"


# El engine es el componente que mantiene la comunicación con la base de datos
engine = create_engine(DATABASE_URL)


# Crea una fábrica de sesiones de base de datos
# Cada sesión representa una conexión temporal que se usa para realizar
# operaciones como consultas, inserciones o actualizaciones
SessionLocal = sessionmaker(
    autocommit=False,   # evita commits automáticos;
    autoflush=False,    # evita enviar cambios automáticamente
    bind=engine         # conecta las sesiones con el engine creado
)


# Clase base para todos los modelos ORM
# Todas las tablas del proyecto heredarán de esta clase
# SQLAlchemy usa esta base para registrar los modelos y crear las tablas
Base = declarative_base()