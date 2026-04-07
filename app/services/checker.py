"""
Este módulo realiza el chequeo automático de las APIs registradas
en el sistema.

Para cada API:
1. envía una petición HTTP
2. mide el tiempo de respuesta
3. obtiene el código de estado HTTP
4. guarda el resultado en la base de datos

Este módulo normalmente es ejecutado por el scheduler del sistema.
"""

# Librería para hacer peticiones HTTP a las APIs
import requests

# Librería para medir el tiempo de respuesta
import time

# Crea sesiones de conexión con la base de datos
from app.database import SessionLocal

# Modelo que representa las APIs registradas
from app.models.api_model import API

# Modelo que guarda los resultados de los chequeos
from app.models.check_model import APIcheck


def check_apis():
    """
    Función que verifica todas las APIs registradas.
    """

    # Crea una nueva sesión de base de datos
    db = SessionLocal()

    # Obtiene todas las APIs registradas en la tabla "apis"
    apis = db.query(API).all()

    # Recorre cada API registrada
    for api in apis:

        # Guarda el tiempo inicial antes de hacer la petición
        start = time.time()

        try:
            # Envía una petición HTTP GET a la URL de la API
            # timeout=5 evita que la petición se quede esperando demasiado
            r = requests.get(api.url, timeout=5)

            # Calcula el tiempo de respuesta de la API
            latency = time.time() - start

            # Obtiene el código de estado HTTP de la respuesta
            status = r.status_code

        except Exception:
            # Si ocurre un error (timeout, conexión, etc.) se registra un estado de error

            latency = None
            status = 500

        # Crea un nuevo registro de chequeo en la base de datos
        check = APIcheck(
            api_id=api.id,   # ID de la API chequeada
            status=status,   # código de estado HTTP
            latency=latency  # tiempo de respuesta
        )

        # Agrega el registro a la sesión de base de datos
        db.add(check)

    # Guarda todos los registros en la base de datos
    db.commit()

    # Cierra la conexión con la base de datos
    db.close()