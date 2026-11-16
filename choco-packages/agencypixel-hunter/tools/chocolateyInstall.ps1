$ErrorActionPreference = 'Stop'

$toolsDir   = "$(Split-Path -parent $MyInvocation.MyCommand.Definition)"
$packageArgs = @{
  packageName   = 'agencypixel-hunter'
  unzipLocation = $toolsDir
  fileType      = 'exe'
  url64         = 'https://getapexlocal.com/downloads/AgencyPixel-Hunter-Pro-Setup-2.4.0.exe'
  checksum64    = '9f461399f52650d24318c06b1a0d1d9e969e0a7308cce1fe65f176fa48111a01'
  checksumType64= 'sha256'
  silentArgs    = '/VERYSILENT /SUPPRESSMSGBOXES /NORESTART /SP-'
  validExitCodes= @(0)
}

Install-ChocolateyPackage @packageArgs
