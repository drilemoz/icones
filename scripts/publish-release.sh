#!/usr/bin/env bash
# Publish the already-signed artifact; never regenerate the signing key.
set -euo pipefail
cd "$(dirname "$0")/.."
VERSION=$(sed -nE "s/.*versionName '([0-9]+\.[0-9]+\.[0-9]+)'.*/\1/p" app/build.gradle)
CODE=$(sed -nE 's/.*versionCode ([0-9]+);.*/\1/p' app/build.gradle)
[[ "$VERSION" =~ ^[0-9]+\.[0-9]+\.[0-9]+$ && "$CODE" =~ ^[0-9]+$ ]]
TAG="v$VERSION"
APK="dist/UaiGlass-$VERSION.apk"
test -s "$APK"
# Regenerate metadata from the exact downloaded artifact.
python3 scripts/release_metadata.py "$VERSION" "$CODE"
verify_public(){
  # Check the actual public URL used by the app, not only the artifact upload.
  tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
  base="https://github.com/$GITHUB_REPOSITORY/releases/download/$TAG"
  curl --fail --silent --show-error --location --retry 5 --retry-all-errors --retry-delay 3 --max-time 180 "$base/update.json" -o "$tmp/update.json"
  if [[ "$1" == new ]]; then cmp dist/update.json "$tmp/update.json"; fi
  curl --fail --silent --show-error --location --retry 5 --retry-all-errors --retry-delay 3 --max-time 180 "$base/UaiGlass-$VERSION.apk" -o "$tmp/UaiGlass-$VERSION.apk"
  python3 scripts/check-release-pair.py "$tmp/update.json" "$tmp/UaiGlass-$VERSION.apk" "$VERSION" "$CODE"
  if [[ "$flag" == true ]]; then
    curl --fail --silent --show-error --location --retry 5 --retry-all-errors --retry-delay 3 --max-time 60 "https://github.com/$GITHUB_REPOSITORY/releases/latest/download/update.json" -o "$tmp/latest.json"
    cmp "$tmp/update.json" "$tmp/latest.json"
  fi
}
# Existing published releases are immutable here. A draft from an interrupted
# upload can be resumed only when it belongs to the same commit.
if info=$(gh release view "$TAG" --json isDraft,targetCommitish,assets 2>/dev/null); then
  draft=$(jq -r .isDraft <<< "$info")
  if [[ "$draft" != true ]]; then
    latest=$(gh release view --json tagName --jq .tagName)
    flag=false
    if [[ "$latest" == "$TAG" ]]; then flag=true; fi
    verify_public existing
    echo "Release $TAG já publicada; arquivos conferidos. Não será sobrescrita."
    exit 0
  fi
  [[ "$(jq -r .targetCommitish <<< "$info")" == "$GITHUB_SHA" ]] || { echo '::error::Rascunho pertence a outro commit.'; exit 1; }
else
  if git ls-remote --exit-code --tags origin "refs/tags/$TAG" >/dev/null 2>&1; then
    echo "::error::Tag $TAG existe sem release correspondente. Confira a tag antes de publicar."
    exit 1
  fi
  gh release create "$TAG" --draft --target "$GITHUB_SHA" --title "Uai Glass $VERSION" --notes-file CHANGELOG.md
fi
gh release upload "$TAG" "$APK" dist/update.json --clobber
# Do not replace a more recent latest release on delayed/retried older builds.
latest=$(gh release view --json tagName --jq .tagName 2>/dev/null || true)
flag=true
if [[ "$latest" =~ ^v[0-9]+\.[0-9]+\.[0-9]+$ && "$latest" != "$TAG" ]]; then
  highest=$(printf '%s\n%s\n' "$latest" "$TAG" | sort -V | tail -1)
  if [[ "$highest" != "$TAG" ]]; then flag=false; fi
fi
gh release edit "$TAG" --draft=false --latest="$flag"
verify_public new
echo "Release $TAG publicada e validada."
