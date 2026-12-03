# PowerShell - Ejecuta las pruebas Selenium y genera el reporte HTML
.\venv\Scripts\python.exe -m pytest tests\ -v --html=reports\reporte.html --self-contained-html
