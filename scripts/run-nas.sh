#!/bin/sh
# Envía el último número de Radar Tech (el numero-*.html con el número más alto).
# Uso: ./scripts/run-nas.sh [--dry-run] [--to DESTINO]
# El cron entra a diario; scripts/cada-6-dias.sh decide si tocan 6 días.
# Solo usa stdlib: vale el python3 del sistema del NAS, sin venv.
# enviar.py sale con 3, sin enviar, si ese número ya consta como enviado.
# Fecha: 2026-11-21 · Cambio: 2026-12-26
set -eu
cd "$(dirname "$0")/.."
for f in "/volume1/docker/agentes-ia/proyectos/nas/.env.newsletter-radar" "/workspace/nas/.env.newsletter-radar"; do
    if [ -r "$f" ]; then
        set -a
        . "$f"
        set +a
        break
    fi
done
num=$(ls | sed -n 's/^numero-\([0-9][0-9]*\)\.html$/\1/p' | sort -n | tail -n 1)
if [ -z "$num" ]; then
    echo "No hay ningún numero-NNN.html" >&2
    exit 1
fi
ultimo="numero-$num.html"
exec python3 ./enviar.py "$ultimo" --asunto "Radar Tech · Nº $num" "$@"
