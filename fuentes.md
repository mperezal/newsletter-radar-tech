# Fuentes — inventario operativo

Dos capas: **foto** (anual, da contexto) y **pulso** (frecuente, da novedades).
La newsletter semanal se construye con el pulso; la foto se refresca cuando sale
cada informe.

## 1. Capa foto (anual)

| Fuente | Edición vigente (nov 2026) | Sale | Qué mide | Límite |
|---|---|---|---|---|
| [Stack Overflow Developer Survey](https://survey.stackoverflow.co/) | 2026 · 30.903 respuestas | verano | trabajo, IA, aprendizaje, comunidad | autoselección; sesgo de su comunidad |
| [GitHub Octoverse](https://octoverse.github.com/) | 2026 | octubre | actividad real en GitHub | telemetría, no opinión; en 2026 cambió método |
| [JetBrains DevEco](https://devecosystem.jetbrains.com/) | 2026 · 28.945 respuestas | noviembre | herramientas, IA, productividad | sesgo de usuarios JetBrains (corregido al 10 %) |
| [State of JS](https://stateofjs.com/) | 2025 | finales de año | ecosistema JS: uso y satisfacción | solo web/JS; muestra menor |
| [InfoQ Trends](https://www.infoq.com/infoq-trends-report/) | 2026 (IA/ML oct; cloud ago) | agosto–octubre | madurez tecnológica | juicio editorial, no datos de campo |

Opcional, si se quiere una segunda opinión de madurez:
[Thoughtworks Technology Radar](https://www.thoughtworks.com/radar) (abril y
octubre; sin RSS, se lee la página).

### Calendario observado en 2026

| Cuándo | Qué sale |
|---|---|
| abril | Thoughtworks Radar |
| julio | Stack Overflow Survey |
| agosto | InfoQ Cloud & DevOps |
| octubre | Octoverse · Thoughtworks Radar · InfoQ AI/ML (30 oct) |
| noviembre | JetBrains DevEco |
| diciembre | State of JS |

> Aviso: InfoQ ya no publica todo en enero. En 2026 escalonó sus informes
> (cloud en agosto, IA/ML en octubre). El calendario se revisa cada año.

## 2. Capa pulso (frecuente)

### Recomendadas (4)

| Fuente | Ritmo | Qué aporta | Coste | RSS |
|---|---|---|---|---|
| [TLDR Tech](https://tldr.tech/) | diario, 5 min | barrido de titulares | gratis | `https://tldr.tech/api/rss/tech` |
| [Ars Technica](https://arstechnica.com/) | varias al día | IA, seguridad, política tecnológica | gratis | `https://feeds.arstechnica.com/arstechnica/index` |
| [Simon Willison](https://simonwillison.net/) | 2–4/semana | IA aplicada, con código y sin hype | gratis | `https://simonwillison.net/atom/everything/` |
| [The Pragmatic Engineer](https://newsletter.pragmaticengineer.com/) | semanal | cómo trabajan las empresas, carrera | gratis + pago | `https://newsletter.pragmaticengineer.com/feed` |

### Útiles con pinzas (5)

| Fuente | Ritmo | Qué aporta | Coste | RSS |
|---|---|---|---|---|
| [MIT Technology Review](https://www.technologyreview.com/) | diario | contexto largo | mixto (muro de pago) | `https://www.technologyreview.com/feed/` |
| [InfoQ](https://www.infoq.com/) | diario | arquitectura empresarial, casos reales | gratis | `https://feed.infoq.com/` |
| [GitHub Blog](https://github.blog/) | 2–3/semana | Octoverse, cambios de plataforma, ingeniería | gratis | `https://github.blog/feed/` |
| [Hacker News](https://news.ycombinator.com/) | continuo | señal en tiempo real | gratis | `https://news.ycombinator.com/rss` |
| [Stack Overflow Blog](https://stackoverflow.blog/) | semanal | seguimiento del survey y de la comunidad | gratis | `https://stackoverflow.blog/feed/` |

### Solo con una pregunta delante

- [Hugging Face Daily Papers](https://huggingface.co/papers): investigación
  diaria. Sin RSS (devuelve 401); se lee la página.
- [arXiv cs.AI](https://arxiv.org/list/cs.AI/recent): el origen, sin filtro.
- [The Verge](https://www.theverge.com/) (`https://www.theverge.com/rss/index.xml`)
  y [Techmeme](https://www.techmeme.com/feed.xml): actualidad general; mucho
  volumen.

## 3. Reglas de la capa pulso

1. Ninguna fuente entra si no sustituye a otra: el presupuesto es de 4.
2. Lo de pago se resume solo con lo que se ve en abierto; nunca se salta el muro.
3. Un titular no es una noticia: hace falta la fuente primaria (informe, blog
   oficial, investigación) o se dice que no se ha podido comprobar.
4. Hacker News y arXiv no se leen: se consultan con una pregunta concreta.

## 4. Cómo se combinan

- **Semanal:** 2–3 noticias de la capa pulso + 1 dato de la foto, rotando las
  cinco fuentes anuales.
- **Mensual:** una lente (confianza, contexto, coste, empleo) aplicada a las
  noticias del mes.
- **Anual:** cuando sale un informe, número especial con la foto actualizada y
  comparación con la anterior, avisando si cambió la metodología.
