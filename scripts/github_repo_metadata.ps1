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

$headers = @{
  Accept = "application/vnd.github+json"
  "X-GitHub-Api-Version" = "2022-11-28"
}

if ($token) {
  $headers.Authorization = "Bearer $token"
}

$baseUrl = "https://api.github.com/repos/$Owner/$Repo"
$payload = @{
  name = $Repo
  description = $Description
  homepage = $Homepage
  has_issues = $true
  has_projects = $true
  has_wiki = $false
} | ConvertTo-Json

$topicsPayload = @{ names = $topics } | ConvertTo-Json

if ($DryRun) {
  Write-Output "PATCH $baseUrl"
  Write-Output $payload
  Write-Output "PUT $baseUrl/topics"
  Write-Output $topicsPayload
  exit 0
}

Invoke-RestMethod -Method Patch -Uri $baseUrl -Headers $headers -Body $payload -ContentType "application/json" | Out-Null
Invoke-RestMethod -Method Put -Uri "$baseUrl/topics" -Headers $headers -Body $topicsPayload -ContentType "application/json" | Out-Null
Write-Output "Metadata repo $Owner/$Repo berhasil diupdate."
