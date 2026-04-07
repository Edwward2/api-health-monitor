"""
Módulo de programación de tareas del sistema de monitoreo.

Este archivo configura un programador de tareas que ejecuta verificaciones
automáticas de las APIs registradas en el sistema.

Se utiliza APScheduler para ejecutar funciones periódicamente en segundo plano.

En este caso, la función `check_apis` se ejecuta cada minuto para verificar:
- estado HTTP de las APIs
- tiempo de respuesta (latencia)

Los resultados del monitoreo se almacenan posteriormente en la base de datos.
"""

# Importa el scheduler que permite ejecutar tareas en segundo plano
from apscheduler.schedulers.background import BackgroundScheduler

# Importa la función que realizará los chequeos de las APIs
from app.services.checker import check_apis


# Objeto scheduler responsable de registrar y ejecutar tareas programadas
scheduler = BackgroundScheduler()


def start_scheduler():
    """
    Registra y ejecuta la tarea periódica de monitoreo.

    Esta función:
    1. Agrega un trabajo al scheduler
    2. Define que se ejecute cada cierto intervalo
    3. Inicia el scheduler
    """

    # Registra un nuevo trabajo en el scheduler
    scheduler.add_job(
        check_apis,      # función que se ejecutará
        "interval",      # tipo de ejecución: intervalo repetido
        minutes=1        # frecuencia: ejecutar cada 1 minuto
    )

    # Inicia el scheduler para que empiece a ejecutar las tareas
    scheduler.start()