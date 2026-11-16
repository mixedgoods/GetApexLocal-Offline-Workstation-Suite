$ErrorActionPreference = 'Stop'

$toolsDir   = "$(Split-Path -parent $MyInvocation.MyCommand.Definition)"
$packageArgs = @{
  packageName   = 'showbuilder-pro'
  unzipLocation = $toolsDir
  fileType      = 'exe'
  url64         = 'https://getapexlocal.com/downloads/ShowBuilder-Pro-Setup-1.0.0-x64.exe'
  checksum64    = '810e9e63b5de18740989d4e37fac855ec2c211051953e22b10e8abbbb8db458c'
  checksumType64= 'sha256'
  silentArgs    = '/VERYSILENT /SUPPRESSMSGBOXES /NORESTART /SP-'
  validExitCodes= @(0)
}

Install-ChocolateyPackage @packageArgs
