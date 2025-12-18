"""
Configuración del sistema de notificaciones WhatsApp
"""
from pathlib import Path

# Selenium
SELENIUM_URL = "http://localhost:4444/wd/hub"

# Chrome
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"

# Timeouts (segundos)
PAGE_LOAD_TIMEOUT = 10
CHAT_LOAD_TIMEOUT = 15
ELEMENT_WAIT_TIMEOUT = 20

# Delays (segundos)
DELAY_BETWEEN_MESSAGES = 3
DELAY_AFTER_CLICK = 2

# Rutas
BASE_DIR = Path(__file__).parent.parent
SCREENSHOTS_DIR = BASE_DIR / "screenshots"
SCREENSHOTS_ERRORS_DIR = SCREENSHOTS_DIR / "errors"
SCREENSHOTS_QR_DIR = SCREENSHOTS_DIR / "qr"

# Crear directorios
SCREENSHOTS_DIR.mkdir(exist_ok=True)
SCREENSHOTS_ERRORS_DIR.mkdir(exist_ok=True)
SCREENSHOTS_QR_DIR.mkdir(exist_ok=True)
