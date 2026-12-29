#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
DOTNET=${DOTNET:-$(command -v dotnet || echo $HOME/.dotnet/dotnet)}
mkdir -p results
python3 probes/probe.py cases.json > results/python.json
node probes/probe.mjs cases.json > results/node.json
(cd probes/go && go run . ../../cases.json) > results/go.json
$DOTNET run --project probes/dotnet -v q -- cases.json > results/dotnet.json
python3 render.py
