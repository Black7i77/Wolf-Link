#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
root="$PWD"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
ln -s "$root/package/usr/bin/wolf-link" "$work/app13.py"
cp tests/test_app.py "$work/"
cd "$work"
QT_QPA_PLATFORM=offscreen /usr/bin/python3 test_app.py
if [ "${1:-}" = "--screenshots" ]; then
  cp overview.png traffic.png "$root/docs/"
fi
