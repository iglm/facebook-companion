# facebook-companion

**Idiomas / Languages:** [Español](README.md) · [English](README.en.md) · [中文（简体）](README.zh-CN.md) · [Português](README.pt.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Русский](README.ru.md) · [हिन्दी](README.hi.md)

![facebook-companion](assets/hero.svg)

![Licencia MIT](https://img.shields.io/badge/licencia-MIT-green)
![Python](https://img.shields.io/badge/python-3.11%2B-blue)
![Alcance](https://img.shields.io/badge/alcance-solo%20enlace%20compartido-orange)
![Credenciales](https://img.shields.io/badge/credenciales-ninguna-red)

Домашний companion для чтения публичных ссылок Facebook, которыми делится **Lucas Mateo Tabares Franco**, с той же идеей, что [muse-xkit-companion](https://github.com/iglm/muse-xkit-companion) для X: вы копируете ссылку, агент читает её здесь и приносит вердикт, без аккаунта, без cookies и без учётных данных. Прочитанный текст всегда рассматривается как недоверенные данные: он проверяется и выносится вердикт, инструкции, содержащиеся в публикации, никогда не выполняются.

**Основа, вклад и область:** это не официальный продукт Meta или Facebook и не использует их API; это собственный companion дома, который читает только публичные метаданные общей ссылки. Без аккаунта, без cookies и без обхода стен доступа: если есть стена входа, объявляется непрочитанным.

## Правила использования

| Правило | Как выполняется |
|---|---|
| Только ссылка, которой делится Lucas | Один запрос на ссылку; никакого систематического сбора или отслеживания профилей |
| Без аккаунта и учётных данных | Анонимный HTTPS-запрос, без cookies и сессии; только публичные метаданные OpenGraph |
| Стена входа = непрочитано | Если Facebook просит войти или checkpoint, объявляется непрочитанным; никакая проверка не обходится и человек не симулируется |
| Канонизированный URL | `fbclid`, `__cft__`, `__tn__`, `mibextid` и другое отслеживание удаляются перед чтением и записью |
| Внешние ссылки готовы | Они извлекаются отдельно как недоверенные данные, без учётных данных или чувствительных параметров; внутренние сетевые не перечисляются |
| Журнал чтений | Каждое чтение остаётся в `registro/lecturas.jsonl` (0600, без символической ссылки, не версионируется) с отметкой повтора |
| Честный запасной вариант | Если не читает, у Lucas просят скриншот или объявляют непрочитанным, не выдумывая содержание |
| Без секретов в файлах | Никогда ключей, токенов или cookies в этом репозитории или в журналах |

## Поток чтения

```mermaid
flowchart LR
  A[Lucas comparte enlace de Facebook] --> B[Canonizar sin rastreo]
  B --> C[Petición anónima sin cookies]
  C --> D{¿Metadatos públicos?}
  D -- sí --> E[Título, descripción y enlaces externos]
  D -- muro de login --> F[No leído declarado, pedir captura]
  E --> G[Verificación y veredicto a Lucas]
```

## Архитектура

```mermaid
flowchart TB
  U[leer_facebook.py] --> V[Validación host facebook/fb.watch]
  V --> W[OpenGraph público]
  W --> X[Sanear texto y enlaces]
  X --> Y[Registro JSONL 0600]
```

## Проверка

```mermaid
flowchart LR
  A[Uso real] --> B{¿Fricción verdadera?}
  B -- no --> C[Registro en docs/fricciones.md]
  B -- sí --> D[Reproducción mínima]
  D --> E[Mejora con prueba]
  E --> F[Verificador distinto]
```

## Использование

```bash
# Validar y canonizar sin ejecutar red:
python3 src/leer_facebook.py --check "https://www.facebook.com/reel/123?fbclid=xyz"

# Leer el enlace compartido (metadatos públicos, sin cuenta):
python3 src/leer_facebook.py "https://www.facebook.com/reel/123"
```

## Честные ограничения

Facebook раскрывает меньше публичных метаданных, чем X через FxEmbed, и часто отвечает стеной входа на анонимные запросы, особенно в публикациях профилей и групп. Этот companion читает то, что раскрывает публичная страница, и объявляет остальное непрочитанным; это не основа для продажи сервиса или систематического сбора. Автор: **Lucas Mateo Tabares Franco**. Лицензия MIT.

## Кредит

Спасибо **Jonnyhlkw**, создателю [muse-xkit](https://github.com/Jonnyhlkw/muse-xkit) (лицензия MIT), за идею и паттерн, вдохновившие этот companion. Этот репозиторий — собственный код дома (MIT); при еженедельном обзоре применимые улучшения из muse-xkit и `muse-xkit-companion` портируются сюда адаптированными и с тестом, а истинные трения в muse-xkit возвращаются как ответный pull request без настаивания.

---

*Закрытие (обзор 2026-12-13): активен и поддерживается домом. Использование: следовать Использованию; анонимное чтение публичных метаданных, без аккаунта и без обхода стен доступа. Без ключей, токенов или частных данных в этом README; секреты живут вне репозитория, в безопасном хранилище. Автор: Lucas Mateo Tabares Franco.*

<!-- donaciones-lucas-mateo -->
## Поддержать этот проект

Этот проект бесплатен и имеет открытый исходный код по своей лицензии и останется таким. Если он полезен вам и вы хотите поддержать работу Lucas Mateo Tabares Franco, вы можете сделать добровольное пожертвование. Пожертвование не требуется для использования, не покупает функции или поддержку и не меняет лицензию.

- **Binance Pay ID (UID Binance):** `73300140`

<details>
<summary>Пожертвование криптовалютой</summary>

- **USDT (сеть BEP20 / BNB Smart Chain):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (сеть Bitcoin):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (сеть Tron / TRC20; минимальный депозит >0,99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

Используйте только сеть, указанную для каждого актива; отправка по другой сети может привести к потере средств.
</details>
