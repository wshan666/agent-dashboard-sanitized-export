try {
    $baseUrl = if ($env:AGENT_DASHBOARD_URL) { $env:AGENT_DASHBOARD_URL.TrimEnd('/') } else { 'http://127.0.0.1:3456' }
    $r = Invoke-WebRequest -Uri "$baseUrl/api/agents" -UseBasicParsing -TimeoutSec 5
    $data = $r.Content | ConvertFrom-Json
    # Count agents
    $total = 0
    foreach ($prop in $data.PSObject.Properties) {
        if ($prop.Name -ne '_hosts') {
            $total += $prop.Value.Count
        }
    }
    Write-Output "Total agents: $total"
    $data._hosts | ConvertTo-Json -Depth 2
} catch {
    Write-Output "Error: $($_.Exception.Message)"
}
