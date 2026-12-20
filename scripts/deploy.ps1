# Cross-platform environment readiness check & 1-click protected skill deployment for all 18 AI Research Skills.
[CmdletBinding()]
param(
  [ValidateSet("auto", "claude-code", "codex", "gemini", "antigravity", "cursor", "all")]
  [string]$Platform = "auto",
  [ValidateSet("user", "project", "local")]
  [string]$Scope = "user",
  [string]$SourceRoot = "",
  [switch]$Check,
  [switch]$WithCompanions,
  [switch]$WithWorkstation,
  [switch]$Force,
  [switch]$DryRun
)

Set-StrictMode -Version Latest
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

function Ensure-DirLiteral([string]$Path) {
  [System.IO.Directory]::CreateDirectory($Path) | Out-Null
}

if (-not [string]::IsNullOrEmpty($SourceRoot) -and -not (Test-Path -LiteralPath $SourceRoot -PathType Container)) {
  throw "SourceRoot directory does not exist: $SourceRoot"
}

$RepoSpecs = @(
  @{
    Slug   = "research-hub"
    Ref    = "master"
    Skills = @(
      "research-hub", "research-hub-multi-ai", "research-context-compressor",
      "research-project-orienter", "literature-triage-matrix", "paper-memory-builder",
      "paper-summarize", "notebooklm-brief-verifier", "zotero-library-curator",
      "research-design-helper", "gap-to-topic", "research-workflow-orchestrator",
      "research-analysis-verifier"
    )
  },
  @{ Slug = "academic-writing-skills"; Ref = "main"; Skills = @("academic-writing-skills", "paper-review") },
  @{ Slug = "zotero-skills"; Ref = "master"; Skills = @("zotero-skills") },
  @{ Slug = "codex-delegate"; Ref = "master"; Skills = @("codex-delegate") },
  @{ Slug = "antigravity-delegate"; Ref = "master"; Skills = @("antigravity-delegate") }
)

if ($WithCompanions) {
  $RepoSpecs += @(
    @{ Slug = "research-talk-coach"; Ref = "main"; Skills = @("research-talk-coach") },
    @{ Slug = "technical-visual-explainer"; Ref = "main"; Skills = @("technical-visual-explainer") }
  )
}

$TotalSkills = if ($WithCompanions) { 20 } else { 18 }

function Get-Sha256Hex([string]$FilePath) {
  $fs = [System.IO.File]::OpenRead($FilePath)
  try {
    $sha = [System.Security.Cryptography.SHA256]::Create()
    try {
      return ([System.BitConverter]::ToString($sha.ComputeHash($fs))).Replace("-", "").ToLowerInvariant()
    } finally {
      $sha.Dispose()
    }
  } finally {
    $fs.Dispose()
  }
}

function Test-GitCloneTarget([string]$TargetPath) {
  if (Test-Path -LiteralPath (Join-Path $TargetPath ".git")) {
    return $true
  }
  $item = Get-Item -LiteralPath $TargetPath -Force -ErrorAction SilentlyContinue
  if ($null -ne $item -and ($item.Attributes -band [System.IO.FileAttributes]::ReparsePoint)) {
    $cur = $item.Target
    if ($cur -is [System.Array] -and $cur.Count -gt 0) { $cur = $cur[0] }
    if (-not [string]::IsNullOrEmpty($cur)) {
      $p = $cur
      for ($i = 0; $i -lt 3; $i++) {
        if (Test-Path -LiteralPath (Join-Path $p ".git")) { return $true }
        $parent = Split-Path -Path $p -Parent
        if ([string]::IsNullOrEmpty($parent)) { break }
        $p = $parent
      }
    }
  }
  return $false
}

