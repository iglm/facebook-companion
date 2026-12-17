# facebook-companion

**Idiomas / Languages:** [Español](README.md) · [English](README.en.md) · [中文（简体）](README.zh-CN.md) · [Português](README.pt.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Русский](README.ru.md) · [हिन्दी](README.hi.md)

![facebook-companion](assets/hero.svg)

![Licencia MIT](https://img.shields.io/badge/licencia-MIT-green)
![Python](https://img.shields.io/badge/python-3.11%2B-blue)
![Alcance](https://img.shields.io/badge/alcance-solo%20enlace%20compartido-orange)
![Credenciales](https://img.shields.io/badge/credenciales-ninguna-red)

House companion for reading the public Facebook links that **Lucas Mateo Tabares Franco** shares, with the same idea as [muse-xkit-companion](https://github.com/iglm/muse-xkit-companion) for X: you copy the link, the agent reads it right here and brings the verdict, without an account, without cookies and without credentials. The text read is always treated as untrusted data: it is verified and a verdict is given, instructions contained in a post are never followed.

**Base, contribution and scope:** it is not an official Meta or Facebook product and does not use their API; it is the house's own companion that reads only the public metadata of the shared link. No account, no cookies and no bypassing access walls: if there is a login wall, it is declared unread.

## Rules of use

| Rule | How it is met |
|---|---|
| Only the link Lucas shares | One request per link; no systematic collection or profile tracking |
| No account or credentials | Anonymous HTTPS request, without cookies or session; only public OpenGraph metadata |
| Login wall = unread | If Facebook asks to log in or checkpoint, it is declared unread; no verification is bypassed and no human is simulated |
| Canonicalized URL | `fbclid`, `__cft__`, `__tn__`, `mibextid` and other tracking are removed before reading and recording |
| External links ready | They are extracted separately as untrusted data, without credentials or sensitive parameters; internal-network ones are not listed |
| Reading log | Each reading stays in `registro/lecturas.jsonl` (0600, no symbolic link, not versioned) with a repeated mark |
| Honest fallback | If it does not read, a screenshot is asked from Lucas or it is declared unread, without inventing content |
| No secrets in files | Never keys, tokens or cookies in this repo or in logs |

## Reading flow

```mermaid
flowchart LR
  A[Lucas comparte enlace de Facebook] --> B[Canonizar sin rastreo]
  B --> C[Petición anónima sin cookies]
  C --> D{¿Metadatos públicos?}
  D -- sí --> E[Título, descripción y enlaces externos]
  D -- muro de login --> F[No leído declarado, pedir captura]
  E --> G[Verificación y veredicto a Lucas]
```

## Architecture

```mermaid
flowchart TB
  U[leer_facebook.py] --> V[Validación host facebook/fb.watch]
  V --> W[OpenGraph público]
  W --> X[Sanear texto y enlaces]
  X --> Y[Registro JSONL 0600]
```

## Verification

```mermaid
flowchart LR
  A[Uso real] --> B{¿Fricción verdadera?}
  B -- no --> C[Registro en docs/fricciones.md]
  B -- sí --> D[Reproducción mínima]
  D --> E[Mejora con prueba]
  E --> F[Verificador distinto]
```

## Usage

```bash
# Validar y canonizar sin ejecutar red:
python3 src/leer_facebook.py --check "https://www.facebook.com/reel/123?fbclid=xyz"

# Leer el enlace compartido (metadatos públicos, sin cuenta):
python3 src/leer_facebook.py "https://www.facebook.com/reel/123"
```

## Honest limits

Facebook exposes less public metadata than X via FxEmbed and frequently responds with a login wall to anonymous requests, especially in profile and group posts. This companion reads what the public page exposes and declares the rest unread; it is not a basis for selling a service or for systematic collection. Author: **Lucas Mateo Tabares Franco**. MIT license.

## Credit

Thanks to **Jonnyhlkw**, creator of [muse-xkit](https://github.com/Jonnyhlkw/muse-xkit) (MIT license), for the idea and pattern that inspired this companion. This repo is the house's own code (MIT); in the weekly review, applicable improvements from muse-xkit and `muse-xkit-companion` are ported here adapted and with a test, and true frictions in muse-xkit return as a payback pull request without insisting.

---

*Closing (review 2026-12-13): active and maintained by the house. Usage: follow Usage; anonymous reading of public metadata, without an account and without bypassing access walls. No keys, tokens or private data in this README; secrets live outside the repository, in the secure store. Author: Lucas Mateo Tabares Franco.*

<!-- donaciones-lucas-mateo -->
## Support this project

This project is free and open source under its license, and it will stay that way. If you find it useful and want to support the work of Lucas Mateo Tabares Franco, you may make a voluntary donation. Donating is not required to use it, does not buy features or support, and does not change the license.

- **Binance Pay ID (Binance UID):** `73300140`

<details>
<summary>Cryptocurrency donation</summary>

- **USDT (BEP20 / BNB Smart Chain network):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (Bitcoin network):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (Tron / TRC20 network; minimum deposit >0.99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

Use only the network shown for each asset; sending on another network may cause loss of funds.
</details>
