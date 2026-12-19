#!/bin/bash
set -e
cd ~/workspace/tb371fc-setup-apk
TOOLS=~/workspace/muse-runner/tools
export JAVA_HOME=$TOOLS/jdk-17.0.21.1+2
export PATH=$JAVA_HOME/bin:$PATH
BT=$TOOLS/android-sdk/build-tools/34.0.0
AJ=$TOOLS/android-sdk/platforms/android-34/android.jar
JAVA=$TOOLS/jdk-17.0.21.1+2/bin/java
JAVAC=$TOOLS/jdk-17.0.21.1+2/bin/javac
KEYTOOL=$TOOLS/jdk-17.0.21.1+2/bin/keytool
rm -rf build && mkdir -p build/classes build/dex
$BT/aapt2 link -o build/unsigned.apk -I $AJ --manifest AndroidManifest.xml -A assets --min-sdk-version 26 --target-sdk-version 34
$JAVAC -cp $AJ -d build/classes src/ca/marko/tb371fcsetup/MainActivity.java
$BT/d8 --lib $AJ --output build/dex build/classes/ca/marko/tb371fcsetup/*.class
cd build && zip -q unsigned.apk -j dex/classes.dex && cd ..
$BT/zipalign -f 4 build/unsigned.apk build/aligned.apk
if [ ! -f build/debug.keystore ]; then
  $KEYTOOL -genkeypair -keystore build/debug.keystore -alias androiddebugkey -keyalg RSA -keysize 2048 -validity 10000 -storepass android -keypass android -dname "CN=TB371FC Setup,O=Marko,C=CA"
fi
$BT/apksigner sign --ks build/debug.keystore --ks-pass pass:android --key-pass pass:android --out TB371FC-Exact-Setup-v1.0.apk build/aligned.apk
$BT/apksigner verify --verbose TB371FC-Exact-Setup-v1.0.apk
ls -lh TB371FC-Exact-Setup-v1.0.apk
sha256sum TB371FC-Exact-Setup-v1.0.apk
