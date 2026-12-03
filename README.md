# Tarea 4 — Pruebas Automatizadas con Selenium

Proyecto individual: aplicación web **"Gestión de Tareas"** (login + CRUD) con
pruebas automatizadas en **Python + Selenium WebDriver + pytest**.

## Requisitos

- Python 3.10+
- Google Chrome instalado
- Conexión a internet (Selenium Manager descarga el driver automáticamente)

## Instalación

```powershell
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Ejecutar la aplicación base

```powershell
.\run_app.ps1
# o: .\venv\Scripts\python.exe app\app.py
```

Abrir <http://127.0.0.1:5055> — Credenciales: `admin` / `admin123`

## Ejecutar las pruebas automatizadas

```powershell
.\run_tests.ps1
```

Esto:

1. Arranca la aplicación automáticamente en segundo plano.
2. Ejecuta los **15 casos de prueba** (5 historias × 3 tipos: camino feliz,
   prueba negativa y prueba de límites) con Chrome en modo headless.
3. Genera una **captura de pantalla automática de cada escenario** en
   `reports/screenshots/`.
4. Genera el **reporte HTML** con las capturas embebidas en
   `reports/reporte.html`.

## Estructura del proyecto

```
tarea4-selenium/
├── app/                      # Aplicación base (Flask) con login + CRUD
│   ├── app.py
│   ├── templates/
│   └── static/
├── tests/                    # Pruebas automatizadas con Selenium
│   ├── conftest.py           # Servidor, navegador, capturas automáticas
│   ├── test_hu01_login.py    # HU-01 · Login
│   ├── test_hu02_crear.py    # HU-02 · Create
│   ├── test_hu03_leer.py     # HU-03 · Read
│   ├── test_hu04_actualizar.py # HU-04 · Update
│   └── test_hu05_eliminar.py # HU-05 · Delete
├── docs/
│   └── historias_usuario.md  # Historias con criterios de aceptación/rechazo
├── reports/                  # Reporte HTML + capturas (generados)
├── requirements.txt
├── run_app.ps1
└── run_tests.ps1
```

## Historias de usuario y cobertura

Las 5 historias de usuario con **criterios de aceptación y rechazo** están
documentadas en [`docs/historias_usuario.md`](docs/historias_usuario.md)
(cada historia incluye sus casos de prueba: camino feliz, negativo y límites).

| Historia | Flujo | Casos de prueba |
|----------|-------|-----------------|
| HU-01 | Inicio de sesión | Feliz + Negativo + Límites |
| HU-02 | Crear tarea (Create) | Feliz + Negativo + Límites |
| HU-03 | Consultar tarea (Read) | Feliz + Negativo + Límites |
| HU-04 | Actualizar tarea (Update) | Feliz + Negativo + Límites |
| HU-05 | Eliminar tarea (Delete) | Feliz + Negativo + Límites |

Detalle de criterios de aceptación y rechazo en
[`docs/historias_usuario.md`](docs/historias_usuario.md).

## Entregables

- **Repositorio de código:** <https://github.com/lorf543/tarea4-selenium>
- **Historias de usuario:** [`docs/historias_usuario.md`](docs/historias_usuario.md)
- **Video demostrativo (YouTube):** [pendiente de publicación]
