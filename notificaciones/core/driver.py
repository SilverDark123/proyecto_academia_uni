"""
Configuración del driver de Selenium
"""
from selenium import webdriver
from config.settings import SELENIUM_URL, USER_AGENT

def setup_driver():
    """Configura y retorna driver de Selenium"""
    options = webdriver.ChromeOptions()
    
    # Headless
    options.add_argument('--headless=new')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument('--disable-gpu')
    options.add_argument('--window-size=1920,1080')
    
    # User-Agent
    options.add_argument(f'--user-agent={USER_AGENT}')
    
    # Anti-detección
    options.add_argument('--disable-blink-features=AutomationControlled')
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option('useAutomationExtension', False)
    options.add_argument('--disable-web-security')
    options.add_argument('--allow-running-insecure-content')
    
    # Preferencias
    prefs = {
        "profile.default_content_setting_values.notifications": 2,
        "profile.default_content_settings.popups": 0
    }
    options.add_experimental_option("prefs", prefs)
    
    driver = webdriver.Remote(command_executor=SELENIUM_URL, options=options)
    return driver
