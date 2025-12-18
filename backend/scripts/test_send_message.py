"""
Script simple para probar envío de mensajes WhatsApp.
Usa input() para confirmar login manual.
"""

import time
import urllib.parse
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Configuración
SELENIUM_URL = "http://selenium:4444/wd/hub"
TEST_PHONE = "51969728039"  # Sin el +
TEST_MESSAGE = "Hola! Este es un mensaje de prueba automático desde el sistema de notificaciones de la Academia 🎓"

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
        driver.save_screenshot("./screenshots/qr_para_escanear.png")
        print("✓ Screenshot guardado: ./screenshots/qr_para_escanear.png")
        
        # 4. ESPERAR INPUT DEL USUARIO
        print("\n" + "="*60)
        print("📱 ESCANEA EL QR CON TU TELÉFONO")
        print("="*60)
        print("\nArchivo: ./screenshots/qr_para_escanear.png")
        print("\nCuando hayas escaneado el QR y veas tus chats...")
        
        respuesta = input("\n¿Ya te logueaste? (si/no): ").strip().lower()
        
        if respuesta != "si":
            print("\n❌ Cancelado por el usuario")
            return "CANCELLED"
        
        # 5. Construir URL con mensaje
        print("\n=== ENVIANDO MENSAJE ===")
        mensaje_encoded = urllib.parse.quote(TEST_MESSAGE)
        url = f"https://web.whatsapp.com/send?phone={TEST_PHONE}&text={mensaje_encoded}"
        
        print(f"✓ Navegando a: {url}")
        driver.get(url)
        
        # 6. Esperar a que cargue el chat
        print("✓ Esperando que cargue el chat...")
        time.sleep(15)  # Esperar más tiempo para carga completa
        driver.save_screenshot("./screenshots/01_chat_cargado.png")
        print("✓ Screenshot: 01_chat_cargado.png")
        
        # 7. Buscar el campo de texto con el selector correcto
        try:
            # Crear WebDriverWait
            wait = WebDriverWait(driver, 20)
            
            print("✓ Buscando campo de texto...")
            
            # Selector del campo de texto (contenteditable)
            campo_texto = wait.until(
                EC.presence_of_element_located((By.CSS_SELECTOR, 'div[contenteditable="true"][role="textbox"]'))
            )
            print("✓ Campo de texto encontrado!")
            driver.save_screenshot("./screenshots/02_campo_encontrado.png")
            
            # Click en el campo para asegurar foco
            campo_texto.click()
            time.sleep(1)
            
            # El mensaje ya debería estar en el campo (viene de la URL)
            time.sleep(2)
            driver.save_screenshot("./screenshots/03_antes_enviar.png")
            
            # 8. Buscar y hacer click en el botón de enviar
            print("✓ Buscando botón de enviar...")
            
            # Intentar varios selectores para el botón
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
                    print(f"✓ Botón encontrado con selector: {selector}")
                    driver.save_screenshot("./screenshots/04_boton_encontrado.png")
                    boton_encontrado = True
                    break
                except:
                    continue
            
            if not boton_encontrado:
                # Último intento: buscar por XPath
                try:
                    boton_enviar = wait.until(
                        EC.element_to_be_clickable((By.XPATH, '//button[@aria-label="Enviar"]'))
                    )
                    print("✓ Botón encontrado con XPath")
                    boton_encontrado = True
                except:
                    print("❌ No se pudo encontrar el botón de enviar")
                    driver.save_screenshot("./screenshots/04_boton_no_encontrado.png")
                    return "ERROR"
            
            # Click en el botón
            print("✓ Haciendo click en enviar...")
            boton_enviar.click()
            
            # Esperar confirmación
            time.sleep(5)
            driver.save_screenshot("./screenshots/05_mensaje_enviado.png")
            
            print("\n" + "="*60)
            print("✅ MENSAJE ENVIADO EXITOSAMENTE!")
            print("="*60)
            print(f"Destinatario: +{TEST_PHONE}")
            print(f"Mensaje: {TEST_MESSAGE}")
            print("\nScreenshots guardados:")
            print("  - 01_chat_cargado.png")
            print("  - 02_campo_encontrado.png")
            print("  - 03_antes_enviar.png")
            print("  - 04_boton_encontrado.png")
            print("  - 05_mensaje_enviado.png")
            
            return "SUCCESS"
            
        except Exception as e:
            print(f"\n❌ Error al enviar mensaje: {e}")
            driver.save_screenshot("./screenshots/error_envio.png")
            return "ERROR"
    
    except Exception as e:
        print(f"\n❌ ERROR GENERAL: {e}")
        if driver:
            driver.save_screenshot("./screenshots/error_general.png")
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
