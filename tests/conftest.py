"""
Configuración global de las pruebas automatizadas con Selenium.

- Arranca la aplicación Flask automáticamente antes de ejecutar los tests.
- Abre Chrome (headless) una sola vez por sesión.
- Reinicia los datos de la aplicación antes de cada prueba.
- Toma una captura de pantalla automática de cada caso de prueba y la
  adjunta al reporte HTML (pytest-html).
"""
import base64
import os
import re
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

import pytest
from pytest_html import extras
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

ROOT = Path(__file__).resolve().parents[1]
APP_DIR = ROOT / "app"
REPORTS_DIR = ROOT / "reports"
SCREENSHOTS_DIR = REPORTS_DIR / "screenshots"
BASE_URL = "http://127.0.0.1:5055"

CREDENCIALES_OK = {"usuario": "admin", "password": "admin123"}


# ---------------------------------------------------------------------------
# Servidor de la aplicación bajo prueba
# ---------------------------------------------------------------------------
def _esperar_servidor(url, timeout=30):
    fin = time.time() + timeout
    while time.time() < fin:
        try:
            with urllib.request.urlopen(url, timeout=2) as resp:
                if resp.status == 200:
                    return True
        except Exception:
            time.sleep(0.3)
    return False


@pytest.fixture(scope="session")
def base_url():
    SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)
    env = os.environ.copy()
    env["TESTING"] = "1"  # habilita la ruta /__test__/reset

    proc = subprocess.Popen(
        [sys.executable, str(APP_DIR / "app.py")],
        env=env,
        cwd=str(APP_DIR),
        stdout=subprocess.DEVNULL,  # nunca PIPE: se llenaría y bloquearía el servidor
        stderr=subprocess.DEVNULL,
    )
    try:
        if not _esperar_servidor(BASE_URL + "/login"):
            raise RuntimeError("La aplicación no arrancó en " + BASE_URL)
        yield BASE_URL
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=10)
        except subprocess.TimeoutExpired:
            proc.kill()


# ---------------------------------------------------------------------------
# Navegador
# ---------------------------------------------------------------------------
@pytest.fixture(scope="session")
def driver(base_url):
    from selenium import webdriver

    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--window-size=1400,1000")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    drv = webdriver.Chrome(options=options)
    drv.implicitly_wait(5)
    yield drv
    drv.quit()


# ---------------------------------------------------------------------------
# Aislamiento entre pruebas: limpia tareas y sesión antes de cada test
# ---------------------------------------------------------------------------
@pytest.fixture(autouse=True)
def app_limpia(base_url):
    urllib.request.urlopen(base_url + "/__test__/reset", timeout=5).read()
    yield


# ---------------------------------------------------------------------------
# Helper de login (reutilizado por todas las historias de usuario)
# ---------------------------------------------------------------------------
def clic(driver, elemento):
    """Hace click y espera a que la página termine de navegar/re-renderizar.

    Sin esta espera, el click puede devolver antes de que inicie la
    navegación y el elemento encontrado pertenezca al documento anterior
    ('element not interactable' / 'node does not belong to the document').
    """
    elemento.click()
    try:
        WebDriverWait(driver, 10).until(EC.staleness_of(elemento))
    except TimeoutException:
        pass  # la página se re-renderizó en el mismo documento


def hacer_login(driver, base_url,
                usuario=CREDENCIALES_OK["usuario"],
                password=CREDENCIALES_OK["password"]):
    driver.get(base_url + "/login")
    driver.find_element("id", "username").clear()
    driver.find_element("id", "password").clear()
    driver.find_element("id", "username").send_keys(usuario)
    driver.find_element("id", "password").send_keys(password)
    clic(driver, driver.find_element("id", "btn-login"))


# ---------------------------------------------------------------------------
# Captura automática de cada escenario + adjunto al reporte HTML
# ---------------------------------------------------------------------------
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when != "call":
        return

    funcargs = getattr(item, "funcargs", None) or {}
    drv = funcargs.get("driver")
    if drv is None:
        return

    try:
        png_b64 = drv.get_screenshot_as_base64()
    except Exception:
        return

    # Archivo suelto en reports/screenshots/
    nombre = re.sub(r"[^A-Za-z0-9_.-]+", "_", item.nodeid)
    nombre = nombre[:150] + ".png"
    (SCREENSHOTS_DIR / nombre).write_bytes(base64.b64decode(png_b64))

    # Adjunto embebido en el reporte HTML
    report.extras = getattr(report, "extras", [])
    report.extras.append(extras.png(png_b64, name="Captura del escenario"))
