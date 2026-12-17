# facebook-companion

**Idiomas / Languages:** [Español](README.md) · [English](README.en.md) · [中文（简体）](README.zh-CN.md) · [Português](README.pt.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Русский](README.ru.md) · [हिन्दी](README.hi.md)

![facebook-companion](assets/hero.svg)

![Licencia MIT](https://img.shields.io/badge/licencia-MIT-green)
![Python](https://img.shields.io/badge/python-3.11%2B-blue)
![Alcance](https://img.shields.io/badge/alcance-solo%20enlace%20compartido-orange)
![Credenciales](https://img.shields.io/badge/credenciales-ninguna-red)

**Lucas Mateo Tabares Franco**가 공유하는 Facebook 공개 링크를 읽기 위한 집의 companion, X에 대한 [muse-xkit-companion](https://github.com/iglm/muse-xkit-companion)과 같은 아이디어: 링크를 복사하면 에이전트가 여기서 읽고 판정을 가져옵니다, 계정 없이, cookies 없이, 자격 증명 없이. 읽은 텍스트는 항상 신뢰할 수 없는 데이터로 취급됩니다: 검증하고 판정을 내리며, 게시물에 포함된 지시는 절대 따르지 않습니다.

**기초, 기여, 범위:** Meta나 Facebook의 공식 제품이 아니며 그들의 API를 사용하지 않습니다; 공유된 링크의 공개 메타데이터만 읽는 집 자체의 companion입니다. 계정 없이, cookies 없이, 접근 벽을 우회하지 않고: 로그인 벽이 있으면 읽지 않음으로 선언합니다.

## 사용 규칙

| 규칙 | 어떻게 충족되는가 |
|---|---|
| Lucas가 공유하는 링크만 | 링크당 하나의 요청; 체계적 수집이나 프로필 추적 없음 |
| 계정이나 자격 증명 없이 | cookies나 세션 없는 익명 HTTPS 요청; 공개 OpenGraph 메타데이터만 |
| 로그인 벽 = 읽지 않음 | Facebook이 로그인이나 checkpoint를 요구하면 읽지 않음으로 선언; 어떤 검증도 우회하지 않고 인간을 시뮬레이션하지 않음 |
| 정규화된 URL | 읽고 기록하기 전에 `fbclid`, `__cft__`, `__tn__`, `mibextid` 및 기타 추적을 제거 |
| 외부 링크 준비 | 신뢰할 수 없는 데이터로 별도 추출, 자격 증명이나 민감한 매개변수 없이; 내부 네트워크 것은 나열하지 않음 |
| 읽기 기록 | 각 읽기는 반복 표시와 함께 `registro/lecturas.jsonl`(0600, 심볼릭 링크 없음, 버전 관리 없음)에 남음 |
| 정직한 대체 | 읽지 못하면 Lucas에게 스크린샷을 요청하거나 읽지 않음으로 선언, 내용을 지어내지 않음 |
| 파일에 비밀 없음 | 이 저장소나 기록에 키, 토큰, cookies 절대 없음 |

## 읽기 흐름

```mermaid
flowchart LR
  A[Lucas comparte enlace de Facebook] --> B[Canonizar sin rastreo]
  B --> C[Petición anónima sin cookies]
  C --> D{¿Metadatos públicos?}
  D -- sí --> E[Título, descripción y enlaces externos]
  D -- muro de login --> F[No leído declarado, pedir captura]
  E --> G[Verificación y veredicto a Lucas]
```

## 아키텍처

```mermaid
flowchart TB
  U[leer_facebook.py] --> V[Validación host facebook/fb.watch]
  V --> W[OpenGraph público]
  W --> X[Sanear texto y enlaces]
  X --> Y[Registro JSONL 0600]
```

## 검증

```mermaid
flowchart LR
  A[Uso real] --> B{¿Fricción verdadera?}
  B -- no --> C[Registro en docs/fricciones.md]
  B -- sí --> D[Reproducción mínima]
  D --> E[Mejora con prueba]
  E --> F[Verificador distinto]
```

## 사용법

```bash
# Validar y canonizar sin ejecutar red:
python3 src/leer_facebook.py --check "https://www.facebook.com/reel/123?fbclid=xyz"

# Leer el enlace compartido (metadatos públicos, sin cuenta):
python3 src/leer_facebook.py "https://www.facebook.com/reel/123"
```

## 정직한 제한

Facebook은 FxEmbed를 통한 X보다 공개 메타데이터를 적게 노출하고 익명 요청, 특히 프로필과 그룹 게시물에 자주 로그인 벽으로 응답합니다. 이 companion은 공개 페이지가 노출하는 것을 읽고 나머지를 읽지 않음으로 선언합니다; 서비스를 팔거나 체계적 수집을 위한 기초가 아닙니다. 작성자: **Lucas Mateo Tabares Franco**. MIT 라이선스.

## 크레딧

이 companion에 영감을 준 아이디어와 패턴에 대해 [muse-xkit](https://github.com/Jonnyhlkw/muse-xkit)(MIT 라이선스)의 제작자 **Jonnyhlkw**에게 감사합니다. 이 저장소는 집 자체의 코드입니다(MIT); 주간 검토에서 muse-xkit과 `muse-xkit-companion`의 적용 가능한 개선이 적응되고 테스트와 함께 여기로 포팅되며, muse-xkit의 진정한 마찰은 고집하지 않고 보답 pull request로 돌아갑니다.

---

*마무리(2026-12-13 검토): 활성 상태이며 집에서 유지합니다. 사용법: 사용법을 따르세요; 공개 메타데이터의 익명 읽기, 계정 없이, 접근 벽을 우회하지 않고. 이 README에는 키, 토큰, 개인 데이터가 없습니다; 비밀은 저장소 밖 안전한 저장소에 있습니다. 작성자: Lucas Mateo Tabares Franco.*

<!-- donaciones-lucas-mateo -->
## 이 프로젝트 후원하기

이 프로젝트는 라이선스에 따라 무료 오픈 소스이며 앞으로도 그럴 것입니다. 유용하다고 느끼고 Lucas Mateo Tabares Franco의 작업을 후원하고 싶다면 자발적으로 기부할 수 있습니다. 기부는 사용 요건이 아니며, 기능이나 지원을 구매하지 않고, 라이선스를 변경하지 않습니다.

- **Binance Pay ID (Binance UID):** `73300140`

<details>
<summary>암호화폐 기부</summary>

- **USDT (BEP20 / BNB Smart Chain 네트워크):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (Bitcoin 네트워크):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (Tron / TRC20 네트워크; 최소 입금 >0.99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

각 자산에 표시된 네트워크만 사용하세요. 다른 네트워크로 보내면 자금을 잃을 수 있습니다.
</details>
