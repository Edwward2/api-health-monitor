"""
Servicio encargado de verificar el estado de las APIs registradas.

Realiza:
- Petición HTTP al endpoint configurado.
- Medición de latencia.
- Captura del código HTTP.
- Registro del resultado en la base de datos.
"""

import time
import requests

from app.database import SessionLocal
from app.models.api_model import API
from app.models.check_model import APIcheck


def check_apis():
    """
    Ejecuta el monitoreo de todas las APIs registradas.
    """

    db = SessionLocal()

    try:
        apis = db.query(API).all()

        for api in apis:

            start_time = time.time()

            try:
                response = requests.get(
                    api.url,
                    timeout=5
                )

                status = response.status_code
                latency = time.time() - start_time

            except requests.RequestException:

                status = 500
                latency = None

            check = APIcheck(
                api_id=api.id,
                status=status,
                latency=latency
            )

            db.add(check)

        db.commit()

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()