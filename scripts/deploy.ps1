# Cross-platform environment readiness check & 1-click skill deployment for all 17 AI Research Skills.
param(
  [ValidateSet("auto", "claude-code", "codex", "gemini", "antigravity", "cursor", "all")]
  [string]$Platform = "auto",
  [ValidateSet("user", "project", "local")]
  [string]$Scope = "user",
  [switch]$WithWorkstation,
  [switch]$DryRun,
  [string]$SourceRoot = ""
)

$ErrorActionPreference = "Stop"
$UserHome = if ($env:HOME) { $env:HOME } else { $HOME }
$AllPlatforms = @("claude-code", "codex", "gemini", "antigravity", "cursor")

function Get-PlatformDir {
  param([string]$Target)
  switch ($Target) {
    "claude-code" { return Join-Path $UserHome ".claude\skills" }
    "codex"       { return Join-Path $UserHome ".codex\skills" }
    "gemini"      { return Join-Path $UserHome ".gemini\skills" }
    "antigravity" { return Join-Path $UserHome ".agents\skills" }
    "cursor"      { return Join-Path $UserHome ".cursor\skills" }
  }
}

function Test-PlatformPresent {
  param([string]$Target)
  switch ($Target) {
    "claude-code" { return [bool](Get-Command claude -ErrorAction SilentlyContinue) -or (Test-Path (Join-Path $UserHome ".claude")) }
    "codex"       { return [bool](Get-Command codex -ErrorAction SilentlyContinue) -or (Test-Path (Join-Path $UserHome ".codex")) }
    "gemini"      { return [bool](Get-Command gemini -ErrorAction SilentlyContinue) -or (Test-Path (Join-Path $UserHome ".gemini")) }
    "antigravity" { return [bool](Get-Command agy -ErrorAction SilentlyContinue) -or (Test-Path (Join-Path $UserHome ".agents")) }
    "cursor"      { return [bool](Get-Command cursor -ErrorAction SilentlyContinue) -or (Test-Path (Join-Path $UserHome ".cursor")) }
  }
}

$RepoSpecs = @(
  @{
    Slug = "research-hub"
    Url = "https://github.com/WenyuChiou/research-hub.git"
    Branch = "master"
    Skills = @(
      "research-hub", "paper-summarize", "literature-triage-matrix", "notebooklm-brief-verifier",
      "zotero-library-curator", "gap-to-topic", "research-design-helper", "paper-memory-builder",
      "research-context-compressor", "research-project-orienter", "research-workflow-orchestrator",
      "research-hub-multi-ai"
    )
  },
  @{
    Slug = "academic-writing-skills"
    Url = "https://github.com/WenyuChiou/academic-writing-skills.git"
    Branch = "main"
    Skills = @("academic-writing-skills", "paper-review")
  },
  @{
    Slug = "zotero-skills"
    Url = "https://github.com/WenyuChiou/zotero-skills.git"
    Branch = "master"
    Skills = @("zotero-skills")
  },
  @{
    Slug = "codex-delegate"
    Url = "https://github.com/WenyuChiou/codex-delegate.git"
    Branch = "master"
    Skills = @("codex-delegate")
  },
  @{
    Slug = "antigravity-delegate"
    Url = "https://github.com/WenyuChiou/antigravity-delegate.git"
    Branch = "master"
    Skills = @("antigravity-delegate")
  }
)

Write-Output "[Environment Check]"
$GitCmd = Get-Command git -ErrorAction SilentlyContinue
if ($GitCmd) {
  Write-Output ("  git: OK (" + $GitCmd.Source + ")")
} else {
  Write-Output "  git: MISSING (needed to clone skills without -SourceRoot)"
}

$PyCmd = Get-Command python -ErrorAction SilentlyContinue
if (-not $PyCmd) { $PyCmd = Get-Command python3 -ErrorAction SilentlyContinue }
if ($PyCmd) {
  $PyVer = & $PyCmd.Source --version 2>&1
  Write-Output ("  python: OK (" + ($PyVer -join " ") + ")")
} else {
  Write-Output "  python: MISSING (optional unless installing research-hub workstation)"
}

$HubCmd = Get-Command research-hub -ErrorAction SilentlyContinue
if ($HubCmd) {
  Write-Output ("  research-hub: OK (" + $HubCmd.Source + ")")
} else {
  Write-Output "  research-hub: NOT INSTALLED (optional CLI & UI; install via 'pip install -U research-hub-pipeline')"
}

$Detected = @()
foreach ($p in $AllPlatforms) {
  if (Test-PlatformPresent $p) { $Detected += $p }
}
if ($Detected.Count -gt 0) {
  Write-Output ("  ai-hosts: " + ($Detected -join " "))
} else {
  Write-Output "  ai-hosts: none detected in PATH/HOME yet (auto mode defaults to codex + antigravity)"
}

if ($DryRun) {
  Write-Output "  zotero-api: [OPTIONAL] skipped probe in -DryRun (http://127.0.0.1:23119/api/)"
} else {
  $ZoteroOnline = $false
  try {
    $Client = New-Object System.Net.Sockets.TcpClient
    $Ar = $Client.BeginConnect("127.0.0.1", 23119, $null, $null)
    if ($Ar.AsyncWaitHandle.WaitOne(400, $false)) {
      $Client.EndConnect($Ar)
      $ZoteroOnline = $true
    }
    $Client.Close()
  } catch {
    $ZoteroOnline = $false
  }
  if ($ZoteroOnline) {
    Write-Output "  zotero-api: [OPTIONAL] OK (local API port :23119 listening)"
  } else {
    Write-Output "  zotero-api: [OPTIONAL] offline (enable Zotero 7 local API only if syncing Zotero)"
  }
}

