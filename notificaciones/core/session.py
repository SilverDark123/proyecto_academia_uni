"""
Manejo de sesión de WhatsApp Web
"""
import time
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
from utils.screenshots import save_qr_screenshot

def check_login_status(driver):
    """Verifica si ya está logueado en WhatsApp Web"""
    try:
        driver.find_element(By.CSS_SELECTOR, 'div[data-testid="chat-list"]')
        return True
    except NoSuchElementException:
        return False

def wait_for_login(driver, timeout=180):
    """Espera a que el usuario escanee el QR y se loguee"""
    # Navegar a WhatsApp Web
    driver.get("https://web.whatsapp.com/")
    time.sleep(10)
    
    # Verificar si ya está logueado
    if check_login_status(driver):
        print("✓ Ya estás logueado")
        return True
    
    # Capturar QR
    qr_path = save_qr_screenshot(driver)
    print(f"\n{'='*60}")
    print("📱 ESCANEA EL QR CON TU TELÉFONO")
    print(f"{'='*60}")
    print(f"Archivo: {qr_path}")
    
    respuesta = input("\n¿Ya te logueaste? (si/no): ").strip().lower()
    return respuesta == "si"
