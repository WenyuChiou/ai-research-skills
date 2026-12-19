#!/usr/bin/env bash
# Cross-platform environment readiness check & 1-click protected skill deployment for all 18 AI Research Skills.
set -euo pipefail

if [[ -d /usr/bin && ":$PATH:" != *":/usr/bin:"* ]]; then
  PATH="$PATH:/usr/bin"
fi

FIND_BIN="find"
SORT_BIN="sort"
case "$(uname -s 2>/dev/null || true)" in
  MINGW*|MSYS*|CYGWIN*)
    [[ -x /usr/bin/find ]] && FIND_BIN="/usr/bin/find"
    [[ -x /usr/bin/sort ]] && SORT_BIN="/usr/bin/sort"
    ;;
esac

PLATFORM="auto"
SCOPE="user"
DRY_RUN=0
CHECK_ONLY=0
FORCE=0
WITH_COMPANIONS=0
WITH_WORKSTATION=0
SOURCE_ROOT=""
TMP_CLONE_ROOT=""
CURRENT_STAGE_DIR=""

cleanup() {
  if [[ -n "$CURRENT_STAGE_DIR" && -d "$CURRENT_STAGE_DIR" ]]; then
    rm -rf "$CURRENT_STAGE_DIR"
  fi
  if [[ -n "$TMP_CLONE_ROOT" && -d "$TMP_CLONE_ROOT" ]]; then
    rm -rf "$TMP_CLONE_ROOT"
  fi
}
trap cleanup EXIT

usage() {
  cat <<'EOF'
Usage: bash scripts/deploy.sh [options]

Options:
  --platform <target>   auto|claude-code|codex|gemini|antigravity|cursor|all (default: auto)
  --scope <scope>       user|project|local (default: user)
  --source-root <dir>   Use existing local clones instead of cloning from GitHub
  --check               Read-only status table (installed|missing|up-to-date|update-available|skipped:*)
  --with-companions     Also deploy research-talk-coach and technical-visual-explainer
  --with-workstation    Also install/upgrade research-hub-pipeline and run research-hub doctor
  --force               Overwrite protected git-clone or personal-override targets
  --dry-run             Check environment and preview destinations without writing
  -h, --help            Show this help message
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --platform)
      [[ $# -ge 2 ]] || { echo "error: --platform requires a value" >&2; exit 2; }
      PLATFORM="$2"
      shift 2
      ;;
    --scope)
      [[ $# -ge 2 ]] || { echo "error: --scope requires a value" >&2; exit 2; }
      SCOPE="$2"
      shift 2
      ;;
    --source-root)
      [[ $# -ge 2 ]] || { echo "error: --source-root requires a value" >&2; exit 2; }
      SOURCE_ROOT="$2"
      shift 2
      ;;
    --check)
      CHECK_ONLY=1
      shift
      ;;
    --with-companions)
      WITH_COMPANIONS=1
      shift
      ;;
    --force)
      FORCE=1
      shift
      ;;
    --with-workstation)
      WITH_WORKSTATION=1
      shift
      ;;
    --dry-run)
      DRY_RUN=1
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "error: unknown argument: $1" >&2
      usage >&2
      exit 2
      ;;
  esac
done

case "$SCOPE" in
  user|project|local) ;;
  *)
    echo "error: invalid --scope '$SCOPE' (expected user|project|local)" >&2
    exit 2
    ;;
esac

case "$PLATFORM" in
  auto|claude-code|codex|gemini|antigravity|cursor|all) ;;
  *)
    echo "error: invalid --platform '$PLATFORM'" >&2
    exit 2
    ;;
esac

if [[ -n "$SOURCE_ROOT" && ! -d "$SOURCE_ROOT" ]]; then
  echo "error: --source-root directory does not exist: $SOURCE_ROOT" >&2
  exit 2
fi

REPO_SPECS=(
  "research-hub:master:research-hub research-hub-multi-ai research-context-compressor research-project-orienter literature-triage-matrix paper-memory-builder paper-summarize notebooklm-brief-verifier zotero-library-curator research-design-helper gap-to-topic research-workflow-orchestrator research-analysis-verifier"
  "academic-writing-skills:main:academic-writing-skills paper-review"
  "zotero-skills:master:zotero-skills"
  "codex-delegate:master:codex-delegate"
  "antigravity-delegate:master:antigravity-delegate"
)

