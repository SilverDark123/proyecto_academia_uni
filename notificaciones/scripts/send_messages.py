"""
Script principal para enviar mensajes de WhatsApp
"""
import sys
sys.path.insert(0, '..')

from core.driver import setup_driver
from core.session import wait_for_login
from core.sender import send_messages

def main():
    """Función principal"""
    # Mensajes de prueba
    messages = [
        {"phone": "51969728039", "message": "Mensaje de prueba 1"},
        {"phone": "51970253943", "message": "Mensaje de prueba 2"},
        {"phone": "51984618002", "message": "Mensaje de prueba 3"},
        {"phone": "51949850422", "message": "Mensaje de prueba 4"}
    ]
    
    driver = None
    try:
        print("="*60)
        print("WHATSAPP - ENVÍO DE MENSAJES")
        print("="*60)
        
        # Setup
        print("\n=== CONFIGURANDO CHROME ===")
        driver = setup_driver()
        print("✓ Conectado a Selenium")
        
        # Login
        print("\n=== VERIFICANDO SESIÓN ===")
        if not wait_for_login(driver):
            print("❌ Login cancelado")
            return
        
        # Enviar mensajes
        results = send_messages(driver, messages)
        
        print(f"\n{'='*60}")
        print("RESULTADO: SUCCESS")
        print(f"{'='*60}")
        
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
    finally:
        if driver:
            driver.quit()
            print("\n✓ Navegador cerrado")

if __name__ == "__main__":
    main()
