"""
HU-03 · Consultar tareas (Read del CRUD, listado y búsqueda)
 - CP01 Camino feliz: buscar una tarea existente la muestra en el listado.
 - CP02 Prueba negativa: buscar una tarea inexistente muestra "sin resultados".
 - CP03 Prueba de límites: búsqueda de 100 caracteres (máximo) válida;
        búsqueda de 101 caracteres (superior al límite) rechazada.
"""
import uuid

from conftest import clic, hacer_login


def _crear(driver, titulo):
    driver.find_element("id", "titulo").send_keys(titulo)
    clic(driver, driver.find_element("id", "btn-crear"))


def test_hu03_cp01_consultar_tarea_existente(driver, base_url):
    """HU-03: la búsqueda por título devuelve únicamente la tarea coincidente."""
    hacer_login(driver, base_url)

    coincide = f"Comprar víveres {uuid.uuid4().hex[:6]}"
    otra = f"Pasear al perro {uuid.uuid4().hex[:6]}"
    _crear(driver, coincide)
    _crear(driver, otra)

    driver.find_element("id", "busqueda").send_keys(coincide)
    clic(driver, driver.find_element("id", "btn-buscar"))

    filas = driver.find_elements("css selector", "tr.task-row")
    assert len(filas) == 1
    assert filas[0].find_element("class name", "titulo").text == coincide


def test_hu03_cp02_consultar_tarea_inexistente(driver, base_url):
    """HU-03 (negativa): buscar algo que no existe muestra mensaje de
    resultados vacíos y ninguna fila."""
    hacer_login(driver, base_url)

    driver.find_element("id", "busqueda").send_keys("tarea-que-no-existe-xyz")
    clic(driver, driver.find_element("id", "btn-buscar"))

    assert driver.find_elements("css selector", "tr.task-row") == []
    aviso = driver.find_element("id", "no-results")
    assert aviso.is_displayed()
    assert "no se encontraron tareas" in aviso.text.lower()


def test_hu03_cp03_consultar_limite_longitud_busqueda(driver, base_url):
    """HU-03 (límites): una búsqueda de exactamente 100 caracteres es válida
    (se ejecuta sin error); una de 101 caracteres excede el límite y debe
    rechazarse con mensaje de error."""
    hacer_login(driver, base_url)

    driver.find_element("id", "busqueda").send_keys("b" * 100)
    clic(driver, driver.find_element("id", "btn-buscar"))
    assert driver.find_elements(
        "css selector", "#error-busqueda") == []  # sin error al límite exacto

    driver.find_element("id", "busqueda").clear()
    driver.find_element("id", "busqueda").send_keys("b" * 101)
    clic(driver, driver.find_element("id", "btn-buscar"))

    error = driver.find_element("id", "error-busqueda")
    assert error.is_displayed()
    assert "no puede exceder 100 caracteres" in error.text.lower()
    assert driver.find_elements("css selector", "tr.task-row") == []
