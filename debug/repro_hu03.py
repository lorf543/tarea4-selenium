"""Diagnóstico: reproduce el fallo de HU-03 CP01 y recoge información."""
import os
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

ROOT = Path(__file__).resolve().parents[1]
BASE_URL = "http://127.0.0.1:5056"
APP = ROOT / "app" / "app.py"


def esperar(url, timeout=30):
    fin = time.time() + timeout
    while time.time() < fin:
        try:
            with urllib.request.urlopen(url, timeout=2) as r:
                if r.status == 200:
                    return True
        except Exception:
            time.sleep(0.3)
    return False


def main():
    env = os.environ.copy()
    env["TESTING"] = "1"
    env["PORT"] = "5056"
    proc = subprocess.Popen(
        [sys.executable, str(APP)],
        env=env, cwd=str(ROOT / "app"),
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    # app.py usa puerto fijo 5055; liberamos si ya corre uno propio
    if not esperar(BASE_URL + "/login"):
        proc.kill()
        print("No arrancó en 5056 (app usa 5055 fijo). Abortando.")
        return

    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--window-size=1400,1000")
    drv = webdriver.Chrome(options=options)
    drv.implicitly_wait(5)
    try:
        drv.get(BASE_URL + "/login")
        drv.find_element(By.ID, "username").send_keys("admin")
        drv.find_element(By.ID, "password").send_keys("admin123")
        drv.find_element(By.ID, "btn-login").click()

        # Crear tarea 1
        drv.find_element(By.ID, "titulo").send_keys("Comprar viures 111")
        drv.find_element(By.ID, "btn-crear").click()

        # Crear tarea 2 (igual que el test)
        drv.find_element(By.ID, "titulo").send_keys("Pasear al perro 222")
        drv.find_element(By.ID, "btn-crear").click()

        print("== Diagnóstico tras el 2do crear ==")
        print("url:", drv.current_url)
        print("readyState:", drv.execute_script("return document.readyState"))
        try:
            el = drv.find_element(By.ID, "busqueda")
            print("elemento encontrado:", el.rect)
            print("displayed:", el.is_displayed(), "enabled:", el.is_enabled())
            print("mismo documento:",
                  drv.execute_script("return document === arguments[0].ownerDocument", el))
            cx = el.rect["x"] + el.rect["width"] / 2
            cy = el.rect["y"] + el.rect["height"] / 2
            cubierto = drv.execute_script(
                "return document.elementFromPoint(arguments[0], arguments[1])"
                " ? document.elementFromPoint(arguments[0], arguments[1]).id "
                "|| document.elementFromPoint(arguments[0], arguments[1]).tagName : 'nada'",
                cx, cy)
            print("elemento en el centro del input:", cubierto)
            el.send_keys("Prueba acento: víveres")
            print(">> send_keys: OK")
        except Exception as e:
            print(">> send_keys FALLÓ:", type(e).__name__, str(e)[:200])
            print("url ahora:", drv.current_url)
            print("readyState ahora:",
                  drv.execute_script("return document.readyState"))
            # reintento tras encontrar de nuevo
            try:
                el2 = WebDriverWait(drv, 5).until(
                    EC.element_to_be_clickable((By.ID, "busqueda")))
                el2.send_keys("reintento")
                print(">> reintento con wait: OK")
            except Exception as e2:
                print(">> reintento FALLÓ:", type(e2).__name__, str(e2)[:200])
    finally:
        drv.quit()
        proc.kill()


if __name__ == "__main__":
    main()
