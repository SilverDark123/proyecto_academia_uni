"""
Utilidades para manejo de screenshots
"""
from datetime import datetime
from config.settings import SCREENSHOTS_ERRORS_DIR, SCREENSHOTS_QR_DIR

def save_qr_screenshot(driver) -> str:
    """Guarda screenshot del QR"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = SCREENSHOTS_QR_DIR / f"{timestamp}_qr.png"
    driver.save_screenshot(str(filename))
    return filename

def save_error_screenshot(driver, phone: str, error: str) -> str:
    """Guarda screenshot de error"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = SCREENSHOTS_ERRORS_DIR / f"{timestamp}_error_{phone}.png"
    driver.save_screenshot(str(filename))
    return filename
