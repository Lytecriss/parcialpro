# 🌍 Country Explorer

Aplicación de consola en Python que consume la API de [RestCountries](https://restcountries.com/v3.1) para obtener información de países, compararlos y ordenarlos por población, área y densidad poblacional.

Desarrollado aplicando **Programación Orientada a Objetos (POO)** y **concurrencia** con `ThreadPoolExecutor`.

---

## 📁 Estructura del proyecto

```
country-explorer/
├── main.py          # Punto de entrada principal
├── country.py       # Clase Country (modelo de datos)
├── country_api.py   # Clase CountryAPI (cliente de la API)
├── requirements.txt # Dependencias del proyecto
├── README.md        # Este archivo
└── .gitignore       # Archivos ignorados por Git
```

---

## ⚙️ Configuración del entorno

### 1. Crear el entorno virtual

```bash
python -m venv venv
```

### 2. Activar el entorno virtual

**Windows (PowerShell):**
```powershell
venv\Scripts\Activate.ps1
```

**Windows (CMD):**
```cmd
venv\Scripts\activate
```

**macOS / Linux:**
```bash
source venv/bin/activate
```

> Sabrás que está activo porque el prompt mostrará `(venv)` al inicio.

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

---

## ▶️ Ejecutar el programa

```bash
python main.py
```

---

## 🔍 ¿Qué hace el programa?

### Sección 1 — Países de CRISTHIAN + ESMEYDA
Por cada letra única de los nombres **CRISTHIAN** y **ESMEYDA**, se asigna un país distinto:

| Letra | País      |
|-------|-----------|
| C     | Canada    |
| R     | Russia    |
| I     | India     |
| S     | Spain     |
| T     | Thailand  |
| H     | Hungary   |
| A     | Argentina |
| N     | Norway    |
| E     | Egypt     |
| M     | Mexico    |
| Y     | Yemen     |
| D     | Denmark   |

Todos los países se consultan **concurrentemente** y luego se ordenan por:
- 📊 Población (mayor → menor)
- 📊 Área (mayor → menor)
- 📊 Densidad (mayor → menor)

### Sección 2 — Comparación específica
Se comparan **Spain**, **Denmark** y **Uzbekistan** en una tabla y se determina cuál tiene mayor población, área y densidad.

---

## 🛠️ Tecnologías

- **Python 3.10+**
- **requests** — cliente HTTP para consumir la API
- **concurrent.futures.ThreadPoolExecutor** — concurrencia para consultas paralelas
- **RestCountries API** — `https://restcountries.com/v3.1`

---