# Radar Tech — newsletter de fuentes técnicas

Newsletter de autoconsumo: un correo semanal con lo que de verdad mueve el
criterio técnico. **Sin contenido de L&D** (Learning Guild, Bersin, ADL,
xAPI, IEEE LTSC… quedan fuera a propósito).

## Qué hay aquí

| Fichero | Para qué |
|---|---|
| `encabezado-general.md` | La cabecera fija: se repite igual cada semana, solo cambia al renovarse una foto anual |
| `foto-general-2026-11.md` | La foto completa con las 6 señales (noviembre 2026) |
| `fuentes.md` | Inventario de fuentes foto + pulso con RSS y calendario |
| `numero-001.html` | Nº 001: el mapa de fuentes (enviado 2026-11-21) |
| `numero-001.txt` | Alternativa en texto plano del Nº 001 |
| `numero-002.html` | Nº 002: cabecera fija + 4 novedades de las herramientas (enviado 2026-11-21) |
| `numero-002.txt` | Alternativa en texto plano del Nº 002 |
| `enviar.py` | Envía el número por Gmail SMTP con las credenciales de `nas/.env.newsletter-radar`; no repite un número ya enviado |

El Nº 001 es el mapa de fuentes: madurez (InfoQ, Thoughtworks, CNCF,
Gartner/Forrester), pulso real (Stack Overflow, State of JS/CSS, JetBrains,
Octoverse), semanal (Pragmatic Engineer, Simon Willison, TLDR + Import AI,
HN + MIT TR/Ars) e investigación (HF Daily Papers, arXiv), más el filtro de
tres y la rutina de 60 minutos del viernes.

## Enviar

Envío manual (también lo usa el cron del NAS). Si va bien, anota el número en
`logs/.ultimo-enviado`; un número que ya consta no se envía (código 3) salvo
con `--reenviar`:

```bash
cd /workspace/proyectos-generales/newsletter-radar-tech
/workspace/.python/versions/cpython-3.12.15-linux-x86_64-gnu/bin/python3 enviar.py numero-003.html
```

## Cron cada 6 días (NAS)

Instalado el 2026-11-21. Doc: `nas/docs/newsletter-radar-tech.md`,
plantilla: `nas/templates/cron.d-newsletter-radar`.

- El cron entra a diario a las 07:05; `scripts/cada-6-dias.sh` solo envía si
  pasaron 6 días (con 2 h de margen) desde el sello `logs/.ultima-ejecucion`.
- Envía el `numero-*.html` con el número más alto (cuando haya Nº 003, lo coge solo).
- Si no hay número nuevo, no envía y lo dice en el log. El sello no se renueva:
  el siguiente número sale en el primer chequeo tras crearlo.
- Primer envío automático: **2026-11-27 07:05**.

Ensayo sin enviar:

```bash
/workspace/.python/versions/cpython-3.12.15-linux-x86_64-gnu/bin/python3 enviar.py numero-001.html --dry-run --reenviar
```

Credenciales: `GMAIL_USER` y `N8N_GMAIL_APP_PASSWORD` de `nas/.env.newsletter-radar`. Destino
por defecto, el mismo buzón; se puede cambiar con `--to`.

## Hacer el Nº 002

1. Copiar `numero-001.html`/`.txt` a `numero-002.*`.
2. Cambiar masthead (número y fecha) y sustituir las secciones por las
   lecturas de la semana: 3–5 entradas, cada una con «qué es» y «qué decisión
   cambia». Nada que no cambie una decisión entra.
3. Actualizar `--asunto` en la llamada si hace falta.
4. `--dry-run`, revisar, enviar.

Cadencia prevista: viernes. Si en el Nº 003 no aporta, se deja morir.
