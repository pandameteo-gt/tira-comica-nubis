# Voz de Nubis para "El abrigo de Nochebuena": Marta (Azure), tono +18 %, ritmo +2 %, igual que en los comics 1 y 2.
# La clave se lee de G:\GeoTIFF_IA\.env en esta misma PC; no se copia a ningún otro lado.
$ErrorActionPreference = 'Stop'
$here = $PSScriptRoot
$envFile = 'G:\GeoTIFF_IA\.env'
$out = Join-Path $here 'mp3'
New-Item -ItemType Directory -Force -Path $out | Out-Null
$log = Join-Path $here 'registro.txt'
"Inicio: $(Get-Date)" | Out-File $log -Encoding utf8
$cfg = @{}
Get-Content $envFile | ForEach-Object {
  if ($_ -match '^\s*(AZURE_SPEECH_KEY|AZURE_SPEECH_REGION)\s*=\s*(.+?)\s*$') { $cfg[$matches[1]] = $matches[2].Trim('"', "'") }
}
if (-not $cfg.AZURE_SPEECH_KEY -or -not $cfg.AZURE_SPEECH_REGION) { "No encontré la clave o la región en $envFile" | Out-File -Append $log -Encoding utf8; Write-Host 'No encontré la clave de Azure.'; Start-Sleep 8; exit 1 }
$region = $cfg.AZURE_SPEECH_REGION
$headers = @{ 'Ocp-Apim-Subscription-Key' = $cfg.AZURE_SPEECH_KEY }
$names = @{}
try {
  Invoke-RestMethod -Uri "https://$region.tts.speech.microsoft.com/cognitiveservices/voices/list" -Headers $headers | ForEach-Object { $_ } | ForEach-Object { $names[$_.ShortName] = $true }
} catch { "No pude leer la lista de voces: $($_.Exception.Message)" | Out-File -Append $log -Encoding utf8 }
$lines = Get-Content (Join-Path $here 'lineas_nubis_marta.json') -Raw -Encoding UTF8 | ConvertFrom-Json
$ok = 0; $fail = 0; $i = 0
foreach ($l in $lines) {
  $i++; Write-Host "[$i/$($lines.Count)] $($l.id)"
  $file = Join-Path $out ($l.id + '.mp3')
  if ((Test-Path $file) -and (Get-Item $file).Length -gt 500) { $ok++; continue }
  $voice = $l.voice
  if ($names.Count -gt 0 -and -not $names.ContainsKey($voice)) { "FALTA la voz $voice" | Out-File -Append $log -Encoding utf8; $fail++; continue }
  $intentos = @(" effect='$($l.effect)'", '')
  if (-not $l.effect) { $intentos = @('') }
  $bien = $false
  $intentos = @($intentos) + @($intentos[0]) * 5
  $vuelta = 0
  foreach ($ef in $intentos) {
    if ($vuelta -gt 0) { Start-Sleep -Seconds (4 * $vuelta) }; $vuelta++
    $ssml = "<speak version='1.0' xmlns='http://www.w3.org/2001/10/synthesis' xml:lang='es-MX'><voice name='$voice'$ef>$($l.inner)</voice></speak>"
    $h = $headers.Clone(); $h['X-Microsoft-OutputFormat'] = 'audio-24khz-48kbitrate-mono-mp3'; $h['User-Agent'] = 'nubis-radionovela'
    try {
      Invoke-WebRequest -Uri "https://$region.tts.speech.microsoft.com/cognitiveservices/v1" -Method Post -Headers $h -ContentType 'application/ssml+xml; charset=utf-8' -Body ([Text.Encoding]::UTF8.GetBytes($ssml)) -OutFile $file -UseBasicParsing
      "OK   $($l.id)  $voice$ef" | Out-File -Append $log -Encoding utf8; $bien = $true; break
    } catch { "ERROR $($l.id)  $voice$ef  $($_.Exception.Message)" | Out-File -Append $log -Encoding utf8 }
  }
  if ($bien) { $ok++ } else { $fail++ }
  Start-Sleep -Milliseconds 1200
}
"Listo: $ok bien, $fail con error. $(Get-Date)" | Out-File -Append $log -Encoding utf8
Write-Host "Listo: $ok voces, $fail con error. Ya podés cerrar esta ventana."
Start-Sleep -Seconds 10