if ((WITH_COMPANIONS)); then
  REPO_SPECS+=(
    "research-talk-coach:main:research-talk-coach"
    "technical-visual-explainer:main:technical-visual-explainer"
  )
fi

TOTAL_SKILLS=18
if ((WITH_COMPANIONS)); then
  TOTAL_SKILLS=20
fi

sha256_file() {
  local f="$1"
  if command -v sha256sum >/dev/null 2>&1; then
    sha256sum "$f" | awk '{print $1}'
  elif command -v shasum >/dev/null 2>&1; then
    shasum -a 256 "$f" | awk '{print $1}'
  elif command -v python3 >/dev/null 2>&1; then
    python3 -c 'import hashlib,pathlib,sys;print(hashlib.sha256(pathlib.Path(sys.argv[1]).read_bytes()).hexdigest())' "$f"
  elif command -v python >/dev/null 2>&1; then
    python -c 'import hashlib,pathlib,sys;print(hashlib.sha256(pathlib.Path(sys.argv[1]).read_bytes()).hexdigest())' "$f"
  else
    cksum "$f" | awk '{print $1 ":" $2}'
  fi
}

realpath_dir() {
  local target="$1"
  (cd "$target" 2>/dev/null && pwd -P) || echo ""
}

is_git_clone_target() {
  local target="$1"
  if [[ -e "$target/.git" ]]; then
    return 0
  fi
  if [[ -L "$target" ]]; then
    local resolved
    resolved="$(realpath_dir "$target")"
    if [[ -n "$resolved" ]]; then
      local cur="$resolved"
      for _ in 1 2 3; do
        if [[ -e "$cur/.git" ]]; then
          return 0
        fi
        cur="$(dirname "$cur")"
      done
    fi
  fi
  return 1
}

