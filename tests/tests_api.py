"""
Test básico de la aplicación.

Este test verifica que el endpoint /health
responda correctamente.

Se usa para comprobar que la aplicación
está corriendo sin errores.
"""

# Cliente de pruebas de FastAPI
from fastapi.testclient import TestClient

# Importa la aplicación principal
from app.main import app


# Crea un cliente de pruebas que simula peticiones HTTP
client = TestClient(app)


def test_health():
    """
    Test del endpoint de salud del sistema.

    Verifica que:
    - el endpoint /health responda
    - el código HTTP sea 200 (OK)
    """

    # Realiza una petición GET al endpoint /health
    response = client.get("/health")

    # Verifica que la respuesta sea exitosa
    assert response.status_code == 200