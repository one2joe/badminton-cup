$ErrorActionPreference = "Stop"
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$chrome = "C:\Program Files\Google\Chrome\Application\chrome.exe"
if (-not (Test-Path $chrome)) {
  throw "Google Chrome not found at $chrome"
}

$tmpProfile = Join-Path $env:TEMP ("chrome-poster-v2-" + [guid]::NewGuid().ToString("N"))
New-Item -ItemType Directory -Force -Path $tmpProfile | Out-Null

$htmlPath = (Join-Path $scriptDir "poster-v2.html") -replace '\\', '/'
$htmlUrl = "file:///$htmlPath"
$outPath = Join-Path (Split-Path -Parent $scriptDir) "โปสเตอร์ BNI Friendship Badminton Cup (2).png"

$argsList = @(
  "--headless=new",
  "--user-data-dir=`"$tmpProfile`"",
  "--no-first-run",
  "--no-default-browser-check",
  "--disable-gpu",
  "--hide-scrollbars",
  "--force-device-scale-factor=2",
  "--window-size=1200,1312",
  "--virtual-time-budget=8000",
  "--screenshot=`"$outPath`"",
  "`"$htmlUrl`""
)

try {
  $p = Start-Process -FilePath $chrome -ArgumentList $argsList -Wait -PassThru -NoNewWindow
  if ($p.ExitCode -ne 0 -or -not (Test-Path $outPath)) {
    throw "Chrome headless failed (ExitCode=$($p.ExitCode))"
  }
  $fi = Get-Item $outPath
  Write-Output "Rendered poster: $($fi.FullName) ($($fi.Length) bytes)"
} finally {
  Remove-Item -Recurse -Force $tmpProfile -ErrorAction SilentlyContinue
}