receipt_has_drift() {
  local target="$1"
  local rfile="$target/.ai-research-skills-receipt.json"
  [[ -f "$rfile" ]] || return 1
  local line rel expected_hash actual_hash
  while IFS= read -r line; do
    if [[ "$line" =~ \"([^\"]+)\":[[:space:]]*\"([0-9a-fA-F:]+)\" ]]; then
      rel="${BASH_REMATCH[1]}"
      expected_hash="${BASH_REMATCH[2]}"
      if [[ "$rel" == "skill" || "$rel" == "installed_at" ]]; then
        continue
      fi
      if [[ ! -f "$target/$rel" ]]; then
        return 0
      fi
      actual_hash="$(sha256_file "$target/$rel")"
      if [[ "$actual_hash" != "$expected_hash" ]]; then
        return 0
      fi
    fi
  done < "$rfile"
  return 1
}

has_extra_references() {
  local target="$1"
  local src_dir="$2"
  [[ -n "$src_dir" && -d "$target/references" ]] || return 1
  local f rel
  while IFS= read -r f; do
    rel="${f#"$target/"}"
    if [[ ! -e "$src_dir/$rel" ]]; then
      return 0
    fi
  done < <("$FIND_BIN" "$target/references" -type f 2>/dev/null | "$SORT_BIN")
  return 1
}

is_personal_override_target() {
  local target="$1"
  local src_dir="${2:-}"
  [[ -f "$target/.personal-override" ]] && return 0
  has_extra_references "$target" "$src_dir" && return 0
  receipt_has_drift "$target" && return 0
  return 1
}

# Compare the files supplied by the local source. User-only files are
# handled separately by the existing override and receipt checks.
source_file_matches() {
  local expected actual
  [[ -f "$2" ]] || return 1
  expected="$(sha256_file "$1")" || return 1
  actual="$(sha256_file "$2")" || return 1
  [[ -n "$expected" && "$expected" == "$actual" ]]
}

source_files_match() {
  local src="$1" target="$2" file rel
  "$FIND_BIN" -H "$src" -type f ! -name ".ai-research-skills-receipt.json" -print0 |
    while IFS= read -r -d '' file; do
      rel="${file#"$src/"}"
      source_file_matches "$file" "$target/$rel" || return 1
    done
}

bundle_matches() {
  local src="$1" target="$2" repo
  source_files_match "$src" "$target" || return 1
  if [[ "$src" == */skills/zotero-skills ]]; then
    repo="${src%/skills/zotero-skills}"
    [[ -f "$repo/scripts/zotero_client.py" ]] || return 1
    source_files_match "$repo/scripts" "$target/scripts" || return 1
    if [[ -f "$repo/config.example.json" ]]; then
      source_file_matches "$repo/config.example.json" "$target/config.example.json" || return 1
    fi
  fi
}

classify_target_status() {
  local target="$1"
  local src_dir="${2:-}"
  if [[ ! -e "$target" && ! -L "$target" ]]; then
    echo "missing"
    return
  fi
  if is_git_clone_target "$target"; then
    echo "skipped:git-clone"
    return
  fi
  if is_personal_override_target "$target" "$src_dir"; then
    echo "skipped:personal-override"
    return
  fi
  if ((CHECK_ONLY)) && [[ -n "$src_dir" && -f "$src_dir/SKILL.md" && -f "$target/SKILL.md" ]]; then
    if bundle_matches "$src_dir" "$target"; then
      echo "up-to-date"
    else
      echo "update-available"
    fi
    return
  fi
  if [[ -z "$src_dir" && ( -f "$target/.ai-research-skills-receipt.json" || -f "$target/.flat_shim_origin.json" ) ]]; then
    echo "installed"
    return
  fi
  echo "update-available"
}

write_receipt_file() {
  local stage_skill_dir="$1"
  local sk="$2"
  local receipt="$stage_skill_dir/.ai-research-skills-receipt.json"
  local now
  now="$(date -u +%Y-%m-%dT%H:%M:%SZ)"
  local files=()
  local f
  while IFS= read -r f; do
    files+=("$f")
  done < <(cd "$stage_skill_dir" && "$FIND_BIN" . -type f ! -name ".ai-research-skills-receipt.json" | sed 's|^\./||' | "$SORT_BIN")
  {
    printf '{\n'
    printf '  "skill": "%s",\n' "$sk"
    printf '  "installed_at": "%s",\n' "$now"
    printf '  "files": {\n'
    local idx=0
    local total="${#files[@]}"
    for rel in "${files[@]}"; do
      idx=$((idx + 1))
      local h comma=","
      h="$(sha256_file "$stage_skill_dir/$rel")"
      if ((idx == total)); then comma=""; fi
      printf '    "%s": "%s"%s\n' "$rel" "$h" "$comma"
    done
    printf '  }\n'
    printf '}\n'
  } > "$receipt"
}

platform_root_dir() {
  local host="$1"
  local base="$HOME"
  if [[ "$SCOPE" == "project" || "$SCOPE" == "local" ]]; then
    base="$PWD"
  fi
  case "$host" in
    claude-code) echo "$base/.claude/skills" ;;
    codex)
      if [[ "$SCOPE" == "user" && -n "${CODEX_HOME:-}" ]]; then
        echo "$CODEX_HOME/skills"
      else
        echo "$base/.codex/skills"
      fi
      ;;
    gemini)      echo "$base/.gemini/skills" ;;
    antigravity) echo "$base/.agents/skills" ;;
    cursor)      echo "$base/.cursor/skills" ;;
  esac
}

