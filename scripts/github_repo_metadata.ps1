param(
  [string]$Owner = "adndaaryadi",
  [string]$Repo = "tempo-sentiment-lab",
  [string]$Description = "Rekonstruksi pipeline analisis sentimen Instagram Tempo dari artefak skripsi Adinda Salsa, lengkap dengan site visual, test, dan CI.",
  [string]$Homepage = "https://adndaaryadi.github.io/tempo-sentiment-lab/",
  [switch]$DryRun
)

$topics = @(
  "sentiment-analysis",
  "naive-bayes",
  "instagram-data",
  "tempo",
  "python",
  "digital-methods",
  "research-tooling"
)

$token = if ($env:GITHUB_TOKEN) { $env:GITHUB_TOKEN } else { $null }
if (-not $token -and -not $DryRun) {
  throw "Set env GITHUB_TOKEN dulu sebelum eksekusi tanpa -DryRun."
}

function Get-StatusCode {
  param([System.Management.Automation.ErrorRecord]$ErrorRecord)

  $statusCode = $null

  if ($ErrorRecord.Exception -and $ErrorRecord.Exception.Response -and $ErrorRecord.Exception.Response.StatusCode) {
    $statusCode = $ErrorRecord.Exception.Response.StatusCode
  }

  if ($null -eq $statusCode) {
    return $null
  }

  return [int]$statusCode
}

$headers = @{
  Accept = "application/vnd.github+json"
  "X-GitHub-Api-Version" = "2022-11-28"
}

if ($token) {
  $headers.Authorization = "Bearer $token"
}

$baseUrl = "https://api.github.com/repos/$Owner/$Repo"
$createUrl = "https://api.github.com/user/repos"

$payload = @{
  name = $Repo
  description = $Description
  homepage = $Homepage
  has_issues = $true
  has_projects = $true
  has_wiki = $false
} | ConvertTo-Json

$createPayload = @{
  name = $Repo
  description = $Description
  homepage = $Homepage
  private = $false
  has_issues = $true
  has_projects = $true
  has_wiki = $false
  auto_init = $false
} | ConvertTo-Json

$topicsPayload = @{ names = $topics } | ConvertTo-Json

if ($DryRun) {
  Write-Output "GET $baseUrl"
  Write-Output "POST $createUrl (kalau status 404)"
  Write-Output $createPayload
  Write-Output "PATCH $baseUrl"
  Write-Output $payload
  Write-Output "PUT $baseUrl/topics"
  Write-Output $topicsPayload
  exit 0
}

$created = $false

try {
  Invoke-RestMethod -Method Get -Uri $baseUrl -Headers $headers | Out-Null
}
catch {
  $statusCode = Get-StatusCode $_
  if ($statusCode -ne 404) {
    throw
  }

  Invoke-RestMethod -Method Post -Uri $createUrl -Headers $headers -Body $createPayload -ContentType "application/json" | Out-Null
  $created = $true
}

Invoke-RestMethod -Method Patch -Uri $baseUrl -Headers $headers -Body $payload -ContentType "application/json" | Out-Null
Invoke-RestMethod -Method Put -Uri "$baseUrl/topics" -Headers $headers -Body $topicsPayload -ContentType "application/json" | Out-Null

if ($created) {
  Write-Output "Repo $Owner/$Repo berhasil dibuat lalu metadatanya diupdate."
}
else {
  Write-Output "Metadata repo $Owner/$Repo berhasil diupdate."
}
