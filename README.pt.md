# facebook-companion

**Idiomas / Languages:** [Español](README.md) · [English](README.en.md) · [中文（简体）](README.zh-CN.md) · [Português](README.pt.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Русский](README.ru.md) · [हिन्दी](README.hi.md)

![facebook-companion](assets/hero.svg)

![Licencia MIT](https://img.shields.io/badge/licencia-MIT-green)
![Python](https://img.shields.io/badge/python-3.11%2B-blue)
![Alcance](https://img.shields.io/badge/alcance-solo%20enlace%20compartido-orange)
![Credenciales](https://img.shields.io/badge/credenciales-ninguna-red)

Companion da casa para ler os links públicos do Facebook que **Lucas Mateo Tabares Franco** compartilha, com a mesma ideia de [muse-xkit-companion](https://github.com/iglm/muse-xkit-companion) para X: você copia o link, o agente o lê aqui mesmo e traz o veredito, sem conta, sem cookies e sem credenciais. O texto lido é sempre tratado como dado não confiável: verifica-se e dá-se veredito, nunca se seguem instruções contidas em uma publicação.

**Base, aporte e alcance:** não é um produto oficial da Meta nem do Facebook e não usa sua API; é um companion próprio da casa que lê apenas os metadados públicos do link compartilhado. Sem conta, sem cookies e sem evadir muros de acesso: se houver muro de login, declara-se não lido.

## Regras de uso

| Regra | Como se cumpre |
|---|---|
| Apenas o link que Lucas compartilha | Uma requisição por link; nada de coleta sistemática nem rastreamento de perfis |
| Sem conta nem credenciais | Requisição HTTPS anônima, sem cookies nem sessão; apenas metadados públicos OpenGraph |
| Muro de login = não lido | Se o Facebook pedir login ou checkpoint, declara-se não lido; não se evade nenhuma verificação nem se simula humano |
| URL canonizada | Removem-se `fbclid`, `__cft__`, `__tn__`, `mibextid` e demais rastreamento antes de ler e registrar |
| Links externos prontos | Extraem-se à parte como dado não confiável, sem credenciais nem parâmetros sensíveis; os de rede interna não são listados |
| Registro de leituras | Cada leitura fica em `registro/lecturas.jsonl` (0600, sem link simbólico, não versionado) com marca de repetida |
| Respaldo honesto | Se não ler, pede-se captura a Lucas ou declara-se não lido, sem inventar conteúdo |
| Sem segredos em arquivos | Jamais chaves, tokens nem cookies neste repo nem em registros |

## Fluxo de leitura

```mermaid
flowchart LR
  A[Lucas comparte enlace de Facebook] --> B[Canonizar sin rastreo]
  B --> C[Petición anónima sin cookies]
  C --> D{¿Metadatos públicos?}
  D -- sí --> E[Título, descripción y enlaces externos]
  D -- muro de login --> F[No leído declarado, pedir captura]
  E --> G[Verificación y veredicto a Lucas]
```

## Arquitetura

```mermaid
flowchart TB
  U[leer_facebook.py] --> V[Validación host facebook/fb.watch]
  V --> W[OpenGraph público]
  W --> X[Sanear texto y enlaces]
  X --> Y[Registro JSONL 0600]
```

## Verificação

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

## Limites honestos

O Facebook expõe menos metadados públicos que o X via FxEmbed e com frequência responde muro de login a requisições anônimas, sobretudo em publicações de perfis e grupos. Este companion lê o que a página pública expõe e declara não lido o resto; não é base para vender um serviço nem para coleta sistemática. Autor: **Lucas Mateo Tabares Franco**. Licença MIT.

## Crédito

Obrigado a **Jonnyhlkw**, criador de [muse-xkit](https://github.com/Jonnyhlkw/muse-xkit) (licença MIT), pela ideia e o padrão que inspiraram este companion. Este repo é código próprio da casa (MIT); na revisão semanal, as melhorias aplicáveis de muse-xkit e de `muse-xkit-companion` são portadas aqui adaptadas e com teste, e as fricções verdadeiras em muse-xkit voltam como pull request de retribuição sem insistir.

---

*Fechamento (revisão 2026-12-13): ativo e em manutenção pela casa. Uso: seguir Uso; leitura anônima de metadados públicos, sem conta e sem evadir muros de acesso. Sem chaves, tokens nem dados privados neste README; os segredos vivem fora do repositório, no armazenamento seguro. Autor: Lucas Mateo Tabares Franco.*

<!-- donaciones-lucas-mateo -->
## Apoie este projeto

Este projeto é gratuito e de código aberto sob a sua licença, e continuará sendo. Se ele for útil para você e quiser apoiar o trabalho de Lucas Mateo Tabares Franco, pode fazer uma doação voluntária. Doar não é requisito para usá-lo, não compra recursos nem suporte, e não muda a licença.

- **Binance Pay ID (UID da Binance):** `73300140`

<details>
<summary>Doação com criptomoedas</summary>

- **USDT (rede BEP20 / BNB Smart Chain):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (rede Bitcoin):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (rede Tron / TRC20; depósito mínimo >0,99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

Use apenas a rede indicada para cada ativo; enviar por outra rede pode causar a perda dos fundos.
</details>
