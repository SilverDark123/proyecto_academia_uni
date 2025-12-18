"""
Script simple para probar envío de mensajes WhatsApp.
Usa input() para confirmar login manual.
"""

import time
import urllib.parse
import os
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Configuración
SELENIUM_URL = "http://localhost:4444/wd/hub"  # Selenium en Docker local
TEST_PHONE = ["51969728039", "51970253943", "51984618002", "51949850422"]  # Sin el +
TEST_MESSAGE = "Su kuenta del banko a sido jakiada por fabor de mandar su numero de kuenta y el se uve uve que sta en la parte trazera att Banco BCSPN"

# Rutas absolutas (funciona desde cualquier directorio)
SCRIPT_DIR = Path(__file__).parent.parent  # Directorio notificaciones/
SCREENSHOTS_DIR = SCRIPT_DIR / "screenshots"
SCREENSHOTS_DIR.mkdir(exist_ok=True)  # Crear si no existe

def setup_driver():
    """Configura Chrome headless con User-Agent actualizado"""
    print("\n=== CONFIGURANDO CHROME ===")
    options = webdriver.ChromeOptions()
    
    # Headless
    options.add_argument('--headless=new')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument('--disable-gpu')
    options.add_argument('--window-size=1920,1080')
    
    # User-Agent actualizado (Chrome 131)
    options.add_argument('--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36')
    
    # Anti-detección mejorado
    options.add_argument('--disable-blink-features=AutomationControlled')
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option('useAutomationExtension', False)
    options.add_argument('--disable-web-security')
    options.add_argument('--allow-running-insecure-content')
    
    # Preferencias adicionales
    prefs = {
        "profile.default_content_setting_values.notifications": 2,  # Bloquear notificaciones
        "profile.default_content_settings.popups": 0
    }
    options.add_experimental_option("prefs", prefs)
    
    driver = webdriver.Remote(command_executor=SELENIUM_URL, options=options)
    print("✓ Conectado a Selenium")
    print("✓ User-Agent: Chrome 131.0.0.0")
    return driver

