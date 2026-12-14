#!/bin/sh
# srom-przeglad-skladu: run one hands-on step on the _CODE copy with a time limit.
#   sh indd_run.sh <body.jsx> <file_CODE.indd> [spec.json]
# The body ends with doc.save() and log.join("\n"). One step per call; never two calls at once.
H="$(cd "$(dirname "$0")" && pwd)"; B="$1"; I="$2"; J="${3:-}"
[ -f "$B" ] && [ -f "$I" ] || { echo "usage: indd_run.sh <body.jsx> <file_CODE.indd> [spec.json]"; exit 2; }
T="$(mktemp -t indd_step).jsx"; cat "$H/indd_head.jsx" "$B" > "$T"
APP="$(ls -d /Applications/Adobe\ InDesign*/Adobe\ InDesign*.app | tail -1)"; APP="$(basename "$APP" .app)"
osascript -e "with timeout of 240 seconds" \
  -e "tell application \"$APP\" to do script (POSIX file \"$T\") language javascript with arguments {\"$I\", \"$J\"}" \
  -e "end timeout" 2>&1
RC=$?; rm -f "$T"
[ $RC -ne 0 ] && echo "STEP FAILED or timed out: InDesign may still be busy. Check it (ps, a short 'get name of documents') before the next step; if it hangs, MB force-quits and the copy is reverted to its last save."
exit $RC
