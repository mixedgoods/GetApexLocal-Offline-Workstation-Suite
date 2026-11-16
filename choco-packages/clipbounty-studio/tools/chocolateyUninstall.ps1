$ErrorActionPreference = 'Stop'

$packageArgs = @{
  packageName = 'clipbounty-studio'
  fileType    = 'exe'
  silentArgs  = '/VERYSILENT /SUPPRESSMSGBOXES /NORESTART'
}

# Standard inno uninstaller handler
$uninst = Join-Path $env:LOCALAPPDATA "Programs\ClipBounty Studio\unins000.exe"
if (Test-Path $uninst) {
  Start-Process -FilePath $uninst -ArgumentList '/VERYSILENT /NORESTART' -Wait
}
