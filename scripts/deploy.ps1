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

function Get-ScopeBaseDir {
  if ($Scope -eq "user") { return $UserHome }
  $Loc = (Get-Location).ProviderPath
  $OsCwd = [System.Environment]::CurrentDirectory
  if (-not [string]::IsNullOrEmpty($OsCwd) -and $OsCwd -ne $Loc -and $OsCwd.IndexOfAny([char[]]@('[', ']')) -ge 0) {
    $Wp = New-Object System.Management.Automation.WildcardPattern($OsCwd, [System.Management.Automation.WildcardOptions]::IgnoreCase)
    if ($Loc -eq $PSHOME -or $Wp.IsMatch($Loc)) {
      return $OsCwd
    }
  }
  return $Loc
}

function Ensure-DirLiteral {
  param([string]$Path)
  [System.IO.Directory]::CreateDirectory($Path) | Out-Null
}

function Get-PlatformDir {
  param([string]$Target)
  $Base = Get-ScopeBaseDir
  switch ($Target) {
    "claude-code" { return [System.IO.Path]::Combine($Base, ".claude", "skills") }
    "codex"       { return [System.IO.Path]::Combine($Base, ".codex", "skills") }
    "gemini"      { return [System.IO.Path]::Combine($Base, ".gemini", "skills") }
    "antigravity" { return [System.IO.Path]::Combine($Base, ".agents", "skills") }
    "cursor"      { return [System.IO.Path]::Combine($Base, ".cursor", "skills") }
  }
}

