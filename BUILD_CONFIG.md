# Artemis Build Configuration — Rebuild 005

## Pinned toolchain
- JDK: Eclipse Temurin 21
- Gradle: 9.8.1 (`gradle/actions/setup-gradle@v4`)
- Android compile/target SDK: 37
- Android Build Tools: 36.0.0
- Minimum Android version: API 28 (Android 9)
- ABI: `arm64-v8a` only
- Java source/target: 17

## Dependency sources
The project uses Google Maven, Maven Central and Gradle Plugin Portal as declared in `settings.gradle.kts`. Gradle's dependency cache is retained by the setup action. The workflow does not silently substitute unknown third-party mirrors because that can introduce stale or untrusted artifacts.

Android SDK packages are installed with `sdkmanager`. The workflow tries `platforms;android-37.0` first and then `platforms;android-37`, logging the fallback and verifying that an API 37 `android.jar` exists.

## Network resilience
- Gradle dependency cache via `gradle/actions/setup-gradle@v4`.
- Up to three attempts for SDK package installation.
- Up to three attempts for `assembleDebug`.
- Explicit fallback between the two API 37 package identifiers.
- Clear failure if the source archive, Gradle project or SDK platform is missing.

## ZIP-only repository bootstrap
The workflow must already be committed at `.github/workflows/android.yml` for GitHub Actions to discover it. After that initial commit, it can find one `*SOURCE*.zip` archive, extract it, locate `settings.gradle.kts` and build. GitHub cannot execute a workflow that exists only inside an unextracted ZIP. Therefore, for the first setup, extract and commit this starter package, or commit the workflow and scripts separately before relying on a ZIP-only source repository.
