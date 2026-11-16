$ErrorActionPreference = 'Stop'

$toolsDir   = "$(Split-Path -parent $MyInvocation.MyCommand.Definition)"
$packageArgs = @{
  packageName   = 'clipbounty-studio'
  unzipLocation = $toolsDir
  fileType      = 'exe'
  url64         = 'https://getapexlocal.com/downloads/ClipBounty-Pro-Setup-1.0.0-x64.exe'
  checksum64    = '042ea67c050a5b2491e0d5500c00b3131b2a8a856af7ae01f34232852a65ae8c'
  checksumType64= 'sha256'
  silentArgs    = '/VERYSILENT /SUPPRESSMSGBOXES /NORESTART /SP-'
  validExitCodes= @(0)
}

Install-ChocolateyPackage @packageArgs
