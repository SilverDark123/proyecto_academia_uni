# 📱 Sistema de Notificaciones WhatsApp con Selenium

Sistema completo para enviar notificaciones automáticas vía WhatsApp Web usando Selenium headless.

## 📋 Contenido

```
notificaciones/
├── docker-compose.yml              # Selenium standalone (obligatorio)
├── requirements.txt                # Dependencias Python
├── run_whatsapp_test.ps1          # Script de ejecución Windows
├── run_whatsapp_test.sh           # Script de ejecución Linux/Mac
├── scripts/
│   ├── test_send_message.py       # Script principal de envío
│   ├── test_whatsapp_simple.py    # Script simplificado
│   └── whatsapp_login_interactive.py  # Script de login
├── whatsapp_profile/              # Perfil de Chrome (se genera auto)
└── screenshots/                   # Screenshots del proceso
```

## 🚀 Instalación

### 1. Instalar Dependencias Python

```bash
pip install -r requirements.txt
```

### 2. Iniciar Selenium (Docker)

```bash
docker-compose up -d
```

Esto levanta Selenium en `http://localhost:4444`

## 🎯 Uso

### Probar Envío de Mensaje

**Windows:**
```powershell
.\run_whatsapp_test.ps1
```

**Linux/Mac:**
```bash
./run_whatsapp_test.sh
```

### Flujo:
1. Script abre WhatsApp Web
2. Genera QR en `screenshots/qr_para_escanear.png`
3. Escaneas el QR con tu teléfono
4. Escribes "si" cuando estés logueado
5. Envía mensaje de prueba automáticamente

## 📝 Configuración

### Variables de Entorno

En tu backend, configura:

```python
SELENIUM_URL = "http://localhost:4444/wd/hub"  # Local
# O
SELENIUM_URL = "http://tu-vps-ip:4444/wd/hub"  # Producción
```

### Números de Prueba

Edita en `scripts/test_send_message.py`:

```python
TEST_PHONE = "51969728039"  # Sin el +
TEST_MESSAGE = "Tu mensaje aquí"
```

## 🔧 Integración con Backend

### Crear Servicio de Notificaciones

```python
# backend/services/whatsapp_service.py

from scripts.test_send_message import send_whatsapp_message

def enviar_notificacion_falta(estudiante):
    phone = estudiante.parent_phone
    message = f"Hola {estudiante.parent_name}, su hijo {estudiante.first_name} tiene 3 faltas."
    # Usar lógica de test_send_message.py
    pass

def enviar_notificacion_deuda(estudiante, monto):
    phone = estudiante.parent_phone
    message = f"Recordatorio: Tiene una deuda pendiente de S/{monto}"
    # Usar lógica de test_send_message.py
    pass
```

## 🐳 Deploy

### Opción 1: Backend sin Docker + Selenium en VPS

**Backend (Render/Railway):**
- Sin Docker
- Python nativo
- Variables: `SELENIUM_URL=http://vps-ip:4444/wd/hub`

**Selenium (VPS):**
```bash
# En VPS
docker-compose up -d
```

### Opción 2: Todo Local

```bash
# Terminal 1: Selenium
docker-compose up

# Terminal 2: Backend
cd ../backend
uvicorn main:app --reload
```

## 📸 Screenshots

El sistema genera 5 screenshots en cada envío:
- `01_chat_cargado.png` - Chat cargado
- `02_campo_encontrado.png` - Campo de texto detectado
- `03_antes_enviar.png` - Antes de enviar
- `04_boton_encontrado.png` - Botón de enviar detectado
- `05_mensaje_enviado.png` - Confirmación de envío

## ⚙️ Características

- ✅ Selenium headless (sin interfaz gráfica)
- ✅ User-Agent Chrome 131 (evita detección)
- ✅ Screenshots automáticos en cada paso
- ✅ Múltiples selectores CSS (5 fallbacks)
- ✅ Manejo de errores robusto
- ✅ Perfil de Chrome persistente (opcional)

## 🔒 Seguridad

- No subir `whatsapp_profile/` a Git (contiene sesión)
- No subir `screenshots/` a Git (pueden tener info sensible)
- Usar variables de entorno para configuración

## 📚 Documentación Adicional

- [Selenium Python Docs](https://selenium-python.readthedocs.io/)
- [WhatsApp Web API](https://github.com/pedroslopez/whatsapp-web.js)
- [Docker Selenium](https://github.com/SeleniumHQ/docker-selenium)

## 🐛 Troubleshooting

### Error: "wait is not defined"
- Ya corregido en versión actual
- Actualiza `test_send_message.py`

### Error: "WhatsApp funciona con Safari 15+"
- User-Agent actualizado a Chrome 131
- Ya corregido en versión actual

### Selenium no conecta
- Verifica que Docker esté corriendo: `docker ps`
- Verifica puerto: `http://localhost:4444`

### Perfil no persiste
- Verifica volumen en `docker-compose.yml`
- Carpeta `whatsapp_profile/` debe tener permisos

## 📞 Soporte

Para problemas o dudas, revisar los screenshots generados en `screenshots/` para debugging.
