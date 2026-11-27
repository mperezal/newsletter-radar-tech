#!/bin/sh
# Envía el último número de Radar Tech (el numero-*.html más reciente).
# Uso: ./scripts/run-nas.sh [--dry-run] [--to DESTINO]
# El cron entra a diario; scripts/cada-6-dias.sh decide si tocan 6 días.
# Solo usa stdlib: vale el python3 del sistema del NAS, sin venv.
# Fecha: 2026-11-21
set -eu
cd "$(dirname "$0")/.."
if [ -f "/volume1/docker/opencode2/nas/.env" ]; then
    set -a
    . "/volume1/docker/opencode2/nas/.env"
    set +a
elif [ -f "/workspace/nas/.env" ]; then
    set -a
    . "/workspace/nas/.env"
    set +a
fi
ultimo=$(ls -t numero-*.html | head -n 1)
num=$(printf '%s' "$ultimo" | sed -n 's/^numero-\([0-9][0-9]*\)\.html$/\1/p')
exec python3 ./enviar.py "$ultimo" --asunto "Radar Tech · Nº $num" "$@"
