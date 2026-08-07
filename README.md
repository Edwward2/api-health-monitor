# API Health Monitor

Herramienta de monitoreo de disponibilidad de APIs desarrollada con **FastAPI**, **PostgreSQL**, **SQLAlchemy** y **APScheduler**.

El sistema permite registrar servicios externos, ejecutar verificaciones automáticas de disponibilidad, medir tiempos de respuesta y almacenar un historial de monitoreo para análisis posterior.

Proyecto desarrollado como práctica de integración backend, automatización de procesos, persistencia de datos y diseño de APIs REST.

---

# Objetivo del proyecto

Crear una solución capaz de:

* Monitorear la disponibilidad de servicios externos.
* Detectar caídas o degradación de rendimiento.
* Registrar históricos de respuesta.
* Automatizar verificaciones periódicas.
* Exponer información mediante una API REST.

---

# Características principales

* Registro de APIs mediante endpoints REST.
* Monitoreo automático mediante scheduler.
* Validación de códigos HTTP.
* Medición de latencia.
* Registro histórico de chequeos.
* Persistencia en PostgreSQL.
* Documentación automática con Swagger.
* Arquitectura backend modular.
* Ejecución mediante Docker.

---

# Arquitectura

```text id="cxh9pk"
             Usuario
                │
                ▼
          FastAPI REST API
                │
      ┌─────────┴─────────┐
      ▼                   ▼
 PostgreSQL          APScheduler
(Base datos)        (Tareas automáticas)
                          │
                          ▼
                   Health Checks
                          │
                          ▼
                 APIs externas
```

---

# Tecnologías utilizadas

## Backend

* Python
* FastAPI
* SQLAlchemy
* Pydantic

## Base de datos

* PostgreSQL

## Automatización

* APScheduler

## Infraestructura

* Docker
* Docker Compose

## Documentación

* Swagger / OpenAPI

---

# Estructura del proyecto

```text id="6w1n5v"
api-health-monitor/

│
├── app/
│   ├── main.py
│   ├── models.py
│   ├── schemas.py
│   ├── database.py
│   │
│   ├── routers/
│   │   └── api_routes.py
│   │
│   └── services/
│       └── monitor.py
│
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
└── README.md
```

---

# Funcionamiento

1. El usuario registra una API para monitorear.
2. El sistema almacena la configuración en PostgreSQL.
3. APScheduler ejecuta verificaciones periódicas.
4. Se realiza una petición HTTP al servicio externo.
5. Se registra:

* Estado HTTP.
* Tiempo de respuesta.
* Fecha del chequeo.
* Resultado de disponibilidad.

6. Los datos quedan disponibles para consultas posteriores.

---

# Ejemplo de flujo

Registro de API:

```http
POST /apis
```

Ejemplo:

```json
{
  "name": "Servicio Clientes",
  "url": "https://api.example.com"
}
```

Consulta de estado:

```http
GET /health-checks
```

---

# Instalación

## Requisitos

* Python 3.x
* Docker
* PostgreSQL
* Git

## Clonar repositorio

```bash
git clone https://github.com/Edwward2/api-health-monitor.git

cd api-health-monitor
```

## Ejecutar con Docker

```bash
docker compose up --build
```

La API estará disponible en:

```text
http://localhost:8000
```

Documentación Swagger:

```text
http://localhost:8000/docs
```

---

# Próximas mejoras

* Sistema de alertas por correo o mensajería.
* Dashboard de disponibilidad.
* Métricas históricas.
* Integración con servicios cloud.
* Registro avanzado de logs.

---

# Qué demuestra este proyecto

Este proyecto demuestra experiencia práctica en:

* Desarrollo de APIs REST con FastAPI.
* Integración con bases de datos relacionales.
* Automatización de procesos mediante tareas programadas.
* Diseño de servicios backend.
* Dockerización de aplicaciones.
* Monitoreo y observabilidad básica.

---

# Autor

**Eduardo Muñoz Marín**

Ingeniero en Informática | Backend · Datos · Automatización · IA Aplicada
