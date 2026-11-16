$ErrorActionPreference = 'Stop'

$packageArgs = @{
  packageName = 'agencypixel-hunter'
  fileType    = 'exe'
  silentArgs  = '/VERYSILENT /SUPPRESSMSGBOXES /NORESTART'
}

# Standard inno uninstaller handler
$uninst = Join-Path $env:LOCALAPPDATA "Programs\AgencyPixel Hunter Pro\unins000.exe"
if (Test-Path $uninst) {
  Start-Process -FilePath $uninst -ArgumentList '/VERYSILENT /NORESTART' -Wait
}