def send_whatsapp_message():
    """Proceso completo de envío de mensaje"""
    driver = None
    
    try:
        # 1. Setup
        driver = setup_driver()
        
        # 2. Abrir WhatsApp Web
        print("\n=== ABRIENDO WHATSAPP WEB ===")
        driver.get("https://web.whatsapp.com/")
        print("✓ Cargando...")
        time.sleep(10)  # Esperar carga inicial
        
        # 3. Tomar screenshot del QR
        print("\n=== CAPTURANDO QR ===")
        qr_path = SCREENSHOTS_DIR / "qr_para_escanear.png"
        driver.save_screenshot(str(qr_path))
        print(f"✓ Screenshot guardado: {qr_path}")
        
        # 4. ESPERAR INPUT DEL USUARIO
        print("\n" + "="*60)
        print("📱 ESCANEA EL QR CON TU TELÉFONO")
        print("="*60)
        print(f"\nArchivo: {qr_path}")
        print("\nCuando hayas escaneado el QR y veas tus chats...")
        
        respuesta = input("\n¿Ya te logueaste? (si/no): ").strip().lower()
        
        if respuesta != "si":
            print("\n❌ Cancelado por el usuario")
            return "CANCELLED"
        
        # 5. Enviar mensajes a todos los números
        total_numeros = len(TEST_PHONE)
        exitosos = 0
        fallidos = 0
        
        print("\n" + "="*60)
        print(f"📤 INICIANDO ENVÍO A {total_numeros} NÚMEROS")
        print("="*60)
        
        # Iniciar timer total
        inicio_total = time.time()
        
        for idx, phone in enumerate(TEST_PHONE, 1):
            print(f"\n{'='*60}")
            print(f"📱 NÚMERO {idx}/{total_numeros}: +{phone}")
            print(f"{'='*60}")
            
            # Iniciar timer para este número
            inicio_numero = time.time()
            
            try:
                # Construir URL con mensaje
                mensaje_encoded = urllib.parse.quote(TEST_MESSAGE)
                url = f"https://web.whatsapp.com/send?phone={phone}&text={mensaje_encoded}"
                
                print(f"✓ Navegando al chat...")
                driver.get(url)
                print(f"✓ Navegando al chat...")
                driver.get(url)
                
                # 6. Esperar a que cargue el chat
                print("✓ Esperando carga del chat...")
                time.sleep(15)
                
                # 7. Buscar el campo de texto
                wait = WebDriverWait(driver, 20)
                
                print("✓ Buscando campo de texto...")
                campo_texto = wait.until(
                    EC.presence_of_element_located((By.CSS_SELECTOR, 'div[contenteditable="true"][role="textbox"]'))
                )
                print("✓ Campo de texto encontrado!")
                
                # Click en el campo
                campo_texto.click()
                time.sleep(2)
                
                # 8. Buscar y hacer click en el botón de enviar
                print("✓ Buscando botón de enviar...")
                
                boton_encontrado = False
                selectores_boton = [
                    'button[aria-label="Enviar"]',
                    'button[data-tab="11"]',
                    'span[data-icon="send"]',
                    'button[type="button"] svg[viewBox="0 0 24 24"]'
                ]
                
                for selector in selectores_boton:
                    try:
                        boton_enviar = wait.until(
                            EC.element_to_be_clickable((By.CSS_SELECTOR, selector))
                        )
                        boton_encontrado = True
                        break
                    except:
                        continue
                
                if not boton_encontrado:
                    try:
                        boton_enviar = wait.until(
                            EC.element_to_be_clickable((By.XPATH, '//button[@aria-label="Enviar"]'))
                        )
                        boton_encontrado = True
                    except:
                        print(f"❌ No se pudo encontrar el botón de enviar para +{phone}")
                        fallidos += 1
                        continue
                
                # Click en el botón
                print("✓ Enviando mensaje...")
                boton_enviar.click()
                
                # Esperar confirmación
                time.sleep(5)
                
                # Calcular tiempo para este número
                tiempo_numero = time.time() - inicio_numero
                
                print(f"✅ Mensaje enviado exitosamente a +{phone}")
                print(f"⏱️  Tiempo: {tiempo_numero:.2f}s")
                exitosos += 1
                
                # Delay entre mensajes para evitar detección
                if idx < total_numeros:
                    delay = 3
                    print(f"⏳ Esperando {delay}s antes del siguiente mensaje...")
                    time.sleep(delay)
                
            except Exception as e:
                tiempo_numero = time.time() - inicio_numero
                print(f"❌ Error al enviar a +{phone}: {e}")
                print(f"⏱️  Tiempo: {tiempo_numero:.2f}s")
                fallidos += 1
                continue
        
        # Calcular tiempo total
        tiempo_total = time.time() - inicio_total
        
        # Resumen final
        print("\n" + "="*60)
        print("📊 RESUMEN DE ENVÍO")
        print("="*60)
        print(f"Total de números: {total_numeros}")
        print(f"✅ Exitosos: {exitosos}")
        print(f"❌ Fallidos: {fallidos}")
        print(f"📈 Tasa de éxito: {(exitosos/total_numeros*100):.1f}%")
        print(f"⏱️  Tiempo total: {tiempo_total:.2f}s ({tiempo_total/60:.2f} min)")
        print(f"⏱️  Tiempo promedio por mensaje: {tiempo_total/total_numeros:.2f}s")
        print("="*60)
        
        if exitosos == total_numeros:
            return "SUCCESS"
        elif exitosos > 0:
            return "PARTIAL_SUCCESS"
        else:
            return "ERROR"
    
    except Exception as e:
        print(f"\n❌ ERROR GENERAL: {e}")
        if driver:
            driver.save_screenshot(str(SCREENSHOTS_DIR / "error_general.png"))
        raise
    
    finally:
        if driver:
            print("\n=== CERRANDO NAVEGADOR ===")
            driver.quit()
            print("✓ Cerrado")

if __name__ == "__main__":
    print("="*60)
    print("WHATSAPP - PRUEBA DE ENVÍO DE MENSAJE")
    print("="*60)
    
    result = send_whatsapp_message()
    
    print(f"\n{'='*60}")
    print(f"RESULTADO: {result}")
    print(f"{'='*60}")
