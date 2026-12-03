"""
HU-04 · Actualizar tarea (Update del CRUD)
 - CP01 Camino feliz: editar título y prioridad de una tarea existente.
 - CP02 Prueba negativa: título vacío no actualiza y conserva el valor original.
 - CP03 Prueba de límites: título de 101 caracteres (sobre el máximo de 100)
        rechaza la actualización y la tarea queda intacta.
"""
import uuid

from conftest import clic, hacer_login


def _crear(driver, titulo, prioridad="media"):
    driver.find_element("id", "titulo").send_keys(titulo)
    driver.find_element("id", "prioridad").send_keys(prioridad)
    driver.find_element("id", "btn-crear").click()


def _abrir_editor_de_una_fila(driver):
    clic(driver, driver.find_elements("css selector", "a.btn-editar")[0])


def test_hu04_cp01_actualizar_tarea_camino_feliz(driver, base_url):
    """HU-04: los cambios realizados en el formulario se reflejan en el listado."""
    hacer_login(driver, base_url)

    titulo_original = f"Compra original {uuid.uuid4().hex[:6]}"
    _crear(driver, titulo_original)

    _abrir_editor_de_una_fila(driver)
    campo = driver.find_element("id", "titulo")
    campo.clear()
    campo.send_keys("Compra actualizada")
    driver.find_element("id", "prioridad").send_keys("alta")
    clic(driver, driver.find_element("id", "btn-actualizar"))

    filas = driver.find_elements("css selector", "tr.task-row")
    assert len(filas) == 1
    assert filas[0].find_element("class name", "titulo").text == "Compra actualizada"
    assert "alta" in filas[0].find_element("class name", "prioridad").text.lower()
    assert "actualizada correctamente" in driver.find_element(
        "id", "flash-messages").text.lower()


def test_hu04_cp02_actualizar_tarea_titulo_vacio(driver, base_url):
    """HU-04 (negativa): enviar el título vacío muestra el error y la tarea
    conserva su valor original."""
    hacer_login(driver, base_url)

    titulo_original = f"Producto {uuid.uuid4().hex[:6]}"
    _crear(driver, titulo_original)

    _abrir_editor_de_una_fila(driver)
    driver.find_element("id", "titulo").clear()
    clic(driver, driver.find_element("id", "btn-actualizar"))

    assert driver.current_url.endswith("/editar") or "editar" in driver.current_url
    error = driver.find_element("id", "error-msg")
    assert error.is_displayed()
    assert "el título es obligatorio" in error.text.lower()

    clic(driver, driver.find_element("id", "btn-cancelar"))
    filas = driver.find_elements("css selector", "tr.task-row")
    assert len(filas) == 1
    assert filas[0].find_element("class name", "titulo").text == titulo_original


def test_hu04_cp03_actualizar_tarea_limite_titulo(driver, base_url):
    """HU-04 (límites): un título de 101 caracteres supera el límite máximo
    (100) y no debe guardarse; la tarea conserva su valor original."""
    hacer_login(driver, base_url)

    titulo_original = f"Límite {uuid.uuid4().hex[:6]}"
    _crear(driver, titulo_original)

    _abrir_editor_de_una_fila(driver)
    driver.find_element("id", "titulo").clear()
    driver.find_element("id", "titulo").send_keys("X" * 101)
    clic(driver, driver.find_element("id", "btn-actualizar"))

    error = driver.find_element("id", "error-msg")
    assert error.is_displayed()
    assert "no puede exceder 100 caracteres" in error.text.lower()

    clic(driver, driver.find_element("id", "btn-cancelar"))
    filas = driver.find_elements("css selector", "tr.task-row")
    assert len(filas) == 1
    assert filas[0].find_element("class name", "titulo").text == titulo_original