detect_auto_platforms() {
  local found=()
  local base="$HOME"
  if [[ "$SCOPE" == "project" || "$SCOPE" == "local" ]]; then
    base="$PWD"
  fi
  local codex_dir="$base/.codex"
  if [[ "$SCOPE" == "user" && -n "${CODEX_HOME:-}" ]]; then
    codex_dir="$CODEX_HOME"
  fi
  if command -v claude >/dev/null 2>&1 || [[ -d "$base/.claude" ]]; then found+=("claude-code"); fi
  if command -v codex >/dev/null 2>&1 || [[ -d "$codex_dir" ]]; then found+=("codex"); fi
  if command -v gemini >/dev/null 2>&1 || [[ -d "$base/.gemini" ]]; then found+=("gemini"); fi
  if command -v agy >/dev/null 2>&1 || [[ -d "$base/.agents" ]]; then found+=("antigravity"); fi
  if command -v cursor >/dev/null 2>&1 || [[ -d "$base/.cursor" ]]; then found+=("cursor"); fi
  if ((${#found[@]} == 0)); then return 0; fi
  printf '%s\n' "${found[@]}"
}

TARGETS=()
if [[ "$PLATFORM" == "auto" ]]; then
  while IFS= read -r line; do
    [[ -n "$line" ]] && TARGETS+=("$line")
  done < <(detect_auto_platforms)
  if ((${#TARGETS[@]} == 0)); then
    echo "error: no AI host detected. Choose a host (e.g. --platform codex) or use --platform all." >&2
    exit 2
  fi
elif [[ "$PLATFORM" == "all" ]]; then
  TARGETS=("claude-code" "codex" "gemini" "antigravity" "cursor")
else
  TARGETS=("$PLATFORM")
fi

# Read-only --check mode: never clones or mutates disk
if ((CHECK_ONLY)); then
  printf '%-12s %-30s %s\n' "HOST" "SKILL" "STATUS"
  cnt_ok=0 cnt_installed=0 cnt_upd=0 cnt_miss=0 cnt_skip=0
  for host in "${TARGETS[@]}"; do
    dest_root="$(platform_root_dir "$host")"
    for spec in "${REPO_SPECS[@]}"; do
      IFS=':' read -r slug _ref skills_str <<< "$spec"
      for sk in $skills_str; do
        src_dir=""
        if [[ -n "$SOURCE_ROOT" && -d "$SOURCE_ROOT/$slug/skills/$sk" ]]; then
          src_dir="$SOURCE_ROOT/$slug/skills/$sk"
        fi
        st="$(classify_target_status "$dest_root/$sk" "$src_dir")"
        printf '%-12s %-30s %s\n' "$host" "$sk" "$st"
        case "$st" in
          up-to-date) cnt_ok=$((cnt_ok + 1)) ;;
          installed) cnt_installed=$((cnt_installed + 1)) ;;
          update-available) cnt_upd=$((cnt_upd + 1)) ;;
          missing) cnt_miss=$((cnt_miss + 1)) ;;
          skipped:*) cnt_skip=$((cnt_skip + 1)) ;;
        esac
      done
    done
  done
  echo "[Check Summary] up-to-date=$cnt_ok installed=$cnt_installed update-available=$cnt_upd missing=$cnt_miss skipped=$cnt_skip"
  exit 0
fi

HAS_GIT=0
command -v git >/dev/null 2>&1 && HAS_GIT=1
HAS_PY=0
if command -v python3 >/dev/null 2>&1 || command -v python >/dev/null 2>&1; then
  HAS_PY=1
fi
ZOTERO_LIVE=0
if command -v curl >/dev/null 2>&1 && curl -fsS --max-time 1 http://127.0.0.1:23119/api/users >/dev/null 2>&1; then
  ZOTERO_LIVE=1
fi

echo "[Environment Check]"
echo "  git:    $([[ $HAS_GIT -eq 1 ]] && echo 'ok' || echo 'missing')"
echo "  python: $([[ $HAS_PY -eq 1 ]] && echo 'ok' || echo 'missing (optional unless --with-workstation)')"
echo "  zotero: $([[ $ZOTERO_LIVE -eq 1 ]] && echo 'local API reachable on :23119' || echo 'not detected (optional)')"
echo "  scope:  $SCOPE"
echo "  hosts:  ${TARGETS[*]}"

if ((DRY_RUN)); then
  for host in "${TARGETS[@]}"; do
    dest_root="$(platform_root_dir "$host")"
    echo "[Dry Run] deploy $TOTAL_SKILLS leaf skill folders -> $dest_root/<skill>/"
    echo "  + zotero-skills (master) scripts/ & config.example.json -> $dest_root/zotero-skills/"
    if [[ -n "$SOURCE_ROOT" ]]; then
      echo "  + source: local $SOURCE_ROOT"
    else
      echo "  + source: shallow clone GitHub repositories into temp staging"
    fi
    if ((FORCE == 0)); then
      echo "  + protection: auto-skip git clones & personal overrides"
    fi
  done
  if ((WITH_WORKSTATION)); then
    PY_EXEC="python3"
    command -v python3 >/dev/null 2>&1 || PY_EXEC="python"
    echo "[Dry Run] $PY_EXEC -m pip install -U research-hub-pipeline"
    echo "[Dry Run] research-hub doctor"
    echo "[Note] Interactive connector onboarding ('research-hub setup') is left as a separate manual step."
  fi
  echo "Done (dry-run only — zero changes made)."
  exit 0
fi

if [[ -z "$SOURCE_ROOT" ]]; then
  if ((!HAS_GIT)); then
    echo "error: git is required when --source-root is not provided" >&2
    exit 1
  fi
  TMP_CLONE_ROOT="$(mktemp -d)"
  SRC_BASE="$TMP_CLONE_ROOT"
  for spec in "${REPO_SPECS[@]}"; do
    IFS=':' read -r slug ref _skills_str <<< "$spec"
    echo "[Fetch] $slug ($ref)"
    git clone --quiet --depth 1 --branch "$ref" "https://github.com/WenyuChiou/$slug.git" "$SRC_BASE/$slug"
  done
else
  SRC_BASE="$SOURCE_ROOT"
fi

for host in "${TARGETS[@]}"; do
  dest_root="$(platform_root_dir "$host")"
  mkdir -p "$dest_root"
  CURRENT_STAGE_DIR="$(mktemp -d "$dest_root/.staging-XXXXXX")"
  staged_skills=()
  skipped_skills=()
  count=0

  for spec in "${REPO_SPECS[@]}"; do
    IFS=':' read -r slug _ref skills_str <<< "$spec"
    for sk in $skills_str; do
      src_dir="$SRC_BASE/$slug/skills/$sk"
      if [[ ! -f "$src_dir/SKILL.md" ]]; then
        echo "error: missing SKILL.md at $src_dir" >&2
        exit 1
      fi
      if ((FORCE == 0)); then
        st="$(classify_target_status "$dest_root/$sk" "$src_dir")"
        if [[ "$st" == skipped:* ]]; then
          skipped_skills+=("$sk ($st)")
          continue
        fi
      fi
      mkdir -p "$CURRENT_STAGE_DIR/$sk"
      cp -R "$src_dir/." "$CURRENT_STAGE_DIR/$sk/"
      if [[ "$slug" == "zotero-skills" && "$sk" == "zotero-skills" ]]; then
        helper_src="$SRC_BASE/zotero-skills/scripts"
        if [[ ! -f "$helper_src/zotero_client.py" ]]; then
          echo "error: missing zotero-skills helper at $helper_src/zotero_client.py" >&2
          exit 1
        fi
        mkdir -p "$CURRENT_STAGE_DIR/$sk/scripts"
        cp -R "$helper_src/." "$CURRENT_STAGE_DIR/$sk/scripts/"
        if [[ -f "$SRC_BASE/zotero-skills/config.example.json" ]]; then
          cp "$SRC_BASE/zotero-skills/config.example.json" "$CURRENT_STAGE_DIR/$sk/config.example.json"
        fi
      fi
      if [[ ! -f "$CURRENT_STAGE_DIR/$sk/SKILL.md" ]]; then
        echo "error: staged copy missing SKILL.md for $sk" >&2
        exit 1
      fi
      write_receipt_file "$CURRENT_STAGE_DIR/$sk" "$sk"
      staged_skills+=("$sk")
      count=$((count + 1))
    done
  done

  backup_root="$dest_root/.backups/$(date -u +%Y%m%dT%H%M%SZ)-$$"
  backed_up=0
  for sk in "${staged_skills[@]+"${staged_skills[@]}"}"; do
    [[ -n "$sk" ]] || continue
    if [[ -e "$dest_root/$sk" || -L "$dest_root/$sk" ]]; then
      mkdir -p "$backup_root"
      mv "$dest_root/$sk" "$backup_root/$sk"
      backed_up=$((backed_up + 1))
    fi
    mv "$CURRENT_STAGE_DIR/$sk" "$dest_root/$sk"
  done
  rmdir "$CURRENT_STAGE_DIR"
  CURRENT_STAGE_DIR=""
  if ((backed_up > 0)); then
    echo "[Backup] Preserved $backed_up existing skill folder(s) -> $backup_root"
  fi
  if ((${#skipped_skills[@]} > 0)); then
    echo "[Protected] Auto-skipped ${#skipped_skills[@]} protected target(s): ${skipped_skills[*]}"
  fi
  echo "[Deployed] $count skills -> $dest_root"
done

if ((WITH_WORKSTATION)); then
  PY_EXEC=""
  if command -v python3 >/dev/null 2>&1; then
    PY_EXEC="python3"
  elif command -v python >/dev/null 2>&1; then
    PY_EXEC="python"
  fi
  if [[ -z "$PY_EXEC" ]]; then
    echo "error: python3 or python is required for --with-workstation" >&2
    exit 1
  fi
  "$PY_EXEC" -m pip install -U research-hub-pipeline
  research-hub doctor
  echo "[Next Step] Run 'research-hub setup' interactively to configure Zotero, Obsidian, or NotebookLM."
fi

echo "Done. Deployment complete for: ${TARGETS[*]}"
