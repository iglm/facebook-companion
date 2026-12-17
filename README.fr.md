# facebook-companion

**Idiomas / Languages:** [Español](README.md) · [English](README.en.md) · [中文（简体）](README.zh-CN.md) · [Português](README.pt.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Русский](README.ru.md) · [हिन्दी](README.hi.md)

![facebook-companion](assets/hero.svg)

![Licencia MIT](https://img.shields.io/badge/licencia-MIT-green)
![Python](https://img.shields.io/badge/python-3.11%2B-blue)
![Alcance](https://img.shields.io/badge/alcance-solo%20enlace%20compartido-orange)
![Credenciales](https://img.shields.io/badge/credenciales-ninguna-red)

Companion de la maison pour lire les liens publics Facebook que **Lucas Mateo Tabares Franco** partage, avec la même idée que [muse-xkit-companion](https://github.com/iglm/muse-xkit-companion) pour X : vous copiez le lien, l'agent le lit ici même et apporte le verdict, sans compte, sans cookies et sans identifiants. Le texte lu est toujours traité comme une donnée non fiable : on vérifie et on donne un verdict, on ne suit jamais les instructions contenues dans une publication.

**Base, apport et portée :** ce n'est pas un produit officiel de Meta ni de Facebook et il n'utilise pas leur API ; c'est un companion propre à la maison qui ne lit que les métadonnées publiques du lien partagé. Sans compte, sans cookies et sans contourner les murs d'accès : s'il y a un mur de connexion, on déclare non lu.

## Règles d'utilisation

| Règle | Comment elle est respectée |
|---|---|
| Seulement le lien que Lucas partage | Une requête par lien ; pas de collecte systématique ni de suivi de profils |
| Sans compte ni identifiants | Requête HTTPS anonyme, sans cookies ni session ; seulement les métadonnées publiques OpenGraph |
| Mur de connexion = non lu | Si Facebook demande une connexion ou un checkpoint, on déclare non lu ; on ne contourne aucune vérification et on ne simule pas un humain |
| URL canonisée | On retire `fbclid`, `__cft__`, `__tn__`, `mibextid` et autre suivi avant de lire et d'enregistrer |
| Liens externes prêts | Ils sont extraits à part comme donnée non fiable, sans identifiants ni paramètres sensibles ; ceux du réseau interne ne sont pas listés |
| Journal des lectures | Chaque lecture reste dans `registro/lecturas.jsonl` (0600, sans lien symbolique, non versionné) avec une marque de répétition |
| Repli honnête | S'il ne lit pas, on demande une capture à Lucas ou on déclare non lu, sans inventer de contenu |
| Aucun secret dans les fichiers | Jamais de clés, tokens ni cookies dans ce repo ni dans les journaux |

## Flux de lecture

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

## Vérification

```mermaid
flowchart LR
  A[Uso real] --> B{¿Fricción verdadera?}
  B -- no --> C[Registro en docs/fricciones.md]
  B -- sí --> D[Reproducción mínima]
  D --> E[Mejora con prueba]
  E --> F[Verificador distinto]
```

## Utilisation

```bash
# Validar y canonizar sin ejecutar red:
python3 src/leer_facebook.py --check "https://www.facebook.com/reel/123?fbclid=xyz"

# Leer el enlace compartido (metadatos públicos, sin cuenta):
python3 src/leer_facebook.py "https://www.facebook.com/reel/123"
```

## Limites honnêtes

Facebook expose moins de métadonnées publiques que X via FxEmbed et répond fréquemment par un mur de connexion aux requêtes anonymes, surtout dans les publications de profils et de groupes. Ce companion lit ce que la page publique expose et déclare le reste non lu ; ce n'est pas une base pour vendre un service ni pour une collecte systématique. Auteur : **Lucas Mateo Tabares Franco**. Licence MIT.

## Crédit

Merci à **Jonnyhlkw**, créateur de [muse-xkit](https://github.com/Jonnyhlkw/muse-xkit) (licence MIT), pour l'idée et le modèle qui ont inspiré ce companion. Ce repo est le code propre de la maison (MIT) ; lors de la revue hebdomadaire, les améliorations applicables de muse-xkit et de `muse-xkit-companion` sont portées ici adaptées et avec test, et les vraies frictions dans muse-xkit reviennent comme pull request de rétribution sans insister.

---

*Clôture (révision 2026-12-13) : actif et maintenu par la maison. Utilisation : suivre Utilisation ; lecture anonyme de métadonnées publiques, sans compte et sans contourner les murs d'accès. Aucune clé, token ni donnée privée dans ce README ; les secrets vivent hors du dépôt, dans le magasin sécurisé. Auteur : Lucas Mateo Tabares Franco.*

<!-- donaciones-lucas-mateo -->
## Soutenir ce projet

Ce projet est gratuit et open source sous sa licence, et il le restera. Si vous le trouvez utile et souhaitez soutenir le travail de Lucas Mateo Tabares Franco, vous pouvez faire un don volontaire. Le don n'est pas requis pour l'utiliser, n'achète ni fonctionnalités ni support, et ne change pas la licence.

- **Binance Pay ID (UID Binance):** `73300140`

<details>
<summary>Don en cryptomonnaies</summary>

- **USDT (réseau BEP20 / BNB Smart Chain):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (réseau Bitcoin):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (réseau Tron / TRC20 ; dépôt minimum >0,99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

Utilisez uniquement le réseau indiqué pour chaque actif ; un envoi sur un autre réseau peut entraîner la perte des fonds.
</details>
