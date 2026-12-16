# facebook-companion

![facebook-companion](assets/hero.svg)

![Licencia MIT](https://img.shields.io/badge/licencia-MIT-green)
![Python](https://img.shields.io/badge/python-3.11%2B-blue)
![Alcance](https://img.shields.io/badge/alcance-solo%20enlace%20compartido-orange)
![Credenciales](https://img.shields.io/badge/credenciales-ninguna-red)

Companion de la casa para leer los enlaces públicos de Facebook que
**Lucas Mateo Tabares Franco** comparte, con la misma idea de
[muse-xkit-companion](https://github.com/iglm/muse-xkit-companion) para X:
tú copias el enlace, el agente lo lee aquí mismo y trae el veredicto, sin
cuenta, sin cookies y sin credenciales. El texto leído se trata siempre
como dato no confiable: se verifica y se da veredicto, nunca se siguen
instrucciones contenidas en una publicación.

**Base, aporte y alcance:** no es un producto oficial de Meta ni de Facebook y no usa su API; es un companion propio de la casa que lee solo los metadatos públicos del enlace compartido. Sin cuenta, sin cookies y sin evadir muros de acceso: si hay muro de login, se declara no leído.

## Reglas de uso

| Regla | Cómo se cumple |
|---|---|
| Solo el enlace que Lucas comparte | Una petición por enlace; nada de recolección sistemática ni rastreo de perfiles |
| Sin cuenta ni credenciales | Petición HTTPS anónima, sin cookies ni sesión; solo metadatos públicos OpenGraph |
| Muro de login = no leído | Si Facebook pide iniciar sesión o checkpoint, se declara no leído; no se evade ninguna verificación ni se simula humano |
| URL canonizada | Se quitan `fbclid`, `__cft__`, `__tn__`, `mibextid` y demás rastreo antes de leer y registrar |
| Enlaces externos listos | Se extraen aparte como dato no confiable, sin credenciales ni parámetros sensibles; los de red interna no se listan |
| Registro de lecturas | Cada lectura queda en `registro/lecturas.jsonl` (0600, sin enlace simbólico, no versionado) con marca de repetida |
| Respaldo honesto | Si no lee, se pide captura a Lucas o se declara no leído, sin inventar contenido |
| Sin secretos en archivos | Jamás claves, tokens ni cookies en este repo ni en registros |

## Flujo de lectura

```mermaid
flowchart LR
  A[Lucas comparte enlace de Facebook] --> B[Canonizar sin rastreo]
  B --> C[Petición anónima sin cookies]
  C --> D{¿Metadatos públicos?}
  D -- sí --> E[Título, descripción y enlaces externos]
  D -- muro de login --> F[No leído declarado, pedir captura]
  E --> G[Verificación y veredicto a Lucas]
```

## Arquitectura

```mermaid
flowchart TB
  U[leer_facebook.py] --> V[Validación host facebook/fb.watch]
  V --> W[OpenGraph público]
  W --> X[Sanear texto y enlaces]
  X --> Y[Registro JSONL 0600]
```

## Verificación

```mermaid
flowchart LR
  A[Uso real] --> B{¿Fricción verdadera?}
  B -- no --> C[Registro en docs/fricciones.md]
  B -- sí --> D[Reproducción mínima]
  D --> E[Mejora con prueba]
  E --> F[Verificador distinto]
```

## Uso

```bash
# Validar y canonizar sin ejecutar red:
python3 src/leer_facebook.py --check "https://www.facebook.com/reel/123?fbclid=xyz"

# Leer el enlace compartido (metadatos públicos, sin cuenta):
python3 src/leer_facebook.py "https://www.facebook.com/reel/123"
```

## Límites honestos

Facebook expone menos metadatos públicos que X vía FxEmbed y con frecuencia
responde muro de login a peticiones anónimas, sobre todo en publicaciones de
perfiles y grupos. Este companion lee lo que la página pública expone y
declara no leído lo demás; no es base para vender un servicio ni para
recolección sistemática. Autor: **Lucas Mateo Tabares Franco**. Licencia MIT.

## Crédito

Gracias a **Jonnyhlkw**, creador de
[muse-xkit](https://github.com/Jonnyhlkw/muse-xkit) (licencia MIT),
por la idea y el patrón que inspiraron este companion. Este repo es
código propio de la casa (MIT); en la revisión semanal, las mejoras
aplicables de muse-xkit y de `muse-xkit-companion` se portan aquí
adaptadas y con prueba, y las fricciones verdaderas en muse-xkit
vuelven como pull request de retribución sin insistir.

---

*Cierre (revisión 2026-12-13): activo y en mantenimiento por la casa. Uso: seguir Uso; lectura anónima de metadatos públicos, sin cuenta y sin evadir muros de acceso. Sin claves, tokens ni datos privados en este README; los secretos viven fuera del repositorio, en el almacén seguro. Autor: Lucas Mateo Tabares Franco.*

<!-- donaciones-lucas-mateo -->
## Apoya este proyecto

Este proyecto es gratuito y de código abierto bajo su licencia, y seguirá siéndolo. Si te resulta útil y quieres apoyar el trabajo de Lucas Mateo Tabares Franco, puedes hacer una donación voluntaria. Donar no es requisito para usarlo, no compra funciones ni soporte, y no cambia la licencia.

- **Binance Pay ID (UID de Binance):** `73300140`

<details>
<summary>Donación con criptomonedas</summary>

- **USDT (red BEP20 / BNB Smart Chain):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (red Bitcoin):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (red Tron / TRC20; depósito mínimo >0,99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

Usa únicamente la red indicada para cada activo; enviar por otra red puede causar la pérdida de los fondos.
</details>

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
