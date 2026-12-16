#!/bin/sh
# Construit « Logiciel de soutien.exe » (Windows 64 bits) ; nécessite Go.
set -e
cd "$(dirname "$0")"
rm -rf app && mkdir app
cp -R ../../index.html ../../app ../../data ../../vendor ../../ressources ../../LISEZMOI.md app/
[ -f go.mod ] || go mod init lanceur >/dev/null 2>&1
GOOS=windows GOARCH=amd64 CGO_ENABLED=0 go build -trimpath -ldflags "-s -w -H windowsgui" -o "../../Logiciel de soutien.exe" .
rm -rf app
echo "OK : Logiciel de soutien.exe"
