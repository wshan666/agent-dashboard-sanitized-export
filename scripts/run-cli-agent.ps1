param(
  [Parameter(Mandatory = $true)]
  [string]$PromptB64,

  [Parameter(Mandatory = $true)]
  [string]$AgentCommand,

  [string[]]$Arguments = @(),

  [ValidateSet('Stdin', 'Argument', 'File')]
  [string]$InputMode = 'Stdin',

  [string]$PromptFlag = ''
)

$ErrorActionPreference = 'Stop'
[Console]::InputEncoding = [Text.Encoding]::UTF8
[Console]::OutputEncoding = [Text.Encoding]::UTF8
$OutputEncoding = [Text.Encoding]::UTF8

if ($PromptB64.StartsWith('@')) {
  $promptPath = $PromptB64.Substring(1)
  $promptText = Get-Content -LiteralPath $promptPath -Raw -Encoding UTF8
} else {
  $promptText = [Text.Encoding]::UTF8.GetString([Convert]::FromBase64String($PromptB64))
}

$resolved = Get-Command $AgentCommand -ErrorAction SilentlyContinue
if (-not $resolved) {
  throw "Agent command not found on PATH: $AgentCommand"
}

if ($InputMode -eq 'Stdin') {
  $promptText | & $AgentCommand @Arguments
  exit $LASTEXITCODE
}

if ($InputMode -eq 'Argument') {
  if ($PromptFlag) {
    & $AgentCommand @Arguments $PromptFlag $promptText
  } else {
    & $AgentCommand @Arguments $promptText
  }
  exit $LASTEXITCODE
}

$tempFile = Join-Path ([IO.Path]::GetTempPath()) ("dashboard-agent-prompt-" + [Guid]::NewGuid().ToString("N") + ".txt")
try {
  [IO.File]::WriteAllText($tempFile, $promptText, [Text.UTF8Encoding]::new($false))
  if ($PromptFlag) {
    & $AgentCommand @Arguments $PromptFlag $tempFile
  } else {
    & $AgentCommand @Arguments $tempFile
  }
  exit $LASTEXITCODE
} finally {
  Remove-Item -LiteralPath $tempFile -Force -ErrorAction SilentlyContinue
}
