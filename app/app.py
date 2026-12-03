"""
Tarea 4 - Pruebas Automatizadas con Selenium
Aplicación base: "Gestión de Tareas" (login + CRUD)

Ejecutar:  python app/app.py
Servidor:  http://127.0.0.1:5055
"""
import os

from flask import (
    Flask,
    flash,
    redirect,
    render_template,
    request,
    session,
    url_for,
)

app = Flask(__name__)
app.secret_key = "tarea4-selenium-secret-key"

# ---------------------------------------------------------------------------
# Configuración y datos en memoria
# ---------------------------------------------------------------------------
USERS = {"admin": "admin123"}

MIN_TITULO = 3
MAX_TITULO = 100
MAX_DESCRIPCION = 500
MAX_BUSQUEDA = 100
PRIORIDADES = ("alta", "media", "baja")

# username -> lista de tareas (CRUD en memoria)
TASKS = {}
_next_id = [0]


def _nuevo_id():
    _next_id[0] += 1
    return _next_id[0]


def tareas_del_usuario():
    """Devuelve la lista de tareas del usuario en sesión (o vacía)."""
    user = session.get("username")
    if user is None:
        return []
    return TASKS.setdefault(user, [])


def validar_titulo(titulo):
    """Valida el título. Devuelve mensaje de error o None si es válido."""
    if titulo is None or not titulo.strip():
        return "El título es obligatorio."
    if len(titulo.strip()) < MIN_TITULO:
        return f"El título debe tener al menos {MIN_TITULO} caracteres."
    if len(titulo.strip()) > MAX_TITULO:
        return f"El título no puede exceder {MAX_TITULO} caracteres."
    return None


def validar_descripcion(descripcion):
    if descripcion and len(descripcion) > MAX_DESCRIPCION:
        return f"La descripción no puede exceder {MAX_DESCRIPCION} caracteres."
    return None


# ---------------------------------------------------------------------------
# Rutas de autenticación (HU-01)
# ---------------------------------------------------------------------------
@app.route("/")
def inicio():
    return redirect(url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        username = (request.form.get("username") or "").strip()
        password = request.form.get("password") or ""

        if not username or not password:
            error = "Debe ingresar usuario y contraseña."
        elif USERS.get(username) != password:
            error = "Usuario o contraseña incorrectos."
        else:
            session.clear()
            session["username"] = username
            flash("Bienvenido al sistema de gestión de tareas.", "success")
            return redirect(url_for("lista_tareas"))

    return render_template("login.html", error=error)


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


# ---------------------------------------------------------------------------
# Requiere sesión
# ---------------------------------------------------------------------------
def requiere_login():
    if "username" not in session:
        return redirect(url_for("login"))
    return None


# ---------------------------------------------------------------------------
# Listar + buscar + crear (HU-02 y HU-03)
# ---------------------------------------------------------------------------
@app.route("/tareas", methods=["GET"])
def lista_tareas():
    protegido = requiere_login()
    if protegido:
        return protegido

    query = (request.args.get("q") or "")
    error_busqueda = None
    tareas = tareas_del_usuario()
    resultado = tareas
    buscando = bool(query.strip())

    if buscando:
        if len(query) > MAX_BUSQUEDA:
            error_busqueda = (
                f"La búsqueda no puede exceder {MAX_BUSQUEDA} caracteres."
            )
            resultado = []
        else:
            q = query.strip().lower()
            resultado = [
                t for t in tareas
                if q in t["titulo"].lower() or q in (t["descripcion"] or "").lower()
            ]

    return render_template(
        "lista.html",
        tareas=resultado,
        buscando=buscando,
        query=query,
        error_busqueda=error_busqueda,
        prioridades=PRIORIDADES,
        user=session["username"],
    )


@app.route("/tareas", methods=["POST"])
def crear_tarea():
    protegido = requiere_login()
    if protegido:
        return protegido

    titulo = request.form.get("titulo") or ""
    descripcion = (request.form.get("descripcion") or "").strip()
    prioridad = request.form.get("prioridad") or "media"

    error = validar_titulo(titulo) or validar_descripcion(descripcion)
    if prioridad not in PRIORIDADES:
        error = "La prioridad seleccionada no es válida."

    if error:
        flash(error, "danger")
        return redirect(url_for("lista_tareas"))

    tareas_del_usuario().append(
        {
            "id": _nuevo_id(),
            "titulo": titulo.strip(),
            "descripcion": descripcion,
            "prioridad": prioridad,
        }
    )
    flash("Tarea creada correctamente.", "success")
    return redirect(url_for("lista_tareas"))


# ---------------------------------------------------------------------------
# Actualizar (HU-04)
# ---------------------------------------------------------------------------
def _buscar_tarea(tid):
    for t in tareas_del_usuario():
        if t["id"] == tid:
            return t
    return None


@app.route("/tareas/<int:tid>/editar", methods=["GET", "POST"])
def editar_tarea(tid):
    protegido = requiere_login()
    if protegido:
        return protegido

    tarea = _buscar_tarea(tid)
    if tarea is None:
        flash("La tarea solicitada no existe.", "danger")
        return redirect(url_for("lista_tareas"))

    if request.method == "GET":
        return render_template(
            "editar.html",
            tarea=tarea,
            prioridades=PRIORIDADES,
            error=None,
            user=session["username"],
        )

    titulo = request.form.get("titulo") or ""
    descripcion = (request.form.get("descripcion") or "").strip()
    prioridad = request.form.get("prioridad") or "media"

    error = validar_titulo(titulo) or validar_descripcion(descripcion)
    if prioridad not in PRIORIDADES:
        error = "La prioridad seleccionada no es válida."

    if error:
        # No se modifica la tarea; se vuelve a mostrar el formulario con el error
        return render_template(
            "editar.html",
            tarea=tarea,
            prioridades=PRIORIDADES,
            error=error,
            user=session["username"],
        )

    tarea["titulo"] = titulo.strip()
    tarea["descripcion"] = descripcion
    tarea["prioridad"] = prioridad
    flash("Tarea actualizada correctamente.", "success")
    return redirect(url_for("lista_tareas"))


# ---------------------------------------------------------------------------
# Eliminar (HU-05)
# ---------------------------------------------------------------------------
@app.route("/tareas/<int:tid>/eliminar", methods=["GET", "POST"])
def eliminar_tarea(tid):
    protegido = requiere_login()
    if protegido:
        return protegido

    tarea = _buscar_tarea(tid)
    if tarea is None:
        flash("La tarea solicitada no existe.", "danger")
        return redirect(url_for("lista_tareas"))

    if request.method == "GET":
        # Página de confirmación (camino feliz / negativo de HU-05)
        return render_template(
            "confirmar_eliminar.html",
            tarea=tarea,
            user=session["username"],
        )

    tareas_del_usuario().remove(tarea)
    flash("Tarea eliminada correctamente.", "success")
    return redirect(url_for("lista_tareas"))


# ---------------------------------------------------------------------------
# Ruta auxiliar SOLO para pruebas (limpia datos y sesión entre tests)
# ---------------------------------------------------------------------------
@app.route("/__test__/reset", methods=["GET"])
def test_reset():
    if os.environ.get("TESTING") != "1":
        return "Not found", 404
    TASKS.clear()
    session.clear()
    return "ok", 200


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=int(os.environ.get("PORT", 5055)), debug=False)
