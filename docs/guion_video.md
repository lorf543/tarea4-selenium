# Guion para el video demostrativo — Tarea 4 (Selenium)

> **Duración estimada:** 5–8 minutos.
> **Grabación sugerida:** pantalla completa, resolución 1080p. Puede usarse
> OBS Studio (gratuito) o la grabación de pantalla de Windows (Win + G).
> **Antes de grabar:** cerrar notificaciones (Modo enfoque) y tener el
> terminal en tamaño de letra legible.

---

## Escena 1 — Introducción (30–45 seg)

**En pantalla:** portada o el repositorio en GitHub.

> "Hola, soy [tu nombre], matrícula [número]. Esta es la Tarea 4 de
> automatización con Selenium. El proyecto base es una aplicación web propia
> llamada **Gestión de Tareas**, con inicio de sesión y operaciones CRUD
> completas: crear, leer, actualizar y eliminar. Está desarrollada en Python
> con Flask, y las pruebas automatizadas usan **Selenium WebDriver** con
> pytest. Aquí pueden ver el repositorio público en GitHub: [enlace] y el
> tablero con las 5 historias de usuario y sus criterios de aceptación y
> rechazo: [enlace Jira/Azure]."

**Mostrar:** pestañas del navegador → repo de GitHub y tablero de
historias (recorrer 1 historia completa con sus criterios).

---

## Escena 2 — La aplicación base (1 min)

**En pantalla:** terminal + navegador.

1. En la terminal: `.\run_app.ps1` (o `python app/app.py`) y mostrar el
   mensaje de servidor arrancando.
2. Abrir `http://127.0.0.1:5055`.
3. Mostrar **rápidamente** el flujo manual:
   - Login con `admin` / `admin123` → "Estas son las credenciales de prueba".
   - Crear una tarea (llenar el formulario → Crear → aparece en la tabla).
   - Editar la tarea (botón Editar → cambiar título → Guardar).
   - Eliminarla (botón Eliminar → confirmar → mensaje de éxito).

> "Esta es la vista con formulario CRUD que el automatiza: inicio de sesión,
> crear, consultar, actualizar y eliminar tareas."

---

## Escena 3 — Explicación breve de las pruebas (1 min)

**En pantalla:** editor de código (VS Code) con la carpeta `tests/`.

> "Tenemos 15 casos de prueba: 5 historias de usuario — login, crear,
> consultar, actualizar y eliminar — y de cada una un camino feliz, una
> prueba negativa y una prueba de límites. Por ejemplo, en la historia de
> crear tarea, el camino feliz valida la creación, la negativa verifica que
> un título vacío no cree la tarea, y la de límites comprueba que 100
> caracteres se acepte y 101 se rechace."

**Mostrar:** abrir brevemente `test_hu01_login.py` y `test_hu02_crear.py`
(y opcionalmente `conftest.py` donde están las capturas automáticas).

---

## Escena 4 — Ejecución de las pruebas (2–3 min) ★ sección principal

**En pantalla:** terminal a pantalla completa.

1. Limpiar la terminal y ejecutar:
   ```powershell
   .\run_tests.ps1
   ```
2. Dejar correr la ejecución y narrar en vivo:
   > "Arranca la aplicación automáticamente y Selenium abre Chrome en modo
   > headless. Ahí van pasando los 15 casos: primero login, luego las
   > operaciones CRUD… pueden ver los estados PASSED uno a uno."
3. Esperar el resumen final y **dejar en pantalla**:
   ```
   15 passed in X.XXs
   ```

---

## Escena 5 — Reporte HTML con capturas (1–1.5 min)

**En pantalla:** navegador.

1. Abrir `reports/reporte.html`.
2. Mostrar: lista de los 15 casos con su estado verde.
3. Expandir un caso (por ejemplo, el de límites de crear tarea) y mostrar
   la **captura de pantalla incrustada**.
4. Abrir la carpeta `reports/screenshots/` y mostrar que hay una imagen
   automática por cada escenario.

> "Este es el reporte HTML con los resultados; cada caso incluye su captura
   automática del estado final del navegador."

---

## Escena 6 — Cierre (30 seg)

**En pantalla:** repositorio / tablero.

> "Como resumen: aplicación funcional con CRUD, 15 pruebas automatizadas con
> Selenium —camino feliz, negativa y límites por cada historia—, capturas
> automáticas y reporte HTML. Todo el código está en el repositorio público:
> [enlace]. Gracias."

---

## Checklist antes de subir a YouTube

- [ ] Video **público** (no "no listado" ni privado).
- [ ] Enlace de YouTube accesible sin iniciar sesión.
- [ ] Se ve el resumen `15 passed`.
- [ ] Se ve el reporte HTML con al menos una captura.
- [ ] Se ve el tablero de historias (Jira/Azure) o, en el peor caso, al
      menos el repo con `docs/historias_usuario.md`.
- [ ] Sin datos personales de otros cursos en pantalla.
- [ ] Título sugerido: "Tarea 4 – Pruebas Automatizadas con Selenium –
      [tu nombre]".
