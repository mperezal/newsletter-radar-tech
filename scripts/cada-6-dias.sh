#!/bin/sh
# Puerta del cron: ejecuta el envío solo si han pasado 6 días desde el
# último envío correcto.
#
# El cron entra a diario y este script decide si toca enviar, para que la
# cadencia sea exacta de 6 días (un `*/6` en cron daría 1, 7, 13... y saltos
# de 1 día a fin de mes). Si el envío falla, el sello NO se toca y se
# reintenta al día siguiente.
#
# Si no hay número nuevo (run-nas.sh sale con 3), tampoco se toca: el número
# siguiente sale en el primer chequeo tras crearlo.
#
# Patrón copiado de ofertas-ia-langgraph/scripts/cada-4-dias.sh.
# Fecha: 2026-11-21 · Cambio: 2026-12-26
#
# Variables: DIAS_ENTRE_ENVIOS (6), más las de run-nas.sh (--dry-run, ...).
set -eu
DIR=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
STAMP="$DIR/logs/.ultima-ejecucion"
DIAS=${DIAS_ENTRE_ENVIOS:-6}

if [ -f "$STAMP" ]; then
    ultima=$(stat -c %Y "$STAMP" 2>/dev/null || echo 0)
    ahora=$(date +%s)
    transcurridos=$(( ahora - ultima ))
    # 2 h de margen: el sello se toca al terminar el envío, no al empezar, y sin
    # margen faltarían unos segundos y se iría al día siguiente.
    limite=$(( DIAS * 86400 - 7200 ))
    if [ "$transcurridos" -lt "$limite" ]; then
        echo "$(date '+%Y-%m-%dT%H:%M:%S%z') cada-$DIAS-dias: sin ejecutar (último envío hace $((transcurridos / 3600)) h)"
        exit 0
    fi
fi

rc=0
"$DIR/scripts/run-nas.sh" "$@" || rc=$?
if [ "$rc" -eq 3 ]; then
    exit 0
elif [ "$rc" -ne 0 ]; then
    exit "$rc"
fi
mkdir -p "$DIR/logs"
touch "$STAMP"
