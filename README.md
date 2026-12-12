# 💊 FarmaGest

### Sistema de gestión de stock para farmacias

FarmaGest es una aplicación web desarrollada por **Quad Core** 
que busca facilitar la administración del inventario de una farmacia, 
centralizando la información de medicamentos, proveedores y movimientos de stock.

El proyecto se desarrolla en el marco del trabajo integrador de
Programación II de la Tecnicatura Universitaria en Programación
de la Universidad Tecnológica Nacional – Facultad Regional La Plata.

## 👥 Equipo de desarrollo — Quad Core

| Integrantes |
|------------|
| Milagros Brime |
| Mailen Carrizo |
| Jenaro Ceccacci |
| Braian Veloso |

**Comisión:** TUP13  
**Grupo:** 09  
**Año:** 2026

## 🎯 Objetivo

Desarrollar una herramienta que permita llevar un control preciso
de las existencias de medicamentos, reducir errores en la gestión
del inventario y facilitar la toma de decisiones de reposición.

## 📋 Funcionalidades previstas

- Registro, consulta, modificación y eliminación de medicamentos.
- Administración de proveedores.
- Registro de entradas y salidas de stock.
- Control de existencias disponibles.
- Alertas de medicamentos por debajo del stock mínimo.
- Validación de movimientos para evitar stock negativo.
- Consulta del historial de movimientos.

## 🛠️ Tecnologías

| Tecnología | Uso |
|------------|-----|
| Python 3.12 o superior | Lenguaje de programación |
| Django 6.1.3 | Framework de desarrollo web |
| SQLite | Base de datos |
| HTML | Estructura de la interfaz |
| Bootstrap | Diseño y estilos |
| Git y GitHub | Control de versiones y trabajo colaborativo |

## 📂 Estructura del proyecto

El sistema se organiza en tres aplicaciones de Django:

- **medicamentos:** gestión del catálogo de medicamentos,
  existencias y alertas de stock mínimo.
- **proveedores:** administración de la información de proveedores.
- **movimientos:** registro de entradas y salidas, actualización
  de existencias y validación de movimientos.

## ⚙️ Instalación y ejecución en Windows

### 1. Clonar el repositorio

```bash
git clone https://github.com/MiliBrime/stock-farmacia-tup13-g09.git
cd stock-farmacia-tup13-g09
```

### 2. Crear el entorno virtual

```powershell
py -m venv .venv
```

### 3. Instalar las dependencias

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 4. Preparar la base de datos

```powershell
.\.venv\Scripts\python.exe manage.py migrate
```

### 5. Iniciar el servidor

```powershell
.\.venv\Scripts\python.exe manage.py runserver
```

### 6. Acceder al sistema

Abrir en el navegador:

http://127.0.0.1:8000/

## 🧪 Pruebas

Para ejecutar las pruebas automatizadas del proyecto:

```powershell
.\.venv\Scripts\python.exe manage.py test
```

## 🤝 Metodología de trabajo

El desarrollo se realiza de manera colaborativa mediante Git y GitHub.

Cada integrante trabaja en ramas independientes según las
funcionalidades asignadas. Los cambios se integran a la rama
principal mediante Pull Requests, permitiendo la revisión del código
y el seguimiento de las modificaciones realizadas.

---

**FarmaGest | Desarrollado por Quad Core © 2026**  
UTN – Facultad Regional La Plata