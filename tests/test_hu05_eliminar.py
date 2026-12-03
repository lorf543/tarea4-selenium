"""
HU-05 · Eliminar tarea (Delete del CRUD)
 - CP01 Camino feliz: confirmar la eliminación borra la tarea del listado.
 - CP02 Prueba negativa: cancelar en la confirmación conserva la tarea.
 - CP03 Prueba de límites: eliminar la única tarea deja el listado en su
        estado límite (0 tareas / lista vacía).
"""
import uuid

from conftest import clic, hacer_login


def _crear(driver, titulo):
    driver.find_element("id", "titulo").send_keys(titulo)
    driver.find_element("id", "btn-crear").click()


def test_hu05_cp01_eliminar_tarea_camino_feliz(driver, base_url):
    """HU-05: al confirmar, la tarea desaparece del listado."""
    hacer_login(driver, base_url)

    titulo = f"Borrar {uuid.uuid4().hex[:6]}"
    _crear(driver, titulo)
    assert len(driver.find_elements("css selector", "tr.task-row")) == 1

    clic(driver, driver.find_element("css selector", "a.btn-eliminar"))
    assert "confirmar eliminación" in driver.find_element(
        "css selector", "h2").text.lower()

    clic(driver, driver.find_element("id", "btn-confirmar-eliminar"))

    assert driver.find_elements("css selector", "tr.task-row") == []
    assert "eliminada correctamente" in driver.find_element(
        "id", "flash-messages").text.lower()


def test_hu05_cp02_eliminar_tarea_cancelar(driver, base_url):
    """HU-05 (negativa): al cancelar la confirmación la tarea NO se elimina."""
    hacer_login(driver, base_url)

    titulo = f"Conservar {uuid.uuid4().hex[:6]}"
    _crear(driver, titulo)

    clic(driver, driver.find_element("css selector", "a.btn-eliminar"))
    clic(driver, driver.find_element("id", "btn-cancelar-eliminar"))

    filas = driver.find_elements("css selector", "tr.task-row")
    assert len(filas) == 1
    assert filas[0].find_element("class name", "titulo").text == titulo


def test_hu05_cp03_eliminar_ultima_tarea_estado_limite(driver, base_url):
    """HU-05 (límites): eliminar la última tarea deja la lista en el estado
    límite de 0 registros y se muestra el mensaje de lista vacía."""
    hacer_login(driver, base_url)

    _crear(driver, f"Única {uuid.uuid4().hex[:6]}")
    assert len(driver.find_elements("css selector", "tr.task-row")) == 1

    clic(driver, driver.find_element("css selector", "a.btn-eliminar"))
    clic(driver, driver.find_element("id", "btn-confirmar-eliminar"))

    assert driver.find_elements("css selector", "tr.task-row") == []
    vacio = driver.find_element("id", "empty-state")
    assert vacio.is_displayed()
    assert "no hay tareas registradas" in vacio.text.lower()