function Test-PersonalOverrideTarget([string]$TargetPath, [string]$SrcDir) {
  if (Test-Path -LiteralPath (Join-Path $TargetPath ".personal-override")) {
    return $true
  }
  $refDest = Join-Path $TargetPath "references"
  if (-not [string]::IsNullOrEmpty($SrcDir) -and (Test-Path -LiteralPath $refDest -PathType Container)) {
    $refSrc = Join-Path $SrcDir "references"
    $destFiles = Get-ChildItem -LiteralPath $refDest -Recurse -File -Force
    foreach ($df in $destFiles) {
      $rel = $df.FullName.Substring($refDest.Length).TrimStart('\', '/')
      $candidate = Join-Path $refSrc $rel
      if (-not (Test-Path -LiteralPath $candidate)) {
        return $true
      }
    }
  }
  $receiptPath = Join-Path $TargetPath ".ai-research-skills-receipt.json"
  if (Test-Path -LiteralPath $receiptPath -PathType Leaf) {
    try {
      $receipt = Get-Content -LiteralPath $receiptPath -Raw -Encoding UTF8 | ConvertFrom-Json
      if ($null -ne $receipt.files) {
        foreach ($prop in $receipt.files.PSObject.Properties) {
          $relPath = $prop.Name
          $expectedHash = [string]$prop.Value
          $diskFile = Join-Path $TargetPath $relPath
          if (-not (Test-Path -LiteralPath $diskFile -PathType Leaf)) { return $true }
          if ((Get-Sha256Hex $diskFile) -ne $expectedHash) { return $true }
        }
      }
    } catch {
      return $true
    }
  }
  return $false
}

# Compare only files supplied by the source. Preserve local override handling.
function Test-SourceFiles([string]$Source, [string]$Target) {
  $base = (Get-Item -LiteralPath $Source -Force).FullName
  foreach ($file in (Get-ChildItem -LiteralPath $base -Recurse -File -Force)) {
    if ($file.Name -eq ".ai-research-skills-receipt.json") { continue }
    $relative = $file.FullName.Substring($base.Length).TrimStart('\', '/')
    $dest = Join-Path $Target $relative
    if (-not (Test-Path -LiteralPath $dest -PathType Leaf)) { return $false }
    if ((Get-Sha256Hex $file.FullName) -ne (Get-Sha256Hex $dest)) { return $false }
  }
  return $true
}

function Test-BundleMatches([string]$SrcDir, [string]$TargetPath) {
  if (-not (Test-SourceFiles $SrcDir $TargetPath)) { return $false }
  $src = Get-Item -LiteralPath $SrcDir -Force
  if ($src.Name -eq "zotero-skills") {
    $root = $src.Parent.Parent.FullName
    $scripts = Join-Path $root "scripts"
    if (-not (Test-Path -LiteralPath (Join-Path $scripts "zotero_client.py") -PathType Leaf)) { return $false }
    if (-not (Test-SourceFiles $scripts (Join-Path $TargetPath "scripts"))) { return $false }
    $example = Join-Path $root "config.example.json"
    if (Test-Path -LiteralPath $example -PathType Leaf) {
      $dest = Join-Path $TargetPath "config.example.json"
      if (-not (Test-Path -LiteralPath $dest -PathType Leaf)) { return $false }
      if ((Get-Sha256Hex $example) -ne (Get-Sha256Hex $dest)) { return $false }
    }
  }
  return $true
}

function Get-TargetStatus([string]$TargetPath, [string]$SrcDir) {
  if (-not (Test-Path -LiteralPath $TargetPath)) {
    return "missing"
  }
  if (Test-GitCloneTarget $TargetPath) {
    return "skipped:git-clone"
  }
  if (Test-PersonalOverrideTarget $TargetPath $SrcDir) {
    return "skipped:personal-override"
  }
  if ($Check -and -not [string]::IsNullOrEmpty($SrcDir)) {
    $srcMd = Join-Path $SrcDir "SKILL.md"
    $dstMd = Join-Path $TargetPath "SKILL.md"
    if ((Test-Path -LiteralPath $srcMd -PathType Leaf) -and (Test-Path -LiteralPath $dstMd -PathType Leaf)) {
      if (Test-BundleMatches $SrcDir $TargetPath) {
        return "up-to-date"
      }
    }
    return "update-available"
  }
  if ((Test-Path -LiteralPath (Join-Path $TargetPath ".ai-research-skills-receipt.json") -PathType Leaf) -or (Test-Path -LiteralPath (Join-Path $TargetPath ".flat_shim_origin.json") -PathType Leaf)) {
    return "installed"
  }
  return "update-available"
}

function Write-ReceiptFile([string]$StageSkillDir, [string]$SkillName) {
  $fileMap = [ordered]@{}
  $allFiles = Get-ChildItem -LiteralPath $StageSkillDir -Recurse -File -Force | Where-Object {
    $_.Name -ne ".ai-research-skills-receipt.json"
  } | Sort-Object FullName
  foreach ($f in $allFiles) {
    $rel = $f.FullName.Substring($StageSkillDir.Length).TrimStart('\', '/').Replace('\', '/')
    $fileMap[$rel] = Get-Sha256Hex $f.FullName
  }
  $obj = [ordered]@{
    skill        = $SkillName
    installed_at = (Get-Date).ToUniversalTime().ToString("yyyy-MM-ddTHH:mm:ssZ")
    files        = $fileMap
  }
  $jsonText = ($obj | ConvertTo-Json -Depth 4) + "`n"
  $utf8NoBom = New-Object System.Text.UTF8Encoding($false)
  [System.IO.File]::WriteAllText((Join-Path $StageSkillDir ".ai-research-skills-receipt.json"), $jsonText, $utf8NoBom)
}

function Get-PlatformRoot([string]$TargetHost) {
  $base = Get-ScopeBaseDir
  switch ($TargetHost) {
    "claude-code" { return [System.IO.Path]::Combine($base, ".claude", "skills") }
    "codex"       {
      $codexHome = if ($Scope -eq "user" -and $env:CODEX_HOME) { $env:CODEX_HOME } else { [System.IO.Path]::Combine($base, ".codex") }
      return [System.IO.Path]::Combine($codexHome, "skills")
    }
    "gemini"      { return [System.IO.Path]::Combine($base, ".gemini", "skills") }
    "antigravity" { return [System.IO.Path]::Combine($base, ".agents", "skills") }
    "cursor"      { return [System.IO.Path]::Combine($base, ".cursor", "skills") }
  }
}

function Get-AutoPlatforms {
  $base = $UserHome
  if ($Scope -ne "user") { $base = Get-ScopeBaseDir }
  $found = @()
  $codexBase = if ($Scope -eq "user" -and $env:CODEX_HOME) { $env:CODEX_HOME } else { [System.IO.Path]::Combine($base, ".codex") }
  if ((Get-Command claude -ErrorAction SilentlyContinue) -or (Test-Path -PathType Container -LiteralPath ([System.IO.Path]::Combine($base, ".claude")))) { $found += "claude-code" }
  if ((Get-Command codex -ErrorAction SilentlyContinue) -or (Test-Path -PathType Container -LiteralPath $codexBase)) { $found += "codex" }
  if ((Get-Command gemini -ErrorAction SilentlyContinue) -or (Test-Path -PathType Container -LiteralPath ([System.IO.Path]::Combine($base, ".gemini")))) { $found += "gemini" }
  if ((Get-Command agy -ErrorAction SilentlyContinue) -or (Test-Path -PathType Container -LiteralPath ([System.IO.Path]::Combine($base, ".agents")))) { $found += "antigravity" }
  if ((Get-Command cursor -ErrorAction SilentlyContinue) -or (Test-Path -PathType Container -LiteralPath ([System.IO.Path]::Combine($base, ".cursor")))) { $found += "cursor" }
  if ($found.Count -eq 0) {
    throw "No AI host detected. Choose a host (e.g. -Platform codex) or use -Platform all."
  }
  return $found
}

$Targets = switch ($Platform) {
  "auto" { Get-AutoPlatforms }
  "all"  { $AllPlatforms }
  default { @($Platform) }
}

if ($Check) {
  Write-Output ("{0,-12} {1,-30} {2}" -f "HOST", "SKILL", "STATUS")
  $cntOk = 0; $cntInstalled = 0; $cntUpd = 0; $cntMiss = 0; $cntSkip = 0
  foreach ($h in $Targets) {
    $destRoot = Get-PlatformRoot $h
    foreach ($spec in $RepoSpecs) {
      foreach ($sk in $spec.Skills) {
        $srcDir = ""
        if (-not [string]::IsNullOrEmpty($SourceRoot)) {
          $cand = Join-Path (Join-Path (Join-Path $SourceRoot $spec.Slug) "skills") $sk
          if (Test-Path -LiteralPath $cand -PathType Container) { $srcDir = $cand }
        }
        $st = Get-TargetStatus (Join-Path $destRoot $sk) $srcDir
        Write-Output ("{0,-12} {1,-30} {2}" -f $h, $sk, $st)
        if ($st -eq "up-to-date") { $cntOk++ }
        elseif ($st -eq "installed") { $cntInstalled++ }
        elseif ($st -eq "update-available") { $cntUpd++ }
        elseif ($st -eq "missing") { $cntMiss++ }
        elseif ($st.StartsWith("skipped:")) { $cntSkip++ }
      }
    }
  }
  Write-Output "[Check Summary] up-to-date=$cntOk installed=$cntInstalled update-available=$cntUpd missing=$cntMiss skipped=$cntSkip"
  exit 0
}

$GitCmd = Get-Command git -ErrorAction SilentlyContinue
$PyCmd = Get-Command python -ErrorAction SilentlyContinue
if (-not $PyCmd) { $PyCmd = Get-Command python3 -ErrorAction SilentlyContinue }

$ZoteroOk = $false
try {
  $resp = Invoke-WebRequest -Uri "http://127.0.0.1:23119/api/users" -TimeoutSec 1 -UseBasicParsing -ErrorAction Stop
  if ($resp.StatusCode -ge 200 -and $resp.StatusCode -lt 500) { $ZoteroOk = $true }
} catch {
  $ZoteroOk = $false
}

Write-Output "[Environment Check]"
Write-Output ("  git:    " + $(if ($GitCmd) { "ok" } else { "missing" }))
Write-Output ("  python: " + $(if ($PyCmd) { "ok" } else { "missing (optional unless -WithWorkstation)" }))
Write-Output ("  zotero: " + $(if ($ZoteroOk) { "local API reachable on :23119" } else { "not detected (optional)" }))
Write-Output ("  scope:  " + $Scope)
Write-Output ("  hosts:  " + ($Targets -join " "))

$CurrentStageDir = ""
$TmpCloneRoot = ""

try {
  if ($DryRun) {
    foreach ($h in $Targets) {
      $destRoot = Get-PlatformRoot $h
      Write-Output ("[Dry Run] deploy $TotalSkills leaf skill folders -> " + $destRoot + [System.IO.Path]::DirectorySeparatorChar + "`"<skill>`"" + [System.IO.Path]::DirectorySeparatorChar)
      Write-Output ("  + zotero-skills (master) scripts/ & config.example.json -> " + (Join-Path $destRoot "zotero-skills") + [System.IO.Path]::DirectorySeparatorChar)
      if (-not [string]::IsNullOrEmpty($SourceRoot)) {
        Write-Output "  + source: local $SourceRoot"
      } else {
        Write-Output "  + source: shallow clone GitHub repositories into temp staging"
      }
      if (-not $Force) {
        Write-Output "  + protection: auto-skip git clones & personal overrides"
      }
    }
  } else {
    if ([string]::IsNullOrEmpty($SourceRoot)) {
      if (-not $GitCmd) { throw "git is required when -SourceRoot is not specified." }
      $TmpCloneRoot = Join-Path ([System.IO.Path]::GetTempPath()) ("ai-research-skills-" + [guid]::NewGuid().ToString("N"))
      Ensure-DirLiteral $TmpCloneRoot
      $SrcBase = $TmpCloneRoot
      foreach ($spec in $RepoSpecs) {
        Write-Output ("[Fetch] $($spec.Slug) ($($spec.Ref))")
        & $GitCmd.Source clone --quiet --depth 1 --branch $spec.Ref "https://github.com/WenyuChiou/$($spec.Slug).git" (Join-Path $SrcBase $spec.Slug)
        if ($LASTEXITCODE -ne 0) { throw "git clone failed for $($spec.Slug)" }
      }
    } else {
      $SrcBase = $SourceRoot
    }

    foreach ($h in $Targets) {
      $destRoot = Get-PlatformRoot $h
      Ensure-DirLiteral $destRoot
      $CurrentStageDir = Join-Path $destRoot (".staging-" + [guid]::NewGuid().ToString("N"))
      Ensure-DirLiteral $CurrentStageDir
      $stagedSkills = @()
      $skippedSkills = @()
      $count = 0

      foreach ($spec in $RepoSpecs) {
        foreach ($sk in $spec.Skills) {
          $srcDir = Join-Path (Join-Path (Join-Path $SrcBase $spec.Slug) "skills") $sk
          $skillMd = Join-Path $srcDir "SKILL.md"
          if (-not (Test-Path -LiteralPath $skillMd -PathType Leaf)) {
            throw "Missing SKILL.md at $srcDir"
          }
          $destSkill = Join-Path $destRoot $sk
          if (-not $Force) {
            $st = Get-TargetStatus $destSkill $srcDir
            if ($st.StartsWith("skipped:")) {
              $skippedSkills += "$sk ($st)"
              continue
            }
          }
          $stageSkill = Join-Path $CurrentStageDir $sk
          Ensure-DirLiteral $stageSkill
          $items = Get-ChildItem -LiteralPath $srcDir -Force
          foreach ($it in $items) {
            Copy-Item -LiteralPath $it.FullName -Destination $stageSkill -Recurse -Force
          }

          if ($spec.Slug -eq "zotero-skills" -and $sk -eq "zotero-skills") {
            $helperSrc = Join-Path (Join-Path $SrcBase "zotero-skills") "scripts"
            if (-not (Test-Path -LiteralPath (Join-Path $helperSrc "zotero_client.py") -PathType Leaf)) {
              throw "Missing zotero-skills helper at $helperSrc"
            }
            $stageScripts = Join-Path $stageSkill "scripts"
            Ensure-DirLiteral $stageScripts
            foreach ($hit in (Get-ChildItem -LiteralPath $helperSrc -Force)) {
              Copy-Item -LiteralPath $hit.FullName -Destination $stageScripts -Recurse -Force
            }
            $cfgEx = Join-Path (Join-Path $SrcBase "zotero-skills") "config.example.json"
            if (Test-Path -LiteralPath $cfgEx -PathType Leaf) {
              Copy-Item -LiteralPath $cfgEx -Destination (Join-Path $stageSkill "config.example.json") -Force
            }
          }
          if (-not (Test-Path -LiteralPath (Join-Path $stageSkill "SKILL.md") -PathType Leaf)) {
            throw "Staged copy missing SKILL.md for $sk"
          }
          Write-ReceiptFile $stageSkill $sk
          $stagedSkills += $sk
          $count++
        }
      }

      $backupRoot = Join-Path (Join-Path $destRoot ".backups") ((Get-Date).ToUniversalTime().ToString("yyyyMMddTHHmmssZ") + "-$PID")
      $backedUp = 0
      foreach ($sk in $stagedSkills) {
        $destSkill = Join-Path $destRoot $sk
        if (Test-Path -LiteralPath $destSkill) {
          Ensure-DirLiteral $backupRoot
          Move-Item -LiteralPath $destSkill -Destination (Join-Path $backupRoot $sk)
          $backedUp++
        }
        Move-Item -LiteralPath (Join-Path $CurrentStageDir $sk) -Destination $destSkill
      }
      Remove-Item -LiteralPath $CurrentStageDir -Force
      $CurrentStageDir = ""
      if ($backedUp -gt 0) {
        Write-Output "[Backup] Preserved $backedUp existing skill folder(s) -> $backupRoot"
      }
      if ($skippedSkills.Count -gt 0) {
        Write-Output ("[Protected] Auto-skipped $($skippedSkills.Count) protected target(s): " + ($skippedSkills -join ", "))
      }
      Write-Output "[Deployed] $count skills -> $destRoot"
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
  } else {
    Write-Output "Done (dry-run only — zero changes made)."
  }
} finally {
  if (-not [string]::IsNullOrEmpty($CurrentStageDir) -and (Test-Path -LiteralPath $CurrentStageDir)) {
    Remove-Item -LiteralPath $CurrentStageDir -Recurse -Force
  }
  if (-not [string]::IsNullOrEmpty($TmpCloneRoot) -and (Test-Path -LiteralPath $TmpCloneRoot)) {
    Remove-Item -LiteralPath $TmpCloneRoot -Recurse -Force
  }
}
