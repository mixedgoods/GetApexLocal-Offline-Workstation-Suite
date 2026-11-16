$ErrorActionPreference = 'Stop'

$toolsDir   = "$(Split-Path -parent $MyInvocation.MyCommand.Definition)"
$packageArgs = @{
  packageName   = 'palletprofit-pro'
  unzipLocation = $toolsDir
  fileType      = 'exe'
  url64         = 'https://getapexlocal.com/downloads/PalletProfit-Pro-Setup-1.1.1-x64.exe'
  checksum64    = '632af8a31461b7d116fb4b6b649bb9ce08badd53f3171bf1d9c3d24efd80e501'
  checksumType64= 'sha256'
  silentArgs    = '/VERYSILENT /SUPPRESSMSGBOXES /NORESTART /SP-'
  validExitCodes= @(0)
}

Install-ChocolateyPackage @packageArgs
