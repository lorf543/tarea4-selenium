"""
HU-02 · Crear tarea (Create del CRUD)
 - CP01 Camino feliz: crear una tarea válida.
 - CP02 Prueba negativa: título vacío no crea la tarea.
 - CP03 Prueba de límites: título de 100 caracteres (máximo permitido) se crea;
        101 caracteres (superior al límite) se rechaza.
"""
import uuid

from conftest import clic, hacer_login


def _crear(driver, titulo, descripcion="", prioridad="media"):
    driver.find_element("id", "titulo").send_keys(titulo)
    if descripcion:
        driver.find_element("id", "descripcion").send_keys(descripcion)
    driver.find_element("id", "prioridad").send_keys(prioridad)
    clic(driver, driver.find_element("id", "btn-crear"))


def test_hu02_cp01_crear_tarea_camino_feliz(driver, base_url):
    """HU-02: una tarea con datos válidos se crea y aparece en el listado."""
    hacer_login(driver, base_url)

    titulo = f"Tarea automatizada {uuid.uuid4().hex[:8]}"
    _crear(driver, titulo, descripcion="Descripción de prueba", prioridad="alta")

    filas = driver.find_elements("css selector", "tr.task-row")
    assert len(filas) == 1
    assert filas[0].find_element("class name", "titulo").text == titulo
    assert "creada correctamente" in driver.find_element(
        "id", "flash-messages").text.lower()


def test_hu02_cp02_crear_tarea_titulo_vacio(driver, base_url):
    """HU-02 (negativa): sin título la tarea no se crea y aparece el error."""
    hacer_login(driver, base_url)

    clic(driver, driver.find_element("id", "btn-crear"))  # título vacío

    assert driver.find_elements("css selector", "tr.task-row") == []
    mensajes = driver.find_element("id", "flash-messages").text
    assert "el título es obligatorio" in mensajes.lower()


def test_hu02_cp03_crear_tarea_limite_titulo(driver, base_url):
    """HU-02 (límites): 100 caracteres es el máximo permitido y se acepta;
    101 caracteres lo excede y debe rechazarse sin crear la tarea."""
    hacer_login(driver, base_url)

    titulo_100 = "T" * 100  # exactamente el máximo
    _crear(driver, titulo_100)
    filas = driver.find_elements("css selector", "tr.task-row")
    assert len(filas) == 1
    assert len(filas[0].find_element("class name", "titulo").text) == 100

    driver.find_element("id", "titulo").clear()
    titulo_101 = "T" * 101  # un carácter sobre el límite
    driver.find_element("id", "titulo").send_keys(titulo_101)
    clic(driver, driver.find_element("id", "btn-crear"))

    assert len(driver.find_elements("css selector", "tr.task-row")) == 1
    mensajes = driver.find_element("id", "flash-messages").text
    assert "no puede exceder 100 caracteres" in mensajes.lower()
