#!/usr/bin/env bash
# Cross-platform environment readiness check & 1-click skill deployment for all 17 AI Research Skills.
# Usage: bash scripts/deploy.sh [--platform auto|claude-code|codex|gemini|antigravity|cursor|all]
#                               [--scope user|project|local] [--with-workstation] [--dry-run] [--source-root <dir>]
set -euo pipefail

if [[ -d /usr/bin && ":$PATH:" != *":/usr/bin:"* ]]; then
  PATH="$PATH:/usr/bin"
fi

SCRIPT_DIR="$(cd "${BASH_SOURCE[0]%/*}" && pwd)"

PLATFORM="auto"
SCOPE="user"
WITH_WORKSTATION=0
DRY_RUN=0
SOURCE_ROOT=""

while (($#)); do
  case "$1" in
    --platform)
      [[ $# -ge 2 ]] || { echo "error: --platform requires an argument" >&2; exit 2; }
      PLATFORM="$2"; shift 2 ;;
    --scope)
      [[ $# -ge 2 ]] || { echo "error: --scope requires an argument" >&2; exit 2; }
      SCOPE="$2"; shift 2 ;;
    --with-workstation)
      WITH_WORKSTATION=1; shift ;;
    --dry-run)
      DRY_RUN=1; shift ;;
    --source-root)
      [[ $# -ge 2 ]] || { echo "error: --source-root requires an argument" >&2; exit 2; }
      SOURCE_ROOT="$2"; shift 2 ;;
    --help|-h)
      echo "Usage: $0 [--platform auto|claude-code|codex|gemini|antigravity|cursor|all] [--scope user|project|local] [--with-workstation] [--dry-run] [--source-root <dir>]"
      exit 0 ;;
    *)
      echo "error: unknown argument: $1" >&2; exit 2 ;;
  esac
done

case "$PLATFORM" in
  auto|claude-code|codex|gemini|antigravity|cursor|all) ;;
  *) echo "error: invalid platform: $PLATFORM (expected auto, claude-code, codex, gemini, antigravity, cursor, or all)" >&2; exit 2 ;;
esac

case "$SCOPE" in
  user|project|local) ;;
  *) echo "error: invalid scope: $SCOPE (expected user, project, or local)" >&2; exit 2 ;;
esac

ALL_PLATFORMS=(claude-code codex gemini antigravity cursor)

scope_base_dir() {
  case "$SCOPE" in
    user) printf '%s' "$HOME" ;;
    project|local) printf '%s' "$PWD" ;;
  esac
}

platform_dir() {
  local base
  base="$(scope_base_dir)"
  case "$1" in
    claude-code) printf '%s/.claude/skills' "$base" ;;
    codex) printf '%s/.codex/skills' "$base" ;;
    gemini) printf '%s/.gemini/skills' "$base" ;;
    antigravity) printf '%s/.agents/skills' "$base" ;;
    cursor) printf '%s/.cursor/skills' "$base" ;;
  esac
}

platform_present() {
  case "$1" in
    claude-code) command -v claude >/dev/null 2>&1 || [[ -d "$HOME/.claude" ]] ;;
    codex) command -v codex >/dev/null 2>&1 || [[ -d "$HOME/.codex" ]] ;;
    gemini) command -v gemini >/dev/null 2>&1 || [[ -d "$HOME/.gemini" ]] ;;
    antigravity) command -v agy >/dev/null 2>&1 || [[ -d "$HOME/.agents" ]] ;;
    cursor) command -v cursor >/dev/null 2>&1 || [[ -d "$HOME/.cursor" ]] ;;
  esac
}

REPO_SPECS=(
  "research-hub|https://github.com/WenyuChiou/research-hub.git|master|research-hub paper-summarize literature-triage-matrix notebooklm-brief-verifier zotero-library-curator gap-to-topic research-design-helper paper-memory-builder research-context-compressor research-project-orienter research-workflow-orchestrator research-hub-multi-ai"
  "academic-writing-skills|https://github.com/WenyuChiou/academic-writing-skills.git|main|academic-writing-skills paper-review"
  "zotero-skills|https://github.com/WenyuChiou/zotero-skills.git|master|zotero-skills"
  "codex-delegate|https://github.com/WenyuChiou/codex-delegate.git|master|codex-delegate"
  "antigravity-delegate|https://github.com/WenyuChiou/antigravity-delegate.git|master|antigravity-delegate"
)

print_env_check() {
  echo "[Environment Check]"
  if command -v git >/dev/null 2>&1; then
    echo "  git: OK ($(command -v git))"
  else
    echo "  git: MISSING (needed to clone skills without --source-root)"
  fi

  local py_cmd=""
  if command -v python3 >/dev/null 2>&1; then
    py_cmd="python3"
  elif command -v python >/dev/null 2>&1; then
    py_cmd="python"
  fi
  if [[ -n "$py_cmd" ]]; then
    local py_ver
    py_ver="$("$py_cmd" --version 2>&1 || true)"
    echo "  python: OK ($py_ver)"
  else
    echo "  python: MISSING (optional unless installing research-hub workstation)"
  fi

  if command -v research-hub >/dev/null 2>&1; then
    echo "  research-hub: OK ($(command -v research-hub))"
  else
    echo "  research-hub: NOT INSTALLED (optional CLI & UI; install via 'pip install -U research-hub-pipeline')"
  fi

  local detected=()
  for p in "${ALL_PLATFORMS[@]}"; do
    if platform_present "$p"; then
      detected+=("$p")
    fi
  done
  if ((${#detected[@]})); then
    echo "  ai-hosts: ${detected[*]}"
  else
    echo "  ai-hosts: none detected in PATH/HOME yet (auto mode defaults to codex + antigravity)"
  fi

  if ((DRY_RUN)); then
    echo "  zotero-api: [OPTIONAL] skipped probe in --dry-run (http://127.0.0.1:23119/api/)"
  else
    local zot_ok=0
    if command -v curl >/dev/null 2>&1; then
      if curl -fsS --max-time 1 "http://127.0.0.1:23119/api/users/0/items?limit=1" >/dev/null 2>&1; then
        zot_ok=1
      fi
    fi
    if ((zot_ok)); then
      echo "  zotero-api: [OPTIONAL] OK (local API responding on :23119)"
    else
      echo "  zotero-api: [OPTIONAL] offline (enable Zotero 7 local API only if syncing Zotero)"
    fi
  fi
}

resolve_targets() {
  TARGETS=()
  if [[ "$PLATFORM" == "all" ]]; then
    TARGETS=("${ALL_PLATFORMS[@]}")
  elif [[ "$PLATFORM" == "auto" ]]; then
    for p in "${ALL_PLATFORMS[@]}"; do
      if platform_present "$p"; then
        TARGETS+=("$p")
      fi
    done
    if ((${#TARGETS[@]} == 0)); then
      TARGETS=(codex antigravity)
    fi
  else
    TARGETS=("$PLATFORM")
  fi
}

print_env_check
resolve_targets
echo "[Target Platforms] ${TARGETS[*]}"

CLAUDE_MARKETPLACE_USED=0
COPY_TARGETS=()
for t in "${TARGETS[@]}"; do
  if [[ "$t" == "claude-code" && -z "$SOURCE_ROOT" ]]; then
    if ((DRY_RUN)) || command -v claude >/dev/null 2>&1; then
      CLAUDE_MARKETPLACE_USED=1
      if ((DRY_RUN)); then
        echo "[Dry Run] bash $SCRIPT_DIR/install-all.sh --scope $SCOPE --dry-run"
        bash "$SCRIPT_DIR/install-all.sh" --scope "$SCOPE" --dry-run
      else
        bash "$SCRIPT_DIR/install-all.sh" --scope "$SCOPE"
      fi
      continue
    fi
  fi
  COPY_TARGETS+=("$t")
done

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

if ((${#COPY_TARGETS[@]})); then
  if ((DRY_RUN)); then
    for t in "${COPY_TARGETS[@]}"; do
      dest_root="$(platform_dir "$t")"
      echo "[Dry Run] deploy 17 leaf skill folders -> $dest_root/<skill>/"
      for spec in "${REPO_SPECS[@]}"; do
        IFS='|' read -r slug url branch skills <<< "$spec"
        for sk in $skills; do
          if [[ -n "$SOURCE_ROOT" ]]; then
            echo "  copy $SOURCE_ROOT/$slug/skills/$sk -> $dest_root/$sk"
            if [[ "$slug" == "zotero-skills" && "$sk" == "zotero-skills" ]]; then
              echo "  copy $SOURCE_ROOT/zotero-skills/scripts -> $dest_root/zotero-skills/scripts"
            fi
          else
            echo "  install $slug ($branch) skills/$sk -> $dest_root/$sk"
            if [[ "$slug" == "zotero-skills" && "$sk" == "zotero-skills" ]]; then
              echo "  install zotero-skills ($branch) scripts/ -> $dest_root/zotero-skills/scripts"
            fi
          fi
        done
      done
    done
  else
    if [[ -n "$SOURCE_ROOT" ]]; then
      SRC_BASE="$SOURCE_ROOT"
    else
      if ! command -v git >/dev/null 2>&1; then
        echo "error: 'git' is required to fetch skills when --source-root is omitted" >&2
        exit 1
      fi
      TMP_CLONE_ROOT="$(mktemp -d)"
      SRC_BASE="$TMP_CLONE_ROOT"
      for spec in "${REPO_SPECS[@]}"; do
        IFS='|' read -r slug url branch skills <<< "$spec"
        echo "[Fetching] $slug ($branch)..."
        git clone --depth 1 --branch "$branch" "$url" "$SRC_BASE/$slug"
      done
    fi

    for t in "${COPY_TARGETS[@]}"; do
      dest_root="$(platform_dir "$t")"
      mkdir -p "$dest_root"
      CURRENT_STAGE_DIR="$dest_root/.staging-$$"
      rm -rf "$CURRENT_STAGE_DIR"
      mkdir -p "$CURRENT_STAGE_DIR"

      count=0
      staged_skills=()
      for spec in "${REPO_SPECS[@]}"; do
        IFS='|' read -r slug url branch skills <<< "$spec"
        for sk in $skills; do
          src_dir="$SRC_BASE/$slug/skills/$sk"
          if [[ ! -f "$src_dir/SKILL.md" ]]; then
            echo "error: missing SKILL.md at $src_dir" >&2
            exit 1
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
          staged_skills+=("$sk")
          count=$((count + 1))
        done
      done

      backup_root="$dest_root/.backups/$(date -u +%Y%m%dT%H%M%SZ)-$$"
      backed_up=0
      for sk in "${staged_skills[@]}"; do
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
      echo "[Deployed] $count skills -> $dest_root"
    done
  fi
fi

if ((WITH_WORKSTATION)); then
  PY_EXEC=""
  if command -v python3 >/dev/null 2>&1; then
    PY_EXEC="python3"
  elif command -v python >/dev/null 2>&1; then
    PY_EXEC="python"
  fi
  if ((DRY_RUN)); then
    echo "[Dry Run] ${PY_EXEC:-python3} -m pip install -U research-hub-pipeline"
    echo "[Dry Run] research-hub doctor"
    echo "[Note] Interactive connector onboarding ('research-hub setup') is left as a separate manual step."
  else
    if [[ -z "$PY_EXEC" ]]; then
      echo "error: python3 or python is required for --with-workstation" >&2
      exit 1
    fi
    "$PY_EXEC" -m pip install -U research-hub-pipeline
    research-hub doctor
    echo "[Next Step] Run 'research-hub setup' interactively to configure Zotero, Obsidian, or NotebookLM."
  fi
fi

if ((!DRY_RUN)); then
  echo "Done. Deployment complete for: ${TARGETS[*]}"
fi
