#!/usr/bin/env bash
set -euo pipefail
echo "== Artemis build environment check =="
command -v java >/dev/null || { echo "JDK not found"; exit 1; }
command -v gradle >/dev/null || { echo "Gradle not found"; exit 1; }
[[ -f settings.gradle.kts ]] || { echo "settings.gradle.kts missing"; exit 1; }
[[ -f app/build.gradle.kts ]] || { echo "app/build.gradle.kts missing"; exit 1; }
grep -q 'compileSdk = 37' app/build.gradle.kts || { echo "Expected compileSdk 37"; exit 1; }
grep -q 'minSdk = 28' app/build.gradle.kts || { echo "Expected minSdk 28"; exit 1; }
grep -q 'abiFilters.*arm64-v8a' app/build.gradle.kts || { echo "Expected ARM64-only ABI"; exit 1; }
grep -q 'versionCode = 5' app/build.gradle.kts || { echo "Unexpected versionCode"; exit 1; }
java_major="$(java -version 2>&1 | awk -F '[\".]' '/version/ {print $2; exit}')"
[[ "$java_major" == "21" ]] || echo "WARNING: CI target is JDK 21; current Java reports ${java_major:-unknown}."
echo "Project structure and Android build settings look consistent."
