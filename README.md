
# Stock de Farmacia — Grupo 09

Proyecto integrador de Programación 2.
Tecnicatura Universitaria en Programación — UTN FRLP.

## Objetivo

Desarrollar una aplicación web para gestionar medicamentos, proveedores y movimientos de stock de una farmacia.

El sistema permitirá registrar entradas y salidas, controlar existencias y detectar medicamentos por debajo del stock mínimo.

## Tecnologías

- Python 3.12 o superior
- Django 6.1.3
- SQLite (base de datos local)
- HTML y Bootstrap (interfaz a desarrollar)
- Git y GitHub

## Instalación en Windows

Clonar el repositorio:

```bash
git clone https://github.com/MiliBrime/stock-farmacia-tup13-g09.git
cd stock-farmacia-tup13-g09
```

Crear el entorno virtual:

```powershell
py -m venv .venv
```

Instalar las dependencias:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Preparar la base de datos:

```powershell
.\.venv\Scripts\python.exe manage.py migrate
```

Iniciar el servidor:

```powershell
.\.venv\Scripts\python.exe manage.py runserver
```

Abrir http://127.0.0.1:8000/

## Aplicaciones previstas

- **Proveedores:** gestión de proveedores.
- **Medicamentos:** catálogo, CRUD y alertas de stock.
- **Movimientos:** entradas, salidas y control de existencias.

## Organización del equipo

Cada integrante trabaja en una rama propia y presenta sus cambios mediante Pull Requests.

## Pruebas

Cuando estén implementados los tests:

```powershell
.\.venv\Scripts\python.exe manage.py test
```

