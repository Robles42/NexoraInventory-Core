# Nexora Inventory-Core API

Backend centralizado para la gestión de inventarios de las marcas **Nexora** e **IconicHats**. Desarrollado con **FastAPI** y **SQLAlchemy**, este sistema permite una administración eficiente de productos mediante una arquitectura RESTful.

## Stack Tecnológico
* **Framework:** FastAPI (Python 3.14+)
* **Base de Datos:** SQLite con SQLAlchemy ORM.
* **Validación de Datos:** Pydantic Models.
* **Documentación:** Swagger UI (OpenAPI).

## Endpoints Principales
* `GET /products/`: Lista todo el inventario disponible.
* `POST /products/`: Registra nuevos productos (Gorras, Perfumes, etc.).
* `PUT /products/{id}/reduce-stock`: Gestiona las ventas actualizando el stock en tiempo real.
* `DELETE /products/{id}`: Eliminación lógica de ítems del catálogo.

## Instalación en Fedora
1. Clonar el repositorio y activar entorno virtual:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
