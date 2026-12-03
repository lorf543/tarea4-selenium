"""
HU-01 · Inicio de sesión (Login)
 - CP01 Camino feliz: credenciales válidas acceden al sistema.
 - CP02 Prueba negativa: credenciales inválidas son rechazadas.
 - CP03 Prueba de límites: campos vacíos (longitud mínima 0) son rechazados.
"""
from conftest import clic, hacer_login


def test_hu01_cp01_login_camino_feliz(driver, base_url):
    """HU-01: Con credenciales válidas el usuario accede a la lista de tareas."""
    driver.get(base_url + "/login")

    driver.find_element("id", "username").send_keys("admin")
    driver.find_element("id", "password").send_keys("admin123")
    clic(driver, driver.find_element("id", "btn-login"))

    assert "/tareas" in driver.current_url
    assert driver.find_element("id", "lista-tareas").is_displayed()
    assert "Sesión: admin" in driver.find_element("id", "user-session").text


def test_hu01_cp02_login_credenciales_invalidas(driver, base_url):
    """HU-01 (negativa): contraseña incorrecta muestra error y no redirige."""
    hacer_login(driver, base_url, usuario="admin", password="clave-mala")

    assert driver.current_url.endswith("/login")
    error = driver.find_element("id", "error-msg")
    assert error.is_displayed()
    assert "incorrectos" in error.text.lower()


def test_hu01_cp03_login_campos_vacios(driver, base_url):
    """HU-01 (límites): enviar el formulario con ambos campos vacíos (mínimo 0
    caracteres) debe bloquear el inicio de sesión con un mensaje de validación."""
    driver.get(base_url + "/login")
    clic(driver, driver.find_element("id", "btn-login"))

    assert driver.current_url.endswith("/login")
    error = driver.find_element("id", "error-msg")
    assert error.is_displayed()
    assert "debe ingresar usuario y contraseña" in error.text.lower()
