#!/usr/bin/env bash
# Shared signing path for both installable CI artifacts and GitHub Releases.
set -euo pipefail
umask 077
cd "$(dirname "$0")/.."
for name in ANDROID_KEYSTORE_BASE64 ANDROID_KEYSTORE_PASSWORD ANDROID_KEY_ALIAS ANDROID_KEY_PASSWORD; do
  if [[ -z "${!name:-}" ]]; then
    echo "::error::Secret ausente: $name. Nenhum APK debug será distribuído."
    exit 1
  fi
done
VERSION=$(sed -nE "s/.*versionName '([0-9]+\.[0-9]+\.[0-9]+)'.*/\1/p" app/build.gradle)
[[ "$VERSION" =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]]
TOOLS="${ANDROID_HOME:-${ANDROID_SDK_ROOT:?SDK não configurado}}/build-tools/36.0.0"
TEMP_DIR=$(mktemp -d "${RUNNER_TEMP:-${TMPDIR:-/tmp}}/uaiglass-sign.XXXXXX")
trap 'rm -rf "$TEMP_DIR"' EXIT
KEYSTORE="$TEMP_DIR/keystore.p12"
printf '%s' "$ANDROID_KEYSTORE_BASE64" | base64 --decode > "$KEYSTORE"
mkdir -p dist
APK="dist/UaiGlass-$VERSION.apk"
rm -f "$APK" "$APK.idsig"
"$TOOLS/zipalign" -f -p 4 app/build/outputs/apk/release/app-release-unsigned.apk "$TEMP_DIR/aligned.apk"
"$TOOLS/apksigner" sign --ks "$KEYSTORE" --ks-key-alias "$ANDROID_KEY_ALIAS" --ks-pass env:ANDROID_KEYSTORE_PASSWORD --key-pass env:ANDROID_KEY_PASSWORD --out "$TEMP_DIR/signed.apk" "$TEMP_DIR/aligned.apk"
"$TOOLS/apksigner" verify --verbose --print-certs "$TEMP_DIR/signed.apk"
"$TOOLS/zipalign" -c -p 4 "$TEMP_DIR/signed.apk"
mv "$TEMP_DIR/signed.apk" "$APK"
