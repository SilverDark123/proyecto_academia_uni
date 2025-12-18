# Script PowerShell para ejecutar test de WhatsApp y mostrar resultados

Write-Host "============================================================" -ForegroundColor Cyan
Write-Host "EJECUTANDO TEST DE WHATSAPP" -ForegroundColor Cyan
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host ""

# Ejecutar el script de Python
docker exec -it academia_backend python /app/scripts/test_send_message.py

# Verificar resultado
if ($LASTEXITCODE -eq 0) {
    Write-Host ""
    Write-Host "============================================================" -ForegroundColor Green
    Write-Host "EJECUCION COMPLETADA" -ForegroundColor Green
    Write-Host "============================================================" -ForegroundColor Green
    Write-Host ""
    Write-Host "Screenshots guardados en: .\screenshots\" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "Archivos generados:" -ForegroundColor Yellow
    Get-ChildItem .\screenshots\*.png | Sort-Object LastWriteTime -Descending | Select-Object -First 6 | Format-Table Name, Length, LastWriteTime -AutoSize
    Write-Host ""
    Write-Host "Abriendo carpeta de screenshots..." -ForegroundColor Cyan
    Start-Process explorer.exe "screenshots"
} else {
    Write-Host ""
    Write-Host "============================================================" -ForegroundColor Red
    Write-Host "ERROR EN LA EJECUCION" -ForegroundColor Red
    Write-Host "============================================================" -ForegroundColor Red
}
