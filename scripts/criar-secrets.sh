#!/usr/bin/env bash
# Execute apenas no seu computador confiável; guarde a chave e a senha fora do Git.
set -euo pipefail
umask 077
DEST="${1:-$HOME/.uaiglass-signing}"
mkdir -p "$DEST"
chmod 700 "$DEST"
if [[ -e "$DEST/uaiglass-release.p12" || -e "$DEST/secrets.txt" ]]; then
  echo 'Já existe uma chave ou arquivo de secrets. Não gere outra para o mesmo app.' >&2
  exit 1
fi
PASS=$(openssl rand -hex 24)
export UAI_KEY_PASSWORD="$PASS"
keytool -genkeypair -storetype PKCS12 -keystore "$DEST/uaiglass-release.p12" -alias uaiglass -keyalg RSA -keysize 3072 -validity 10000 -dname 'CN=AL Sistemas, O=AL Sistemas, C=BR' -storepass:env UAI_KEY_PASSWORD -keypass:env UAI_KEY_PASSWORD
{
  printf 'ANDROID_KEYSTORE_BASE64='; base64 < "$DEST/uaiglass-release.p12" | tr -d '\n'; printf '\n'
  printf 'ANDROID_KEYSTORE_PASSWORD=%s\nANDROID_KEY_ALIAS=uaiglass\nANDROID_KEY_PASSWORD=%s\n' "$PASS" "$PASS"
} > "$DEST/secrets.txt"
unset PASS UAI_KEY_PASSWORD
printf 'Chave e secrets criados em %s (não envie estes arquivos ao Git).\n' "$DEST"
