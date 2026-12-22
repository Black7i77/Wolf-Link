#!/bin/sh
set -eu
cd "$(dirname "$0")"
mkdir -p build
chmod 755 package/usr/bin/wolf-link
dpkg-deb --root-owner-group -Zgzip -b package build/Wolf-Link-1.3.0-1.deb
