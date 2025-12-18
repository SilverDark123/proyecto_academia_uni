"""
Test script para probar login de WhatsApp Web con Selenium headless.
Captura screenshots en cada paso del proceso.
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
SELENIUM_URL = "http://selenium:4444/wd/hub"  # Usar nombre del servicio Docker
SCREENSHOTS_DIR = "./screenshots"  # Ruta relativa desde backend
PROFILE_DIR = "/home/seluser/.config/google-chrome"

# Crear directorio de screenshots si no existe
os.makedirs(SCREENSHOTS_DIR, exist_ok=True)

def save_screenshot(driver, name):
    """Guarda screenshot con timestamp"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{SCREENSHOTS_DIR}/{timestamp}_{name}.png"
    driver.save_screenshot(filename)
    print(f"✓ Screenshot guardado: {filename}")
    return filename

def setup_driver():
    """Configura Chrome headless con opciones anti-detección"""
    print("\n=== CONFIGURANDO CHROME HEADLESS ===")
    
    options = webdriver.ChromeOptions()
    
    # Modo headless
    options.add_argument('--headless=new')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument('--disable-gpu')
    
    # Tamaño de ventana (importante para screenshots)
    options.add_argument('--window-size=1920,1080')
    
    # Perfil persistente
    options.add_argument(f'--user-data-dir={PROFILE_DIR}')
    
    # Anti-detección
    options.add_argument('--disable-blink-features=AutomationControlled')
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option('useAutomationExtension', False)
    options.add_argument('--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36')
    
    print("✓ Opciones configuradas")
    print(f"✓ Perfil: {PROFILE_DIR}")
    print(f"✓ Screenshots: {SCREENSHOTS_DIR}")
    
    # Conectar a Selenium Grid
    print(f"\n=== CONECTANDO A SELENIUM ({SELENIUM_URL}) ===")
    driver = webdriver.Remote(
        command_executor=SELENIUM_URL,
        options=options
    )
    
    print("✓ Conectado a Selenium Grid")
    return driver

def test_whatsapp_login():
    """Prueba de login en WhatsApp Web con capturas de pantalla"""
    driver = None
    
    try:
        # 1. Setup
        driver = setup_driver()
        
        # 2. Navegar a WhatsApp Web
        print("\n=== NAVEGANDO A WHATSAPP WEB ===")
        driver.get("https://web.whatsapp.com/")
        print("✓ URL cargada")
        
        # Screenshot 1: Página inicial
        time.sleep(3)
        save_screenshot(driver, "01_pagina_inicial")
        
        # 3. Esperar a que cargue (QR o chat-list)
        print("\n=== ESPERANDO CARGA COMPLETA ===")
        time.sleep(10)  # Espera inicial para carga
        save_screenshot(driver, "02_despues_espera_10s")
        
        # 4. Detectar estado
        print("\n=== DETECTANDO ESTADO ===")
        
        # Intentar encontrar chat-list (ya logueado)
        try:
            chat_list = driver.find_element(By.CSS_SELECTOR, 'div[data-testid="chat-list"]')
            print("✓ ESTADO: YA LOGUEADO (chat-list encontrado)")
            save_screenshot(driver, "03_estado_logueado")
            return "LOGGED_IN"
        except NoSuchElementException:
            print("✗ No se encontró chat-list")
        
        # Intentar encontrar QR code
        try:
            # Buscar canvas del QR
            qr_canvas = driver.find_element(By.CSS_SELECTOR, 'canvas[aria-label="Scan me!"]')
            print("✓ ESTADO: NECESITA LOGIN (QR encontrado)")
            save_screenshot(driver, "03_qr_detectado")
            
            # Esperar un poco más para asegurar que el QR esté completamente renderizado
            time.sleep(2)
            save_screenshot(driver, "04_qr_final")
            
            print("\n=== QR CODE DISPONIBLE ===")
            print(f"→ Escanea el QR en: {SCREENSHOTS_DIR}/")
            print("→ Esperando 60 segundos para que escanees...")
            
            # Esperar a que se loguee
            for i in range(12):  # 12 * 5s = 60s
                time.sleep(5)
                print(f"  Esperando... ({(i+1)*5}s)")
                
                # Verificar si ya se logueó
                try:
                    driver.find_element(By.CSS_SELECTOR, 'div[data-testid="chat-list"]')
                    print("\n✓ LOGIN EXITOSO!")
                    save_screenshot(driver, "05_login_exitoso")
                    return "LOGIN_SUCCESS"
                except NoSuchElementException:
                    continue
            
            print("\n⚠ Timeout: No se detectó login en 60 segundos")
            save_screenshot(driver, "05_timeout")
            return "TIMEOUT"
            
        except NoSuchElementException:
            print("✗ No se encontró QR canvas")
            save_screenshot(driver, "03_estado_desconocido")
            
            # Intentar buscar cualquier elemento de WhatsApp
            print("\n=== BUSCANDO ELEMENTOS EN LA PÁGINA ===")
            try:
                # Guardar HTML para debugging
                html_file = f"{SCREENSHOTS_DIR}/page_source.html"
                with open(html_file, 'w', encoding='utf-8') as f:
                    f.write(driver.page_source)
                print(f"✓ HTML guardado en: {html_file}")
            except Exception as e:
                print(f"✗ Error guardando HTML: {e}")
            
            return "UNKNOWN"
    
    except Exception as e:
        print(f"\n✗ ERROR: {e}")
        if driver:
            save_screenshot(driver, "error")
        raise
    
    finally:
        if driver:
            print("\n=== CERRANDO NAVEGADOR ===")
            driver.quit()
            print("✓ Navegador cerrado")

if __name__ == "__main__":
    print("=" * 60)
    print("TEST: WhatsApp Web Login con Selenium Headless")
    print("=" * 60)
    
    result = test_whatsapp_login()
    
    print("\n" + "=" * 60)
    print(f"RESULTADO: {result}")
    print("=" * 60)
    print(f"\n→ Revisa los screenshots en: ./screenshots/")
    print("→ Si ves el QR, escanéalo y vuelve a ejecutar el script")
