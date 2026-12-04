# Android WebView App - Project Structure & Build Guide

## Complete Project Layout

```
my-webview-app/
├── app/
│   ├── build.gradle              ← app-build.gradle template
│   ├── proguard-rules.pro        ← empty file
│   └── src/main/
│       ├── AndroidManifest.xml   ← AndroidManifest.xml template
│       ├── assets/               ← COPY YOUR PWA FILES HERE
│       │   ├── index.html
│       │   ├── manifest.json
│       │   ├── sw.js
│       │   └── icon-192.png
│       ├── java/com/YOUR/PACKAGE/
│       │   └── MainActivity.java ← MainActivity.java template
│       └── res/
│           ├── values/
│           │   ├── strings.xml   ← <string name="app_name">Name</string>
│           │   └── colors.xml    ← basic colors
│           ├── xml/
│           │   └── network_security_config.xml ← allows cleartext
│           └── mipmap-*/
│               └── ic_launcher.png ← copy icon-192.png for all densities
├── build.gradle                  ← root build.gradle (see below)
├── settings.gradle               ← rootProject.name + include ':app'
├── gradle.properties             ← jvmargs + androidX
├── gradlew                       ← gradle wrapper script (chmod +x)
└── gradle/wrapper/
    ├── gradle-wrapper.jar        ← download from gradle GitHub
    └── gradle-wrapper.properties ← distributionUrl=gradle-8.0
```

## Root build.gradle

```groovy
buildscript {
    repositories { google(); mavenCentral() }
    dependencies { classpath 'com.android.tools.build:gradle:8.1.0' }
}
allprojects { repositories { google(); mavenCentral() } }
task clean(type: Delete) { delete rootProject.buildDir }
```

## settings.gradle

```groovy
pluginManagement { repositories { google(); mavenCentral(); gradlePluginPortal() } }
dependencyResolutionManagement {
    repositoriesMode.set(RepositoriesMode.PREFER_SETTINGS)
    repositories { google(); mavenCentral() }
}
rootProject.name = "MyWebViewApp"
include ':app'
```

**⚠️ Gradle 8 repository mode**: Use `PREFER_SETTINGS` (not `FAIL_ON_PROJECT_REPOS`). Gradle 8.0 has no `PREFER_PROJECT_REPOS` option — it doesn't exist. If you keep `FAIL_ON_PROJECT_REPOS`, remove the `allprojects { repositories {} }` block from root `build.gradle`.

## Build Commands

### Option 1: Docker (recommended on Parrot OS when Gradle works)

```bash
export DOCKER_HOST=unix:///var/run/docker.sock
docker run --rm -v /path/to/project:/project -w /project \
  thyrlian/android-sdk:latest \
  bash -c "yes | sdkmanager 'platforms;android-30' 'build-tools;30.0.3' 2>&1 | tail -3 && ./gradlew assembleDebug --no-daemon 2>&1 | tail -40"
```

APK output: `app/build/outputs/apk/debug/app-debug.apk`

**First-run note**: SDK manager download + unzip takes 5-10 min on HDD. Subsequent runs reuse Docker cache only if the same container persists — `docker run --rm` removes it each time. To avoid re-downloading, install SDK natively (Option 3).

### Option 2: Native Gradle (if Android SDK installed)

```bash
export ANDROID_HOME=/path/to/android-sdk
./gradlew assembleDebug
```

### Option 3: Native SDK Install (Parrot OS, avoids Docker overhead)

```bash
# Download command line tools
mkdir -p /tmp/android-sdk/cmdline-tools
curl -sL -o /tmp/cmdline-tools.zip "https://dl.google.com/android/repository/commandlinetools-linux-9477386_latest.zip"
unzip -q /tmp/cmdline-tools.zip -d /tmp/android-sdk/cmdline-tools/
mv /tmp/android-sdk/cmdline-tools/cmdline-tools /tmp/android-sdk/cmdline-tools/latest

# Install platform + build-tools
export ANDROID_HOME=/tmp/android-sdk
yes | $ANDROID_HOME/cmdline-tools/latest/bin/sdkmanager --sdk_root=$ANDROID_HOME \
  "platforms;android-33" "build-tools;30.0.3"

# Create local.properties for Gradle to find SDK
echo "sdk.dir=$ANDROID_HOME" > /my/project/local.properties

# Build — use Java 17, NOT Java 25+
export JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64
export PATH=$JAVA_HOME/bin:$PATH
./gradlew assembleDebug --no-daemon
```

**⚠️ Critical version constraints**:
- **Java**: Gradle 8.0 supports max Java 20. Java 25 (major version 69) fails with `Unsupported class file major version 69`. Use Java 17 (`/usr/lib/jvm/java-17-openjdk-amd64`). Check with `java -version`.
- **compileSdk**: Dependencies may require >= 33. Use `platforms;android-33` not 30 for modern apps.
- **local.properties**: `ANDROID_HOME` env var alone is insufficient for Gradle 8+. Create `local.properties` with `sdk.dir=/path/to/android-sdk`.
- **SDK persistence**: `/tmp` is cleared on reboot. Download SDK tools and install platforms each session. Or move to `$HOME/android-sdk` for persistence.
- **First build slow**: sdkmanager download + unzip of platform files takes 5-10 min on HDD. Progress stalls at ~77% during resource file extraction — this is normal, do not interrupt.

### Option 4: Manual APK Build (no Gradle, when Gradle is broken/blocked)

Use this when Gradle fails due to permission issues, network issues, or user denial.