$Targets = @()
if ($Platform -eq "all") {
  $Targets = $AllPlatforms
} elseif ($Platform -eq "auto") {
  $Targets = $Detected
  if ($Targets.Count -eq 0) { $Targets = @("codex", "antigravity") }
} else {
  $Targets = @($Platform)
}

Write-Output ("[Target Platforms] " + ($Targets -join " "))

$CopyTargets = @()
$InstallAllScript = Join-Path $PSScriptRoot "install-all.ps1"
foreach ($t in $Targets) {
  if ($t -eq "claude-code" -and [string]::IsNullOrEmpty($SourceRoot)) {
    if ($DryRun -or (Get-Command claude -ErrorAction SilentlyContinue)) {
      if ($DryRun) {
        Write-Output ("[Dry Run] & " + $InstallAllScript + " -Scope " + $Scope + " -DryRun")
        & $InstallAllScript -Scope $Scope -DryRun
      } else {
        & $InstallAllScript -Scope $Scope
        if ($LASTEXITCODE -ne 0) { throw "install-all.ps1 failed with exit code $LASTEXITCODE" }
      }
      continue
    }
  }
  $CopyTargets += $t
}

$TmpCloneRoot = ""
try {
  if ($CopyTargets.Count -gt 0) {
    if ($DryRun) {
      foreach ($t in $CopyTargets) {
        $DestRoot = Get-PlatformDir $t
        Write-Output ("[Dry Run] deploy 17 leaf skill folders -> " + $DestRoot + "\`"<skill>`"\")
        foreach ($spec in $RepoSpecs) {
          foreach ($sk in $spec.Skills) {
            if (-not [string]::IsNullOrEmpty($SourceRoot)) {
              Write-Output ("  copy " + (Join-Path $SourceRoot ($spec.Slug + "\skills\" + $sk)) + " -> " + (Join-Path $DestRoot $sk))
            } else {
              Write-Output ("  install " + $spec.Slug + " (" + $spec.Branch + ") skills/" + $sk + " -> " + (Join-Path $DestRoot $sk))
            }
          }
        }
      }
    } else {
      if (-not [string]::IsNullOrEmpty($SourceRoot)) {
        $SrcBase = $SourceRoot
      } else {
        if (-not $GitCmd) { throw "'git' is required to fetch skills when -SourceRoot is omitted." }
        $TmpCloneRoot = Join-Path ([System.IO.Path]::GetTempPath()) ("ars-deploy-" + [guid]::NewGuid().ToString("N"))
        New-Item -ItemType Directory -Force -Path $TmpCloneRoot | Out-Null
        $SrcBase = $TmpCloneRoot
        foreach ($spec in $RepoSpecs) {
          Write-Output ("[Fetching] " + $spec.Slug + " (" + $spec.Branch + ")...")
          & git clone --depth 1 --branch $spec.Branch $spec.Url (Join-Path $SrcBase $spec.Slug)
          if ($LASTEXITCODE -ne 0) { throw "git clone failed for $($spec.Slug)" }
        }
      }

      foreach ($t in $CopyTargets) {
        $DestRoot = Get-PlatformDir $t
        New-Item -ItemType Directory -Force -Path $DestRoot | Out-Null
        $Count = 0
        foreach ($spec in $RepoSpecs) {
          foreach ($sk in $spec.Skills) {
            $SkillSrc = Join-Path $SrcBase (Join-Path $spec.Slug (Join-Path "skills" $sk))
            $SkillMd = Join-Path $SkillSrc "SKILL.md"
            if (-not (Test-Path $SkillMd)) {
              throw "missing SKILL.md at $SkillSrc"
            }
            $SkillDst = Join-Path $DestRoot $sk
            if (Test-Path $SkillDst) {
              Remove-Item -Recurse -Force $SkillDst
            }
            Copy-Item -Recurse -Force $SkillSrc $SkillDst
            $Count += 1
          }
        }
        Write-Output ("[Deployed] " + $Count + " skills -> " + $DestRoot)
      }
    }
  }

  if ($WithWorkstation) {
    if ($DryRun) {
      Write-Output "[Dry Run] python -m pip install -U research-hub-pipeline"
      Write-Output "[Dry Run] research-hub setup"
      Write-Output "[Dry Run] research-hub doctor"
    } else {
      if (-not $PyCmd) { throw "python is required for -WithWorkstation." }
      & $PyCmd.Source -m pip install -U research-hub-pipeline
      if ($LASTEXITCODE -ne 0) { throw "pip install failed with exit code $LASTEXITCODE" }
      & research-hub doctor
      if ($LASTEXITCODE -ne 0) { throw "research-hub doctor failed with exit code $LASTEXITCODE" }
    }
  }

  if (-not $DryRun) {
    Write-Output ("Done. Deployment complete for: " + ($Targets -join " "))
  }
} finally {
  if (-not [string]::IsNullOrEmpty($TmpCloneRoot) -and (Test-Path $TmpCloneRoot)) {
    Remove-Item -Recurse -Force $TmpCloneRoot
  }
}
