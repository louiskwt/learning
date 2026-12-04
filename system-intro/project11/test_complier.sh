#!/usr/bin/env bash
# Compare this project's Jack→VM output to the official nand2tetris JackCompiler.
#
# Layout:
#   ../nand2tetris-tools/   official tools (JackCompiler, TextComparer, VMEmulator)
#   ./expected/<Prog>/      golden .vm from the official compiler
#   ./<Prog>/               your .jack sources + .vm from jack_complier.py
#
# Usage:
#   ./test_complier.sh              compile all + compare to expected/
#   ./test_complier.sh Seven        compile/compare one program
#   ./test_complier.sh --regen      rebuild expected/ with official JackCompiler
#   ./test_complier.sh --compile-only
#
# Note: TextComparer is exact. Different label names (WHILE_EXP0 vs WHILE_EXP_0)
# or if-translation styles (IF_TRUE vs not+IF_FALSE) will FAIL even when the
# VM is semantically fine. Use the VM emulator for those:
#   ../nand2tetris-tools/VMEmulator.sh
# then File → Load Program → pick a folder like Seven/

set -euo pipefail

ROOT="$(cd "$(dirname "$0")" && pwd)"
TOOLS="$(cd "$ROOT/../nand2tetris-tools" && pwd)"
EXPECTED="$ROOT/expected"
OFFICIAL_SRC="${NAND2TETRIS_PROJECTS:-$HOME/Downloads/nand2tetris/projects/11}"
STUDENT_COMPILER=(python3 "$ROOT/jack_complier.py")

PROGRAMS=(Seven ConvertToBin Square Average ComplexArrays Pong)

die() { echo "error: $*" >&2; exit 1; }

need_tools() {
  [[ -x "$TOOLS/JackCompiler.sh" ]] || die "missing $TOOLS/JackCompiler.sh"
  [[ -x "$TOOLS/TextComparer.sh" ]] || die "missing $TOOLS/TextComparer.sh"
}

regen_expected() {
  need_tools
  [[ -d "$OFFICIAL_SRC" ]] || die "official project 11 not found at $OFFICIAL_SRC"
  echo "Regenerating expected/ from official JackCompiler…"
  rm -rf "$EXPECTED"
  mkdir -p "$EXPECTED"
  for prog in "${PROGRAMS[@]}"; do
    src="$OFFICIAL_SRC/$prog"
    [[ -d "$src" ]] || die "missing $src"
    mkdir -p "$EXPECTED/$prog"
    cp "$src"/*.jack "$EXPECTED/$prog/"
    "$TOOLS/JackCompiler.sh" "$EXPECTED/$prog"
  done
  echo "Wrote golden VM under $EXPECTED"
}

compile_one() {
  local prog="$1"
  local dir="$ROOT/$prog"
  [[ -d "$dir" ]] || die "missing program dir $dir"
  echo "→ compiling $prog"
  "${STUDENT_COMPILER[@]}" "$dir"
}

# Prints PASS/FAIL lines; returns number of failures via global LAST_FAILS
compare_one() {
  local prog="$1"
  local fail=0
  local golden vm base out

  shopt -s nullglob
  local files=("$EXPECTED/$prog"/*.vm)
  shopt -u nullglob
  [[ ${#files[@]} -gt 0 ]] || die "no golden .vm in $EXPECTED/$prog (run: $0 --regen)"

  for golden in "${files[@]}"; do
    base="$(basename "$golden")"
    vm="$ROOT/$prog/$base"
    if [[ ! -f "$vm" ]]; then
      echo "  FAIL  $prog/$base (missing student output)"
      fail=$((fail + 1))
      continue
    fi
    if out="$("$TOOLS/TextComparer.sh" "$golden" "$vm" 2>&1)"; then
      echo "  PASS  $prog/$base"
    else
      echo "  FAIL  $prog/$base"
      # TextComparer glues tokens; show a readable diff tip
      echo "        first mismatch (golden vs yours):"
      echo "        $out" | sed 's/^/        /'
      fail=$((fail + 1))
    fi
  done
  LAST_FAILS=$fail
}

MODE="all"
TARGET=""
case "${1:-}" in
  --regen) MODE="regen" ;;
  --compile-only) MODE="compile" ;;
  --help|-h)
    sed -n '2,22p' "$0"
    exit 0
    ;;
  "")
    MODE="all"
    ;;
  *)
    TARGET="$1"
    MODE="one"
    ;;
esac

need_tools

case "$MODE" in
  regen)
    regen_expected
    exit 0
    ;;
  compile)
    for prog in "${PROGRAMS[@]}"; do compile_one "$prog"; done
    exit 0
    ;;
esac

total_fail=0
total_files=0

if [[ "$MODE" == "one" ]]; then
  compile_one "$TARGET"
  compare_one "$TARGET"
  total_fail=$LAST_FAILS
else
  for prog in "${PROGRAMS[@]}"; do
    compile_one "$prog"
    compare_one "$prog"
    total_fail=$((total_fail + LAST_FAILS))
  done
fi

echo
if [[ "$total_fail" -eq 0 ]]; then
  echo "All compared .vm files matched expected/ exactly."
else
  echo "$total_fail file(s) differed from expected/ (exact TextComparer)."
  echo "If only labels / if-goto style differ, run in the VM emulator:"
  echo "  $TOOLS/VMEmulator.sh"
  exit 1
fi
