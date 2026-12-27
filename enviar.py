#!/usr/bin/env python3
"""Envía un número de Radar Tech al correo propio.

Las credenciales salen de nas/.env.newsletter-radar, que solo contiene
GMAIL_USER + N8N_GMAIL_APP_PASSWORD (copiadas de nas/.env, que el usuario del
cron no puede leer). Si ya vienen en el entorno (run-nas.sh), mandan esas.

No envía dos veces el mismo número: logs/.ultimo-enviado guarda el último
enviado y solo se actualiza si el envío va bien. Si el número no es mayor,
sale con código 3 sin enviar. --reenviar se salta esa comprobación.

Uso:
  python3 enviar.py numero-001.html
  python3 enviar.py numero-001.html --dry-run
  python3 enviar.py numero-001.html --to otro@correo.com --asunto "..."
"""

from __future__ import annotations

import argparse
import os
import re
import smtplib
import ssl
import sys
from datetime import datetime
from email.message import EmailMessage
from email.utils import formatdate
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
ENV_CANDIDATOS = (
    Path("/workspace/nas/.env.newsletter-radar"),  # dentro del contenedor
    Path("/volume1/docker/agentes-ia/proyectos/nas/.env.newsletter-radar"),  # en el NAS
)
REGISTRO = RAIZ / "logs" / ".ultimo-enviado"
SIN_NUMERO_NUEVO = 3


def log(mensaje: str) -> None:
    ahora = datetime.now().astimezone().strftime("%Y-%m-%dT%H:%M:%S%z")
    print(f"{ahora} enviar: {mensaje}", flush=True)


def leer_registro() -> int:
    """Último número enviado. Si falta o está dañado, falla: mejor no enviar."""
    return int(REGISTRO.read_text(encoding="utf-8").strip())


def leer_env() -> dict[str, str]:
    datos: dict[str, str] = {}
    for ruta in ENV_CANDIDATOS:
        if not os.access(ruta, os.R_OK):
            continue
        for linea in ruta.read_text(encoding="utf-8").splitlines():
            linea = linea.strip()
            if not linea or linea.startswith("#") or "=" not in linea:
                continue
            clave, valor = linea.split("=", 1)
            datos[clave.strip()] = valor.strip().strip('"').strip("'")
    for clave in ("GMAIL_USER", "N8N_GMAIL_APP_PASSWORD"):
        if os.environ.get(clave):
            datos[clave] = os.environ[clave]
    return datos


def main() -> int:
    p = argparse.ArgumentParser(description="Envía un número de Radar Tech.")
    p.add_argument("html", help="Ruta al HTML del número")
    p.add_argument("--txt", help="Alternativa en texto plano (por defecto, el .txt hermano)")
    p.add_argument("--to", help="Destinatario (por defecto, GMAIL_USER)")
    p.add_argument("--asunto", default="Radar Tech · Nº 001 — Menos fuentes, mejores decisiones")
    p.add_argument("--dry-run", action="store_true", help="No envía: solo valida y muestra el resumen")
    p.add_argument("--reenviar", action="store_true", help="Permite repetir un número ya enviado")
    args = p.parse_args()

    html_path = Path(args.html)
    if not html_path.is_absolute():
        html_path = RAIZ / html_path
    if not html_path.exists():
        print(f"No existe: {html_path}", file=sys.stderr)
        return 2

    m = re.fullmatch(r"numero-(\d+)\.html", html_path.name)
    numero = m.group(1) if m else None
    ultimo = 0
    if numero:
        try:
            ultimo = leer_registro()
        except (OSError, ValueError) as e:
            log(f"ERROR: no se puede leer {REGISTRO} ({type(e).__name__}); no se envía")
            return 2
        if int(numero) <= ultimo and not args.reenviar:
            log(f"sin número nuevo (Nº {numero}; último enviado: Nº {ultimo:03d}); no se envía")
            return SIN_NUMERO_NUEVO
        if not args.dry_run and not os.access(REGISTRO, os.W_OK):
            log(f"ERROR: no se puede escribir {REGISTRO}; no se envía")
            return 2

    txt_path = Path(args.txt) if args.txt else html_path.with_suffix(".txt")
    if not txt_path.is_absolute():
        txt_path = RAIZ / txt_path
    if not txt_path.exists():
        print(f"No existe el texto plano: {txt_path}", file=sys.stderr)
        return 2

    env = leer_env()
    usuario = env.get("GMAIL_USER", "")
    clave = env.get("N8N_GMAIL_APP_PASSWORD", "")
    destino = args.to or usuario

    if not usuario or not clave:
        print("Faltan GMAIL_USER / N8N_GMAIL_APP_PASSWORD (nas/.env.newsletter-radar)", file=sys.stderr)
        return 2

    html = html_path.read_text(encoding="utf-8")
    texto = txt_path.read_text(encoding="utf-8")

    msg = EmailMessage()
    msg["Subject"] = args.asunto
    msg["From"] = usuario
    msg["To"] = destino
    msg["Date"] = formatdate(localtime=True)
    msg.set_content(texto, subtype="plain", charset="utf-8")
    msg.add_alternative(html, subtype="html", charset="utf-8")

    print(f"De:      {usuario}")
    print(f"Para:    {destino}")
    print(f"Asunto:  {args.asunto}")
    print(f"HTML:    {html_path} ({len(html):,} bytes)")
    print(f"Texto:   {txt_path} ({len(texto):,} bytes)")

    if args.dry_run:
        print("DRY-RUN: no se envía nada.")
        return 0

    contexto = ssl.create_default_context()
    with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=contexto, timeout=60) as smtp:
        smtp.login(usuario, clave)
        smtp.send_message(msg)
    print("Enviado.")
    if numero and int(numero) > ultimo:
        try:
            REGISTRO.write_text(f"{numero}\n", encoding="utf-8")
        except OSError as e:
            # Ya está enviado: devolver error haría que el cron lo repitiera mañana.
            log(f"AVISO: Nº {numero} enviado pero sin registrar ({type(e).__name__}); anótalo en {REGISTRO}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
