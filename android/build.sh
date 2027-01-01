#!/bin/bash
# Gradle 없이 SDK 도구만으로 만든다.  JAVA_HOME, ANDROID_HOME, READIE_URL(자기 Claude 웹앱 주소) 필요 → out/Readie.apk
set -e; case "$READIE_URL" in https://claude.ai/*) ;; *) echo "READIE_URL 에 자기 웹앱 주소(https://claude.ai/…)를 넣어 주세요."; exit 1;; esac
 cd "$(dirname "$0")"; BT="$ANDROID_HOME/build-tools/35.0.0"; J="$ANDROID_HOME/platforms/android-35/android.jar"; X=; [ -f "$BT/aapt2.exe" ] && X=.exe
H="$HOME"; command -v cygpath >/dev/null && H="$(cygpath -m "$HOME")"   # Git Bash 경로를 윈도우 도구가 읽게
rm -rf out; mkdir -p out/c out/src; for f in src/io/github/bnow0806/readie/*.java; do sed "s#@READIE_URL@#$READIE_URL#" "$f" > "out/src/$(basename "$f")"; done
 KEY="$H/.readie-sign/launcher.jks"; PW="$H/.readie-sign/launcher.pass"
if [ ! -f "$KEY" ]; then mkdir -p "$H/.readie-sign"; "$JAVA_HOME/bin/keytool" -genkeypair -alias readie -keyalg RSA -keysize 2048 -validity 20000 -dname CN=Readie -keystore "$KEY" -storepass "$(head -c 18 /dev/urandom | base64 | tr -d '/+=' | tee "$PW")"; fi
"$BT/aapt2$X" compile --dir res -o out/res.zip
"$BT/aapt2$X" link -o out/a.apk -I "$J" --manifest AndroidManifest.xml out/res.zip
"$JAVA_HOME/bin/javac" -encoding UTF-8 -source 11 -target 11 -nowarn -classpath "$J" -d out/c out/src/*.java
"$JAVA_HOME/bin/java" -cp "$BT/lib/d8.jar" com.android.tools.r8.D8 --min-api 26 --lib "$J" --output out out/c/io/github/bnow0806/readie/*.class
(cd out && "$JAVA_HOME/bin/jar" uf a.apk classes.dex)
"$BT/zipalign$X" -f 4 out/a.apk out/b.apk
"$JAVA_HOME/bin/java" -jar "$BT/lib/apksigner.jar" sign --ks "$KEY" --ks-pass "file:$PW" --out out/Readie.apk out/b.apk
"$JAVA_HOME/bin/java" -jar "$BT/lib/apksigner.jar" verify --verbose out/Readie.apk | head -4; ls -la out/Readie.apk
