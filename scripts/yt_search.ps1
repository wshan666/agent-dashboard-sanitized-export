$ErrorActionPreference = 'Stop'
$q = $args[0]
$out = $args[1]
try {
    $ytDlp = if ($env:YT_DLP_BIN) { $env:YT_DLP_BIN } else { 'yt-dlp' }
    $p = Start-Process -FilePath $ytDlp -ArgumentList "--flat-playlist","--dump-json",("ytsearch5:" + $q) -WindowStyle Hidden -Wait -PassThru -RedirectStandardOutput $out -RedirectStandardError "$out.err"
    exit 0
} catch {
    $env:ERROR = $_.Exception.Message
    exit 1
}
