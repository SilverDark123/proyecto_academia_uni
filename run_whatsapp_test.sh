#!/bin/bash
# Script para ejecutar test de WhatsApp y mostrar resultados

echo "============================================================"
echo "EJECUTANDO TEST DE WHATSAPP"
echo "============================================================"

# Ejecutar el script de Python
docker exec -it academia_backend python /app/scripts/test_send_message.py

# Verificar si se ejecutó correctamente
if [ $? -eq 0 ]; then
    echo ""
    echo "============================================================"
    echo "✅ SCRIPT EJECUTADO EXITOSAMENTE"
    echo "============================================================"
    echo ""
    echo "📸 Screenshots guardados en: ./screenshots/"
    echo ""
    echo "Archivos generados:"
    ls -lh ./screenshots/*.png 2>/dev/null | tail -6
    echo ""
    echo "Para ver los screenshots, abre la carpeta: screenshots/"
else
    echo ""
    echo "============================================================"
    echo "❌ ERROR EN LA EJECUCIÓN"
    echo "============================================================"
fi
