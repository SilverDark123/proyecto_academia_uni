"""
Test script SIMPLIFICADO para probar WhatsApp Web con Selenium headless.
Sin perfil persistente en primera ejecución.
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
    """Configura Chrome headless SIN perfil persistente"""
    print("\n=== CONFIGURANDO CHROME HEADLESS ===")
    
    options = webdriver.ChromeOptions()
    
    # Modo headless
    options.add_argument('--headless=new')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument('--disable-gpu')
    
    # Tamaño de ventana
    options.add_argument('--window-size=1920,1080')
    
    # Anti-detección
    options.add_argument('--disable-blink-features=AutomationControlled')
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option('useAutomationExtension', False)
    options.add_argument('--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36')
    
    print("✓ Opciones configuradas")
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
    """Prueba de login en WhatsApp Web"""
    driver = None
    
    try:
        # 1. Setup
        driver = setup_driver()
        
        # 2. Navegar a WhatsApp Web
        print("\n=== NAVEGANDO A WHATSAPP WEB ===")
        driver.get("https://web.whatsapp.com/")
        print("✓ URL cargada")
        
        # Screenshot 1: Página inicial (inmediato)
        time.sleep(2)
        save_screenshot(driver, "01_pagina_inicial")
        
        # 3. Esperar carga
        print("\n=== ESPERANDO CARGA ===")
        print("Esperando 10 segundos...")
        time.sleep(10)
        save_screenshot(driver, "02_despues_10s")
        
        # 4. Buscar QR
        print("\n=== BUSCANDO QR CODE ===")
        try:
            # Intentar encontrar el QR
            qr_element = driver.find_element(By.CSS_SELECTOR, 'canvas')
            print("✓ Canvas encontrado (probablemente QR)")
            save_screenshot(driver, "03_qr_detectado")
            
            # Esperar un poco más para que se renderice completamente
            time.sleep(3)
            save_screenshot(driver, "04_qr_final")
            
            print("\n" + "="*60)
            print("✓ QR CODE CAPTURADO EXITOSAMENTE")
            print("="*60)
            print(f"\n→ Revisa los screenshots en: {SCREENSHOTS_DIR}/")
            print("→ Busca archivos con nombre *_qr_*.png")
            
            return "QR_CAPTURED"
            
        except NoSuchElementException:
            print("✗ No se encontró canvas (QR)")
            save_screenshot(driver, "03_sin_qr")
            
            # Guardar HTML para debugging
            html_file = f"{SCREENSHOTS_DIR}/page_source.html"
            with open(html_file, 'w', encoding='utf-8') as f:
                f.write(driver.page_source)
            print(f"✓ HTML guardado en: {html_file}")
            
            return "NO_QR"
    
    except Exception as e:
        print(f"\n✗ ERROR: {e}")
        import traceback
        traceback.print_exc()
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
    print("TEST SIMPLIFICADO: WhatsApp Web - Captura de QR")
    print("=" * 60)
    
    result = test_whatsapp_login()
    
    print("\n" + "=" * 60)
    print(f"RESULTADO: {result}")
    print("=" * 60)