function Test-PlatformPresent {
  param([string]$Target)
  switch ($Target) {
    "claude-code" { return [bool](Get-Command claude -ErrorAction SilentlyContinue) -or (Test-Path -LiteralPath (Join-Path $UserHome ".claude")) }
    "codex"       { return [bool](Get-Command codex -ErrorAction SilentlyContinue) -or (Test-Path -LiteralPath (Join-Path $UserHome ".codex")) }
    "gemini"      { return [bool](Get-Command gemini -ErrorAction SilentlyContinue) -or (Test-Path -LiteralPath (Join-Path $UserHome ".gemini")) }
    "antigravity" { return [bool](Get-Command agy -ErrorAction SilentlyContinue) -or (Test-Path -LiteralPath (Join-Path $UserHome ".agents")) }
    "cursor"      { return [bool](Get-Command cursor -ErrorAction SilentlyContinue) -or (Test-Path -LiteralPath (Join-Path $UserHome ".cursor")) }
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
$CurrentStageDir = ""
try {
  if ($CopyTargets.Count -gt 0) {
    if ($DryRun) {
      foreach ($t in $CopyTargets) {
        $DestRoot = Get-PlatformDir $t
        Write-Output ("[Dry Run] deploy 17 leaf skill folders -> " + $DestRoot + [System.IO.Path]::DirectorySeparatorChar + "`"<skill>`"" + [System.IO.Path]::DirectorySeparatorChar)
        foreach ($spec in $RepoSpecs) {
          foreach ($sk in $spec.Skills) {
            if (-not [string]::IsNullOrEmpty($SourceRoot)) {
              Write-Output ("  copy " + [System.IO.Path]::Combine($SourceRoot, $spec.Slug, "skills", $sk) + " -> " + (Join-Path $DestRoot $sk))
              if ($spec.Slug -eq "zotero-skills" -and $sk -eq "zotero-skills") {
                Write-Output ("  copy " + [System.IO.Path]::Combine($SourceRoot, "zotero-skills", "scripts") + " -> " + [System.IO.Path]::Combine($DestRoot, "zotero-skills", "scripts"))
              }
            } else {
              Write-Output ("  install " + $spec.Slug + " (" + $spec.Branch + ") skills/" + $sk + " -> " + (Join-Path $DestRoot $sk))
              if ($spec.Slug -eq "zotero-skills" -and $sk -eq "zotero-skills") {
                Write-Output ("  install zotero-skills (" + $spec.Branch + ") scripts/ -> " + [System.IO.Path]::Combine($DestRoot, "zotero-skills", "scripts"))
              }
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
        Ensure-DirLiteral $TmpCloneRoot
        $SrcBase = $TmpCloneRoot
        foreach ($spec in $RepoSpecs) {
          Write-Output ("[Fetching] " + $spec.Slug + " (" + $spec.Branch + ")...")
          & git clone --depth 1 --branch $spec.Branch $spec.Url (Join-Path $SrcBase $spec.Slug)
          if ($LASTEXITCODE -ne 0) { throw "git clone failed for $($spec.Slug)" }
        }
      }

      foreach ($t in $CopyTargets) {
        $DestRoot = Get-PlatformDir $t
        Ensure-DirLiteral $DestRoot
        $CurrentStageDir = Join-Path $DestRoot (".staging-" + [guid]::NewGuid().ToString("N"))
        Ensure-DirLiteral $CurrentStageDir

        $Count = 0
        $StagedSkills = @()
        foreach ($spec in $RepoSpecs) {
          foreach ($sk in $spec.Skills) {
            $SkillSrc = [System.IO.Path]::Combine($SrcBase, $spec.Slug, "skills", $sk)
            $SkillMd = Join-Path $SkillSrc "SKILL.md"
            if (-not (Test-Path -LiteralPath $SkillMd)) {
              throw "missing SKILL.md at $SkillSrc"
            }
            $StageSkillDst = Join-Path $CurrentStageDir $sk
            Copy-Item -LiteralPath $SkillSrc -Destination $StageSkillDst -Recurse -Force
            if ($spec.Slug -eq "zotero-skills" -and $sk -eq "zotero-skills") {
              $HelperSrc = [System.IO.Path]::Combine($SrcBase, "zotero-skills", "scripts")
              $ClientPy = Join-Path $HelperSrc "zotero_client.py"
              if (-not (Test-Path -LiteralPath $ClientPy)) {
                throw "missing zotero-skills helper at $ClientPy"
              }
              $HelperDst = Join-Path $StageSkillDst "scripts"
              Ensure-DirLiteral $HelperDst
              Get-ChildItem -LiteralPath $HelperSrc -Force | ForEach-Object {
                Copy-Item -LiteralPath $_.FullName -Destination $HelperDst -Recurse -Force
              }
              $ExampleCfg = [System.IO.Path]::Combine($SrcBase, "zotero-skills", "config.example.json")
              if (Test-Path -LiteralPath $ExampleCfg) {
                Copy-Item -LiteralPath $ExampleCfg -Destination (Join-Path $StageSkillDst "config.example.json") -Force
              }
            }
            if (-not (Test-Path -LiteralPath (Join-Path $StageSkillDst "SKILL.md"))) {
              throw "staged copy missing SKILL.md for $sk"
            }
            $StagedSkills += $sk
            $Count += 1
          }
        }

        $BackupRoot = [System.IO.Path]::Combine($DestRoot, ".backups", ([DateTime]::UtcNow.ToString("yyyyMMddTHHmmssZ") + "-" + $PID))
        $BackedUp = 0
        foreach ($sk in $StagedSkills) {
          $SkillDst = Join-Path $DestRoot $sk
          if (Test-Path -LiteralPath $SkillDst) {
            Ensure-DirLiteral $BackupRoot
            Move-Item -LiteralPath $SkillDst -Destination (Join-Path $BackupRoot $sk)
            $BackedUp += 1
          }
          Move-Item -LiteralPath (Join-Path $CurrentStageDir $sk) -Destination $SkillDst
        }
        Remove-Item -LiteralPath $CurrentStageDir -Recurse -Force
        $CurrentStageDir = ""
        if ($BackedUp -gt 0) {
          Write-Output ("[Backup] Preserved " + $BackedUp + " existing skill folder(s) -> " + $BackupRoot)
        }
        Write-Output ("[Deployed] " + $Count + " skills -> " + $DestRoot)
      }
    }
  }

  if ($WithWorkstation) {
    if ($DryRun) {
      Write-Output "[Dry Run] python -m pip install -U research-hub-pipeline"
      Write-Output "[Dry Run] research-hub doctor"
      Write-Output "[Note] Interactive connector onboarding ('research-hub setup') is left as a separate manual step."
    } else {
      if (-not $PyCmd) { throw "python is required for -WithWorkstation." }
      & $PyCmd.Source -m pip install -U research-hub-pipeline
      if ($LASTEXITCODE -ne 0) { throw "pip install failed with exit code $LASTEXITCODE" }
      & research-hub doctor
      if ($LASTEXITCODE -ne 0) { throw "research-hub doctor failed with exit code $LASTEXITCODE" }
      Write-Output "[Next Step] Run 'research-hub setup' interactively to configure Zotero, Obsidian, or NotebookLM."
    }
  }

  if (-not $DryRun) {
    Write-Output ("Done. Deployment complete for: " + ($Targets -join " "))
  }
} finally {
  if (-not [string]::IsNullOrEmpty($CurrentStageDir) -and (Test-Path -LiteralPath $CurrentStageDir)) {
    Remove-Item -LiteralPath $CurrentStageDir -Recurse -Force
  }
  if (-not [string]::IsNullOrEmpty($TmpCloneRoot) -and (Test-Path -LiteralPath $TmpCloneRoot)) {
    Remove-Item -LiteralPath $TmpCloneRoot -Recurse -Force
  }
}
