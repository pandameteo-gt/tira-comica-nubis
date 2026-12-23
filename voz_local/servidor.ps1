$py = 'G:\Nubis_Voz\venv\Scripts\python.exe'
if (-not (Test-Path $py)) { $py = 'python' }
& $py "$PSScriptRoot\servidor_sugerencias.py"
Read-Host 'El servidor se detuvo. Presioná Enter para cerrar'
