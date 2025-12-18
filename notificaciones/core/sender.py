"""
Envío de mensajes de WhatsApp
"""
import time
import urllib.parse
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from config.settings import CHAT_LOAD_TIMEOUT, ELEMENT_WAIT_TIMEOUT, DELAY_BETWEEN_MESSAGES
from utils.screenshots import save_error_screenshot

def send_message(driver, phone: str, message: str) -> dict:
    """
    Envía un mensaje a un número de WhatsApp
    
    Args:
        driver: WebDriver de Selenium
        phone: Número de teléfono (sin +)
        message: Mensaje a enviar
    
    Returns:
        dict: {"phone": str, "status": str, "message": str, "time": float}
    """
    inicio = time.time()
    
    try:
        # Construir URL
        mensaje_encoded = urllib.parse.quote(message)
        url = f"https://web.whatsapp.com/send?phone={phone}&text={mensaje_encoded}"
        
        # Navegar
        driver.get(url)
        time.sleep(CHAT_LOAD_TIMEOUT)
        
        # Buscar campo de texto
        wait = WebDriverWait(driver, ELEMENT_WAIT_TIMEOUT)
        campo_texto = wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, 'div[contenteditable="true"][role="textbox"]'))
        )
        campo_texto.click()
        time.sleep(2)
        
        # Buscar botón de enviar
        selectores = [
            'button[aria-label="Enviar"]',
            'button[data-tab="11"]',
            'span[data-icon="send"]'
        ]
        
        boton_enviar = None
        for selector in selectores:
            try:
                boton_enviar = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, selector)))
                break
            except:
                continue
        
        if not boton_enviar:
            raise Exception("No se encontró botón de enviar")
        
        # Enviar
        boton_enviar.click()
        time.sleep(5)
        
        tiempo = time.time() - inicio
        return {
            "phone": phone,
            "status": "success",
            "message": "Mensaje enviado",
            "time": round(tiempo, 2)
        }
        
    except Exception as e:
        tiempo = time.time() - inicio
        save_error_screenshot(driver, phone, str(e))
        return {
            "phone": phone,
            "status": "error",
            "message": str(e),
            "time": round(tiempo, 2)
        }

def send_messages(driver, messages: list[dict]) -> list[dict]:
    """
    Envía múltiples mensajes
    
    Args:
        messages: [{"phone": str, "message": str}, ...]
    
    Returns:
        list[dict]: Resultados de cada envío
    """
    results = []
    total = len(messages)
    
    print(f"\n{'='*60}")
    print(f"📤 INICIANDO ENVÍO A {total} NÚMEROS")
    print(f"{'='*60}")
    
    inicio_total = time.time()
    
    for idx, msg in enumerate(messages, 1):
        print(f"\n{'='*60}")
        print(f"📱 NÚMERO {idx}/{total}: +{msg['phone']}")
        print(f"{'='*60}")
        
        result = send_message(driver, msg["phone"], msg["message"])
        results.append(result)
        
        if result["status"] == "success":
            print(f"✅ Enviado en {result['time']}s")
        else:
            print(f"❌ Error: {result['message']} ({result['time']}s)")
        
        # Delay entre mensajes
        if idx < total:
            print(f"⏳ Esperando {DELAY_BETWEEN_MESSAGES}s...")
            time.sleep(DELAY_BETWEEN_MESSAGES)
    
    # Resumen
    tiempo_total = time.time() - inicio_total
    exitosos = sum(1 for r in results if r["status"] == "success")
    
    print(f"\n{'='*60}")
    print("📊 RESUMEN")
    print(f"{'='*60}")
    print(f"Total: {total}")
    print(f"✅ Exitosos: {exitosos}")
    print(f"❌ Fallidos: {total - exitosos}")
    print(f"⏱️  Tiempo total: {tiempo_total:.2f}s ({tiempo_total/60:.2f} min)")
    print(f"{'='*60}")
    
    return results
