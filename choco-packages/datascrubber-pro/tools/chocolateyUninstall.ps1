$ErrorActionPreference = 'Stop'

$packageArgs = @{
  packageName = 'datascrubber-pro'
  fileType    = 'exe'
  silentArgs  = '/VERYSILENT /SUPPRESSMSGBOXES /NORESTART'
}

# Standard inno uninstaller handler
$uninst = Join-Path $env:LOCALAPPDATA "Programs\DataScrubber Pro\unins000.exe"
if (Test-Path $uninst) {
  Start-Process -FilePath $uninst -ArgumentList '/VERYSILENT /NORESTART' -Wait
}
