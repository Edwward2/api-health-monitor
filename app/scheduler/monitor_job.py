"""
Configura el scheduler encargado del monitoreo automático de APIs.
"""

from apscheduler.schedulers.background import BackgroundScheduler

from app.services.checker import check_apis


scheduler = BackgroundScheduler()


def start_scheduler():
    """
    Inicia el monitoreo periódico de APIs.
    Ejecuta check_apis cada minuto.
    """

    if not scheduler.running:
        scheduler.add_job(
            check_apis,
            "interval",
            minutes=1,
            id="api_monitor_job",
            replace_existing=True
        )

        scheduler.start()