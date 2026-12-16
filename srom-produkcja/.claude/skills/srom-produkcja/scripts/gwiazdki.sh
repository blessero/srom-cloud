#!/bin/sh
# Seat (or re-seat after a reflow) the asterisk notes of laid-out documents: indesign/srom_gwiazdki.jsx, headless.
#   sh gwiazdki.sh <backup dir> <file.indd> [<file.indd> …]
# Mac with InDesign. Each file is copied to the backup dir first and saved only on RESULT: OK; a file that is open in
# InDesign is refused (MB may be working in it). One file takes 0.5-2 min. Report next to the file: <name>_gwiazdki.txt.
H="$(cd "$(dirname "$0")/.." && pwd)"; B="$1"; shift 2>/dev/null
[ -n "$B" ] && [ -f "$1" ] || { echo "usage: gwiazdki.sh <backup dir> <file.indd> ..."; exit 2; }
APP="$(ls -d /Applications/Adobe\ InDesign*/Adobe\ InDesign*.app | tail -1)"; APP="$(basename "$APP" .app)"
mkdir -p "$B" || exit 2; RC=0
for f in "$@"; do
  f="$(cd "$(dirname "$f")" && pwd)/$(basename "$f")"; b="$B/$(basename "$f")"
  [ -e "$b" ] && { echo "!! backup exists, not overwritten: $b"; RC=1; continue; }
  cp -p "$f" "$b" || { RC=1; continue; }
  R="$(osascript -e "with timeout of 1500 seconds" \
    -e "tell application \"$APP\" to do script (POSIX file \"$H/indesign/srom_gwiazdki_run.jsx\") language javascript with arguments {\"$f\", \"$H/indesign/srom_gwiazdki.jsx\"}" \
    -e "end timeout" 2>&1)"
  echo "$R"; case "$R" in *"RESULT: OK"*"SAVED"*) ;; *) RC=1;; esac
done
exit $RC
