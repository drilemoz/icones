#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
output=$(mktemp -d)
trap 'rm -rf "$output"' EXIT
javac -encoding UTF-8 --release 17 -d "$output" app/src/main/java/alsistemas/uaiglass/DiagnosticReport.java scripts/tests/DiagnosticReportTest.java
java -cp "$output" alsistemas.uaiglass.DiagnosticReportTest
