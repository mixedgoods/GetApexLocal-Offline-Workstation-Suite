$ErrorActionPreference = 'Stop'

$packageArgs = @{
  packageName = 'showbuilder-pro'
  fileType    = 'exe'
  silentArgs  = '/VERYSILENT /SUPPRESSMSGBOXES /NORESTART'
}

# Standard inno uninstaller handler
$uninst = Join-Path $env:LOCALAPPDATA "Programs\ShowBuilder Pro\unins000.exe"
if (Test-Path $uninst) {
  Start-Process -FilePath $uninst -ArgumentList '/VERYSILENT /NORESTART' -Wait
}
