"""
Pruebas básicas de los endpoints principales
de la aplicación.
"""

from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_health():
    """
    Verifica que el servicio esté disponible.
    """

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}