#!/usr/bin/env python3
"""Envía un número de Radar Tech al correo propio.

Las credenciales salen de nas/.env (única fuente de verdad):
GMAIL_USER + N8N_GMAIL_APP_PASSWORD. Vale en el contenedor
(/workspace/nas/.env) y en el NAS (/volume1/docker/opencode2/nas/.env);
si ya vienen en el entorno (run-nas.sh), mandan las del entorno.

Uso:
  python3 enviar.py numero-001.html
  python3 enviar.py numero-001.html --dry-run
  python3 enviar.py numero-001.html --to otro@correo.com --asunto "..."
"""

from __future__ import annotations

import argparse
import os
import smtplib
import ssl
import sys
from email.message import EmailMessage
from email.utils import formatdate
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
ENV_CANDIDATOS = (
    Path("/workspace/nas/.env"),  # dentro del contenedor
    Path("/volume1/docker/opencode2/nas/.env"),  # en el NAS
)


def leer_env() -> dict[str, str]:
    datos: dict[str, str] = {}
    for ruta in ENV_CANDIDATOS:
        if not ruta.exists():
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
    args = p.parse_args()

    html_path = Path(args.html)
    if not html_path.is_absolute():
        html_path = RAIZ / html_path
    if not html_path.exists():
        print(f"No existe: {html_path}", file=sys.stderr)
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
        print("Faltan GMAIL_USER / N8N_GMAIL_APP_PASSWORD (nas/.env)", file=sys.stderr)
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
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
