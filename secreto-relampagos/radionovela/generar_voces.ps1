# Genera las voces de la radionovela "Nubis y el secreto de los relámpagos" con Azure Speech.
# La clave se lee de G:\GeoTIFF_IA\.env en esta misma PC; no se copia a ningún otro lado.
$ErrorActionPreference = 'Stop'
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$envFile = 'G:\GeoTIFF_IA\.env'
$out = Join-Path $here '..\audio\l'
New-Item -ItemType Directory -Force -Path $out | Out-Null
$log = Join-Path $here 'registro.txt'
"Inicio: $(Get-Date)" | Out-File $log -Encoding utf8

$cfg = @{}
Get-Content $envFile | ForEach-Object {
  if ($_ -match '^\s*(AZURE_SPEECH_KEY|AZURE_SPEECH_REGION)\s*=\s*(.+?)\s*$') { $cfg[$matches[1]] = $matches[2].Trim('"', "'") }
}
if (-not $cfg.AZURE_SPEECH_KEY -or -not $cfg.AZURE_SPEECH_REGION) { "No encontré la clave o la región en $envFile" | Tee-Object -Append $log; exit 1 }
$key = $cfg.AZURE_SPEECH_KEY; $region = $cfg.AZURE_SPEECH_REGION
$headers = @{ 'Ocp-Apim-Subscription-Key' = $key }

# voces disponibles en esta cuenta, para usar la de respaldo si falta alguna
$names = @{}
try {
  $voices = Invoke-RestMethod -Uri "https://$region.tts.speech.microsoft.com/cognitiveservices/voices/list" -Headers $headers
  $voices | ForEach-Object { $names[$_.ShortName] = $true }
  "Voces disponibles: $($names.Count)" | Out-File -Append $log -Encoding utf8
} catch { "No pude leer la lista de voces: $($_.Exception.Message)" | Out-File -Append $log -Encoding utf8 }

$lines = Get-Content (Join-Path $here 'lineas.json') -Raw -Encoding UTF8 | ConvertFrom-Json
$ok = 0; $fail = 0
foreach ($l in $lines) {
  $file = Join-Path $out ($l.id + '.mp3')
  if (Test-Path $file) { $ok++; continue }
  $voice = $l.voice
  if ($names.Count -gt 0 -and -not $names.ContainsKey($voice)) { $voice = $l.fallback }
  $ssml = "<speak version='1.0' xmlns='http://www.w3.org/2001/10/synthesis' xml:lang='es-MX'><voice name='$voice'>$($l.inner)</voice></speak>"
  $h = $headers.Clone()
  $h['X-Microsoft-OutputFormat'] = 'audio-24khz-48kbitrate-mono-mp3'
  $h['User-Agent'] = 'nubis-radionovela'
  try {
    Invoke-WebRequest -Uri "https://$region.tts.speech.microsoft.com/cognitiveservices/v1" -Method Post -Headers $h `
      -ContentType 'application/ssml+xml; charset=utf-8' -Body ([System.Text.Encoding]::UTF8.GetBytes($ssml)) -OutFile $file -UseBasicParsing
    "OK   $($l.id)  $voice" | Out-File -Append $log -Encoding utf8; $ok++
  } catch {
    if (Test-Path $file) { Remove-Item $file }
    "ERROR $($l.id)  $voice  $($_.Exception.Message)" | Out-File -Append $log -Encoding utf8; $fail++
  }
  Start-Sleep -Milliseconds 250
}
"Listo: $ok bien, $fail con error. $(Get-Date)" | Tee-Object -Append $log
if ($fail -eq 0) {
  Set-Content -Path (Join-Path $here '..\voz.js') -Value 'window.VOZ_LISTA=true;' -Encoding ascii
  "Activé las voces en voz.js" | Tee-Object -Append $log
} else { "Faltan voces: no activé voz.js. Volvé a ejecutar este archivo para completar solo las que faltan." | Tee-Object -Append $log }
Write-Host ""
Write-Host "Voces generadas en $out. Ya podés cerrar esta ventana."
Start-Sleep -Seconds 8
