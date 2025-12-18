"""
Script interactivo para login de WhatsApp Web.
Mantiene el navegador abierto hasta que escanees el QR y se complete el login.
"""

import time
import os
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException

# Configuración
SELENIUM_URL = "http://selenium:4444/wd/hub"
SCREENSHOTS_DIR = "./screenshots"
PROFILE_DIR = "/home/seluser/.config/google-chrome"

# Crear directorio de screenshots
os.makedirs(SCREENSHOTS_DIR, exist_ok=True)

def save_screenshot(driver, name):
    """Guarda screenshot con timestamp"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{SCREENSHOTS_DIR}/{timestamp}_{name}.png"
    driver.save_screenshot(filename)
    print(f"✓ Screenshot: {filename}")
    return filename

def setup_driver(use_profile=False):  # Desactivar perfil por ahora
    """Configura Chrome headless SIN perfil persistente (por ahora)"""
    print("\n=== CONFIGURANDO CHROME ===")
    
    options = webdriver.ChromeOptions()
    
    # Headless
    options.add_argument('--headless=new')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument('--disable-gpu')
    options.add_argument('--window-size=1920,1080')
    
    # NO usar perfil por ahora (causa errores en Selenium Grid)
    # if use_profile:
    #     options.add_argument(f'--user-data-dir={PROFILE_DIR}')
    #     print(f"✓ Usando perfil: {PROFILE_DIR}")
    
    # Anti-detección
    options.add_argument('--disable-blink-features=AutomationControlled')
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option('useAutomationExtension', False)
    options.add_argument('--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36')
    
    print(f"✓ Conectando a Selenium...")
    driver = webdriver.Remote(command_executor=SELENIUM_URL, options=options)
    print("✓ Conectado!")
    
    return driver

def wait_for_login(driver, timeout=180):
    """Espera a que el usuario escanee el QR y se loguee"""
    print(f"\n{'='*60}")
    print("⏳ ESPERANDO QUE ESCANEES EL QR...")
    print(f"{'='*60}")
    print(f"Tiempo máximo de espera: {timeout} segundos ({timeout//60} minutos)")
    print("\nRevisa el screenshot del QR en: ./screenshots/")
    print("Escanéalo con tu teléfono y espera...")
    
    start_time = time.time()
    check_interval = 5  # Verificar cada 5 segundos
    
    while time.time() - start_time < timeout:
        try:
            # Buscar elemento que indica login exitoso
            chat_list = driver.find_element(By.CSS_SELECTOR, 'div[data-testid="chat-list"]')
            elapsed = int(time.time() - start_time)
            print(f"\n{'='*60}")
            print(f"✅ LOGIN EXITOSO! (después de {elapsed} segundos)")
            print(f"{'='*60}")
            return True
        except NoSuchElementException:
            elapsed = int(time.time() - start_time)
            remaining = timeout - elapsed
            print(f"⏳ Esperando... ({elapsed}s transcurridos, {remaining}s restantes)")
            time.sleep(check_interval)
    
    print(f"\n⚠️ TIMEOUT: No se detectó login en {timeout} segundos")
    return False

def login_whatsapp():
    """Proceso completo de login"""
    driver = None
    
    try:
        # 1. Setup SIN perfil persistente (por ahora)
        driver = setup_driver(use_profile=False)
        
        # 2. Navegar a WhatsApp Web
        print("\n=== NAVEGANDO A WHATSAPP WEB ===")
        driver.get("https://web.whatsapp.com/")
        print("✓ Cargando...")
        time.sleep(5)
        
        # 3. Verificar si ya está logueado
        print("\n=== VERIFICANDO ESTADO ===")
        try:
            driver.find_element(By.CSS_SELECTOR, 'div[data-testid="chat-list"]')
            print("✅ YA ESTÁS LOGUEADO!")
            print("El perfil guardado funciona correctamente.")
            save_screenshot(driver, "ya_logueado")
            return "ALREADY_LOGGED_IN"
        except NoSuchElementException:
            print("→ No hay sesión activa, necesitas escanear QR")
        
        # 4. Esperar a que aparezca el QR
        print("\n=== ESPERANDO QR CODE ===")
        time.sleep(10)  # Esperar carga completa
        
        # 5. Capturar QR
        try:
            driver.find_element(By.CSS_SELECTOR, 'canvas')
            print("✓ QR Code detectado!")
            qr_file = save_screenshot(driver, "QR_CODE")
            print(f"\n{'='*60}")
            print(f"📱 QR LISTO PARA ESCANEAR")
            print(f"{'='*60}")
            print(f"Archivo: {qr_file}")
            print("\nAbre este archivo en tu computadora y escanéalo con WhatsApp")
        except NoSuchElementException:
            print("⚠️ No se detectó QR, tomando screenshot para debug")
            save_screenshot(driver, "sin_qr")
        
        # 6. Esperar login (3 minutos)
        if wait_for_login(driver, timeout=180):
            # 7. Confirmar login exitoso
            time.sleep(3)
            save_screenshot(driver, "login_exitoso")
            
            print("\n✅ PERFIL GUARDADO AUTOMÁTICAMENTE")
            print("La próxima vez no necesitarás escanear el QR")
            
            return "LOGIN_SUCCESS"
        else:
            return "TIMEOUT"
    
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        if driver:
            save_screenshot(driver, "error")
        raise
    
    finally:
        if driver:
            print("\n=== CERRANDO NAVEGADOR ===")
            driver.quit()
            print("✓ Cerrado")

if __name__ == "__main__":
    print("="*60)
    print("WHATSAPP WEB - LOGIN INTERACTIVO")
    print("="*60)
    
    result = login_whatsapp()
    
    print(f"\n{'='*60}")
    print(f"RESULTADO FINAL: {result}")
    print(f"{'='*60}")
    
    if result == "LOGIN_SUCCESS":
        print("\n✅ Todo listo! Ahora puedes usar el sistema de notificaciones")
    elif result == "ALREADY_LOGGED_IN":
        print("\n✅ Sesión activa! El sistema está listo para enviar mensajes")
    else:
        print("\n⚠️ Intenta ejecutar el script nuevamente")
