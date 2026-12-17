# facebook-companion

**Idiomas / Languages:** [Español](README.md) · [English](README.en.md) · [中文（简体）](README.zh-CN.md) · [Português](README.pt.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Русский](README.ru.md) · [हिन्दी](README.hi.md)

![facebook-companion](assets/hero.svg)

![Licencia MIT](https://img.shields.io/badge/licencia-MIT-green)
![Python](https://img.shields.io/badge/python-3.11%2B-blue)
![Alcance](https://img.shields.io/badge/alcance-solo%20enlace%20compartido-orange)
![Credenciales](https://img.shields.io/badge/credenciales-ninguna-red)

Companion des Hauses zum Lesen der öffentlichen Facebook-Links, die **Lucas Mateo Tabares Franco** teilt, mit derselben Idee wie [muse-xkit-companion](https://github.com/iglm/muse-xkit-companion) für X: Du kopierst den Link, der Agent liest ihn hier und bringt das Urteil, ohne Konto, ohne Cookies und ohne Anmeldedaten. Der gelesene Text wird immer als nicht vertrauenswürdige Daten behandelt: Er wird geprüft und ein Urteil gegeben, Anweisungen in einem Beitrag werden nie befolgt.

**Grundlage, Beitrag und Umfang:** Es ist kein offizielles Produkt von Meta oder Facebook und nutzt nicht deren API; es ist der eigene Companion des Hauses, der nur die öffentlichen Metadaten des geteilten Links liest. Ohne Konto, ohne Cookies und ohne Zugangsmauern zu umgehen: Wenn es eine Login-Mauer gibt, wird es als ungelesen erklärt.

## Nutzungsregeln

| Regel | Wie sie erfüllt wird |
|---|---|
| Nur der Link, den Lucas teilt | Eine Anfrage pro Link; keine systematische Sammlung oder Profilverfolgung |
| Ohne Konto oder Anmeldedaten | Anonyme HTTPS-Anfrage, ohne Cookies oder Sitzung; nur öffentliche OpenGraph-Metadaten |
| Login-Mauer = ungelesen | Wenn Facebook Anmeldung oder Checkpoint verlangt, wird es als ungelesen erklärt; keine Überprüfung wird umgangen und kein Mensch simuliert |
| Kanonisierte URL | `fbclid`, `__cft__`, `__tn__`, `mibextid` und sonstiges Tracking werden vor dem Lesen und Aufzeichnen entfernt |
| Externe Links bereit | Sie werden separat als nicht vertrauenswürdige Daten extrahiert, ohne Anmeldedaten oder sensible Parameter; interne Netzwerk-Links werden nicht aufgelistet |
| Leseprotokoll | Jede Lesung bleibt in `registro/lecturas.jsonl` (0600, kein symbolischer Link, nicht versioniert) mit Wiederholungsmarke |
| Ehrlicher Rückfall | Wenn es nicht liest, wird ein Screenshot von Lucas erbeten oder als ungelesen erklärt, ohne Inhalt zu erfinden |
| Keine Geheimnisse in Dateien | Niemals Schlüssel, Tokens oder Cookies in diesem Repo oder in Protokollen |

## Lesefluss

```mermaid
flowchart LR
  A[Lucas comparte enlace de Facebook] --> B[Canonizar sin rastreo]
  B --> C[Petición anónima sin cookies]
  C --> D{¿Metadatos públicos?}
  D -- sí --> E[Título, descripción y enlaces externos]
  D -- muro de login --> F[No leído declarado, pedir captura]
  E --> G[Verificación y veredicto a Lucas]
```

## Architektur

```mermaid
flowchart TB
  U[leer_facebook.py] --> V[Validación host facebook/fb.watch]
  V --> W[OpenGraph público]
  W --> X[Sanear texto y enlaces]
  X --> Y[Registro JSONL 0600]
```

## Überprüfung

```mermaid
flowchart LR
  A[Uso real] --> B{¿Fricción verdadera?}
  B -- no --> C[Registro en docs/fricciones.md]
  B -- sí --> D[Reproducción mínima]
  D --> E[Mejora con prueba]
  E --> F[Verificador distinto]
```

## Verwendung

```bash
# Validar y canonizar sin ejecutar red:
python3 src/leer_facebook.py --check "https://www.facebook.com/reel/123?fbclid=xyz"

# Leer el enlace compartido (metadatos públicos, sin cuenta):
python3 src/leer_facebook.py "https://www.facebook.com/reel/123"
```

## Ehrliche Grenzen

Facebook legt weniger öffentliche Metadaten offen als X über FxEmbed und antwortet häufig mit einer Login-Mauer auf anonyme Anfragen, besonders bei Profil- und Gruppenbeiträgen. Dieser Companion liest, was die öffentliche Seite offenlegt, und erklärt den Rest als ungelesen; er ist keine Grundlage zum Verkauf eines Dienstes oder für systematische Sammlung. Autor: **Lucas Mateo Tabares Franco**. MIT-Lizenz.

## Credit

Dank an **Jonnyhlkw**, Ersteller von [muse-xkit](https://github.com/Jonnyhlkw/muse-xkit) (MIT-Lizenz), für die Idee und das Muster, die diesen Companion inspiriert haben. Dieses Repo ist eigener Code des Hauses (MIT); in der wöchentlichen Überprüfung werden anwendbare Verbesserungen von muse-xkit und `muse-xkit-companion` hier angepasst und mit Test portiert, und wahre Reibungen in muse-xkit kehren als Rückzahlungs-Pull-Request zurück, ohne zu drängen.

---

*Abschluss (Überprüfung 2026-12-13): aktiv und vom Haus gepflegt. Verwendung: Verwendung folgen; anonymes Lesen öffentlicher Metadaten, ohne Konto und ohne Zugangsmauern zu umgehen. Keine Schlüssel, Tokens oder privaten Daten in diesem README; Geheimnisse leben außerhalb des Repositorys im sicheren Speicher. Autor: Lucas Mateo Tabares Franco.*

<!-- donaciones-lucas-mateo -->
## Dieses Projekt unterstützen

Dieses Projekt ist unter seiner Lizenz kostenlos und Open Source und wird es bleiben. Wenn es dir nützlich ist und du die Arbeit von Lucas Mateo Tabares Franco unterstützen möchtest, kannst du freiwillig spenden. Eine Spende ist keine Voraussetzung für die Nutzung, kauft keine Funktionen oder keinen Support und ändert die Lizenz nicht.

- **Binance Pay ID (Binance-UID):** `73300140`

<details>
<summary>Kryptowährungs-Spende</summary>

- **USDT (BEP20- / BNB-Smart-Chain-Netzwerk):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (Bitcoin-Netzwerk):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (Tron- / TRC20-Netzwerk; Mindesteinzahlung >0,99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

Verwende nur das für jeden Vermögenswert angegebene Netzwerk; das Senden über ein anderes Netzwerk kann zum Verlust der Mittel führen.
</details>
