"""
Este módulo configura un programador de tareas que ejecuta verificaciones automáticas de las APIs registradas en el sistema.

Utiliza APScheduler para ejecutar una función periódicamente en segundo plano.
En este caso, la función check_apis se ejecuta cada minuto para monitorear
el estado de las APIs.
"""

# scheduler que permite ejecutar tareas en segundo plano
from apscheduler.schedulers.background import BackgroundScheduler

# realizará los chequeos de las APIs
from app.services.checker import check_apis


# Este objeto será responsable de programar y ejecutar las tareas automáticas
scheduler = BackgroundScheduler()


def start_scheduler():
    """
    Esta función registra el trabajo que se ejecutará periódicamente
    """

    # Registra un nuevo trabajo en el scheduler
    scheduler.add_job(
        check_apis,      # función que se ejecutará
        "interval",      # tipo de ejecución (intervalo repetido)
        minutes=1        # frecuencia: cada 1 minuto
    )

    # Inicia el scheduler para que empiece a ejecutar las tareas
    scheduler.start()