# 📱 Sistema de Notificaciones WhatsApp

Sistema modular para enviar notificaciones vía WhatsApp Web usando Selenium headless.

## 📁 Estructura

```
notificaciones/
├── config/
│   └── settings.py              # Configuración
├── core/
│   ├── driver.py                # Setup Selenium
│   ├── session.py               # Login
│   └── sender.py                # Envío
├── utils/
│   └── screenshots.py           # Capturas
├── scripts/
│   └── send_messages.py         # Script principal
└── screenshots/
    ├── errors/
    └── qr/
```

## 🚀 Uso

```bash
docker-compose up -d
cd scripts
python send_messages.py
```

## 📋 Código

```python
from core.driver import setup_driver
from core.session import wait_for_login
from core.sender import send_messages

driver = setup_driver()
wait_for_login(driver)

messages = [
    {"phone": "519...", "message": "Texto 1"},
    {"phone": "519...", "message": "Texto 2"}
]

results = send_messages(driver, messages)
```

## 🔧 Funciones

- `setup_driver()` - Configura Selenium
- `wait_for_login(driver)` - Maneja login
- `send_message(driver, phone, message)` - Envía un mensaje
- `send_messages(driver, messages)` - Envía múltiples

## 📊 Respuesta

```python
{
    "phone": "519...",
    "status": "success" | "error",
    "message": "...",
    "time": 23.45
}
```