```bash
export ANDROID_HOME=/tmp/android-sdk
export BUILD_TOOLS=$ANDROID_HOME/build-tools/30.0.3
export PLATFORM=$ANDROID_HOME/platforms/android-30
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64
export PATH=$JAVA_HOME/bin:$BUILD_TOOLS:$PATH

PROJECT=/path/to/project
OUT=$PROJECT/build_out
rm -rf $OUT && mkdir -p $OUT/gen $OUT/obj $OUT/apk

# 1. Compile resources
aapt2 compile --dir $PROJECT/app/src/main/res -o $OUT/res.zip

# 2. Link base APK
aapt2 link --proto-format -o $OUT/apk/app.apk \
  -I $PLATFORM/android.jar \
  --manifest $PROJECT/app/src/main/AndroidManifest.xml \
  --java $OUT/gen \
  $OUT/res.zip

# 3. Compile Java sources
javac -source 1.8 -target 1.8 \
  -cp $PLATFORM/android.jar \
  -d $OUT/obj \
  $PROJECT/app/src/main/java/com/pkg/dashboard/MainActivity.java

# 4. Convert to DEX
d8 --min-api 21 --output $OUT/apk/ $OUT/obj/com/pkg/dashboard/*.class

# 5. Add DEX into APK
cd $OUT/apk
unzip -o app.apk -d extracted/
cp classes.dex extracted/
cd extracted && zip -r ../app_unsigned.apk . && cd ..

# 6. Zipalign
zipalign -f 4 app_unsigned.apk app_aligned.apk

# 7. Generate debug keystore (once)
keytool -genkeypair -v \
  -keystore $PROJECT/debug.keystore \
  -storepass android -alias androiddebugkey -keypass android \
  -keyalg RSA -keysize 2048 -validity 10000 \
  -dname "CN=Android Debug,O=Android,C=US"

# 8. Sign
apksigner sign --ks $PROJECT/debug.keystore \
  --ks-pass pass:android --key-pass pass:android \
  --ks-key-alias androiddebugkey app_aligned.apk

# Result: app_aligned.apk (installable)
```

APK output: `build_out/app_aligned.apk`

## Customization Checklist

1. Replace `com.YOUR.PACKAGE` with your package name (in build.gradle namespace + AndroidManifest + Java package)
2. Replace `YOUR_APP_NAME` with your app name
3. Copy PWA files into `app/src/main/assets/`
4. Copy icon into all `mipmap-*` directories as `ic_launcher.png`
5. Adjust `compileSdk` / `targetSdk` as needed (30 = fast build, 34 = latest)
6. If loading remote URL instead of local, change `APP_URL` in MainActivity.java

## Offline Data Strategy

If your PWA fetches JSON data from an API:
- **Option A (Recommended)**: Embed data as JS variable — convert `data.json` to `data.js` with `window.EMBEDDED_DATA = {...}`, add `<script src="data.js"></script>` to HTML, modify `fetchData()` to use embedded data first. Bundles 1-2MB into APK with zero network needed.
- **Option B**: Bundle `data.json` in assets and load via `file:///android_asset/data.json` — requires fetch() to work with file:// URLs (may need `setAllowFileAccessFromFileURLs(true)` in WebSettings, already in template).
- **Option C**: Run a local server and point WebView to `http://10.0.2.2:PORT` (Android emulator) or device IP (real device).
- **Option D**: WebView connects to your live server (requires internet).

### Offline Data Embedding — Step by Step

```bash
# 1. Convert JSON to JS embed
python3 -c "
import json
d = open('dashboard_data.json').read()
open('data.js', 'w').write('window.EMBEDDED_DATA = ' + d + ';')
print('data.js created:', len(d), 'bytes')
"

# 2. Copy to Android assets
cp data.js app/src/main/assets/

# 3. Add to index.html <head>:
# <script src="data.js"></script>

# 4. Modify fetchData() in index.html:
# async function fetchData() {
#   if (window.EMBEDDED_DATA) {
#     updateDashboard(window.EMBEDDED_DATA);
#   } else {
#     const resp = await fetch('dashboard_data.json');
#     const data = await resp.json();
#     updateDashboard(data);
#   }
# }
```

## Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| `Permission denied` on `.gradle/8.0/checksums/checksums.lock` | Docker ran as root, created `.gradle/` owned by root | `rm -rf .gradle` then retry, or `sudo chown -R $(whoami) .gradle/` |
| `gradlew: No such file or directory` | Heredoc failed on btrfs, file not actually created | Use Python to create: `python3 -c "open('gradlew','w').write(...); os.chmod('gradlew',0o755)"` |
| `gradle.properties` empty after write_file | btrfs subvolume write issue | Use `printf '...' > file` or Python `open().write()` |
| `aapt2 compile` fails with resource errors | Missing `res/values/strings.xml` or invalid XML | Ensure all required res files exist (strings.xml, colors.xml, network_security_config.xml) |
| WebView shows blank page | JS error or file not found in assets | Check `adb logcat` for WebView errors; verify assets with `unzip -l app.apk` |
| `d8` produces no output | Java compilation failed silently | Check `javac` output for errors; ensure `-source 1.8 -target 1.8` for compatibility |
| `apksigner` fails with keystore error | Keystore not created or wrong password | Use `keytool` to create debug.keystore first; default password is `android` |
| `Unsupported class file major version 69` | Gradle 8.0 incompatible with Java 25 | Set `JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64` and use that Java |
| `SDK location not found` even with ANDROID_HOME set | Gradle 8 ignores ANDROID_HOME in some configs | Create `local.properties` with `sdk.dir=/path/to/android-sdk` |
| `Could not determine the dependencies of null` | Missing build tools or compileSdk mismatch | Install correct platform: `sdkmanager "platforms;android-33"` |
| `Build was configured to prefer settings repositories over project repositories but repository was added by build file` | Gradle 8 repository mode conflict | Use `PREFER_SETTINGS` in settings.gradle and remove `allprojects { repositories {} }` from build.gradle |
