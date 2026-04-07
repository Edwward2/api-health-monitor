"""
Este módulo es el punto de inicio de la aplicación.

Aquí se inicializa FastAPI, se conectan los routers, se crean
las tablas de la base de datos y se inicia el sistema de monitoreo
automático de APIs.
"""

# Importa la clase principal de FastAPI para crear la aplicación web
from fastapi import FastAPI

# Importa el motor de conexión a la base de datos
from app.database import engine

# Importa los modelos ORM que representan las tablas de la base de datos
from app.models import api_model, check_model

# Importa el router que contiene los endpoints de la API
from app.routes.api_routes import router

# Importa la función que inicia el scheduler de monitoreo
from app.scheduler.monitor_job import start_scheduler


# Crea la instancia principal de la aplicación FastAPI
app = FastAPI()


# Evento que se ejecuta cuando la aplicación inicia
@app.on_event("startup")
def startup_event():
    # Inicia el scheduler que ejecuta chequeos automáticos de APIs
    start_scheduler()


# Endpoint de salud del sistema
# Permite verificar rápidamente si la aplicación está funcionando
@app.get("/health")
def health():
    return {"status": "ok"}


# Crea las tablas de la base de datos si no existen
# Usa los modelos definidos en api_model
api_model.Base.metadata.create_all(bind=engine)

# Crea las tablas definidas en check_model
check_model.Base.metadata.create_all(bind=engine)


# Registra los endpoints definidos en el router
# Esto conecta las rutas de la API con la aplicación principal
app.include_router(router)