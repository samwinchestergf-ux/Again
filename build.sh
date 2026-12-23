#!/usr/bin/env bash
set -euo pipefail
command -v gradle >/dev/null || { echo "Gradle 9.8.1 must be installed by CI or locally."; exit 1; }
for attempt in 1 2 3; do
  echo "assembleDebug attempt ${attempt}/3"
  if gradle --no-daemon --stacktrace --max-workers=1 assembleDebug; then
    apk="$(find app/build/outputs/apk/debug -maxdepth 1 -type f -name '*.apk' -print -quit)"
    [[ -n "$apk" ]] || { echo "Build returned success but APK was not found."; exit 1; }
    echo "APK created: $apk"
    exit 0
  fi
  if [[ "$attempt" -lt 3 ]]; then
    echo "Build failed; retrying after possible transient repository/network failure."
    sleep $((attempt * 15))
  fi
done
echo "Build failed after 3 attempts."
exit 1
