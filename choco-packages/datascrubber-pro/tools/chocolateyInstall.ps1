$ErrorActionPreference = 'Stop'

$toolsDir   = "$(Split-Path -parent $MyInvocation.MyCommand.Definition)"
$packageArgs = @{
  packageName   = 'datascrubber-pro'
  unzipLocation = $toolsDir
  fileType      = 'exe'
  url64         = 'https://getapexlocal.com/downloads/DataScrubber-Pro-Setup-1.0.0-x64.exe'
  checksum64    = '458053a109503a5f0ecd148eeaa785c910928967b24023eb7e5fa733fea8328a'
  checksumType64= 'sha256'
  silentArgs    = '/VERYSILENT /SUPPRESSMSGBOXES /NORESTART /SP-'
  validExitCodes= @(0)
}

Install-ChocolateyPackage @packageArgs
