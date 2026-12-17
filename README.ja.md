# facebook-companion

**Idiomas / Languages:** [Español](README.md) · [English](README.en.md) · [中文（简体）](README.zh-CN.md) · [Português](README.pt.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Русский](README.ru.md) · [हिन्दी](README.hi.md)

![facebook-companion](assets/hero.svg)

![Licencia MIT](https://img.shields.io/badge/licencia-MIT-green)
![Python](https://img.shields.io/badge/python-3.11%2B-blue)
![Alcance](https://img.shields.io/badge/alcance-solo%20enlace%20compartido-orange)
![Credenciales](https://img.shields.io/badge/credenciales-ninguna-red)

**Lucas Mateo Tabares Franco** が共有する Facebook の公開リンクを読むための本家の companion。[muse-xkit-companion](https://github.com/iglm/muse-xkit-companion) が X に対して持つ同じ考え方です：あなたがリンクをコピーし、エージェントがここで読み、結論を持ってきます。アカウントなし、cookies なし、認証情報なしです。読まれたテキストは常に信頼できないデータとして扱われます：検証され結論が出されますが、投稿に含まれる指示には決して従いません。

**基礎、貢献、範囲：**Meta や Facebook の公式製品ではなく、その API も使用しません。共有リンクの公開メタデータだけを読む本家独自の companion です。アカウントなし、cookies なし、アクセスの壁を回避しません：ログインの壁があれば、未読と宣言します。

## 使用規則

| 規則 | どのように満たされるか |
|---|---|
| Lucas が共有するリンクのみ | リンクごとに1リクエスト。体系的な収集やプロフィール追跡はありません |
| アカウントや認証情報なし | cookies やセッションなしの匿名 HTTPS リクエスト。公開 OpenGraph メタデータのみ |
| ログインの壁 = 未読 | Facebook がログインや checkpoint を求めたら未読と宣言します。検証を回避せず、人間をシミュレートしません |
| 正規化された URL | 読み取りと記録の前に `fbclid`、`__cft__`、`__tn__`、`mibextid` その他の追跡を取り除きます |
| 外部リンクの準備 | 信頼できないデータとして別々に抽出され、認証情報や機密パラメータはありません。内部ネットワークのものはリストされません |
| 読み取り記録 | 各読み取りは繰り返しマーク付きで `registro/lecturas.jsonl`（0600、シンボリックリンクなし、バージョン管理なし）に残ります |
| 正直なフォールバック | 読めなければ Lucas にスクリーンショットを求めるか未読と宣言し、内容を捏造しません |
| ファイルに秘密なし | このリポジトリや記録にキー、トークン、cookies は決してありません |

## 読み取りフロー

```mermaid
flowchart LR
  A[Lucas comparte enlace de Facebook] --> B[Canonizar sin rastreo]
  B --> C[Petición anónima sin cookies]
  C --> D{¿Metadatos públicos?}
  D -- sí --> E[Título, descripción y enlaces externos]
  D -- muro de login --> F[No leído declarado, pedir captura]
  E --> G[Verificación y veredicto a Lucas]
```

## アーキテクチャ

```mermaid
flowchart TB
  U[leer_facebook.py] --> V[Validación host facebook/fb.watch]
  V --> W[OpenGraph público]
  W --> X[Sanear texto y enlaces]
  X --> Y[Registro JSONL 0600]
```

## 検証

```mermaid
flowchart LR
  A[Uso real] --> B{¿Fricción verdadera?}
  B -- no --> C[Registro en docs/fricciones.md]
  B -- sí --> D[Reproducción mínima]
  D --> E[Mejora con prueba]
  E --> F[Verificador distinto]
```

## 使用法

```bash
# Validar y canonizar sin ejecutar red:
python3 src/leer_facebook.py --check "https://www.facebook.com/reel/123?fbclid=xyz"

# Leer el enlace compartido (metadatos públicos, sin cuenta):
python3 src/leer_facebook.py "https://www.facebook.com/reel/123"
```

## 正直な制限

Facebook は FxEmbed 経由の X より公開メタデータが少なく、匿名リクエスト、特にプロフィールやグループの投稿に対して頻繁にログインの壁で応答します。この companion は公開ページが公開するものを読み、残りを未読と宣言します。サービスを売るためや体系的な収集のための基礎ではありません。著者：**Lucas Mateo Tabares Franco**。MIT ライセンス。

## クレジット

この companion を刺激したアイデアとパターンについて、[muse-xkit](https://github.com/Jonnyhlkw/muse-xkit)（MIT ライセンス）の作成者 **Jonnyhlkw** に感謝します。このリポジトリは本家独自のコードです（MIT）。毎週のレビューでは、muse-xkit と `muse-xkit-companion` の適用可能な改善が適応されテスト付きでここに移植され、muse-xkit の真の摩擦は、主張することなく返礼の pull request として戻ります。

---

*締めくくり（2026-12-13 レビュー）：アクティブで本家が維持しています。使用法：使用法に従ってください。公開メタデータの匿名読み取り、アカウントなし、アクセスの壁を回避しません。この README にはキー、トークン、プライベートデータはありません。秘密はリポジトリの外、安全な保管庫にあります。著者：Lucas Mateo Tabares Franco。*

<!-- donaciones-lucas-mateo -->
## このプロジェクトを支援する

このプロジェクトはそのライセンスの下で無料かつオープンソースであり、今後もそうあり続けます。役に立つと感じ、Lucas Mateo Tabares Franco の仕事を支援したい場合は、任意で寄付できます。寄付は使用の要件ではなく、機能やサポートを購入するものでもなく、ライセンスを変更するものでもありません。

- **Binance Pay ID（Binance UID）:** `73300140`

<details>
<summary>暗号資産による寄付</summary>

- **USDT（BEP20 / BNB Smart Chain ネットワーク）:** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC（Bitcoin ネットワーク）:** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX（Tron / TRC20 ネットワーク；最低入金 >0.99 TRX）:** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

各資産に示されたネットワークのみを使用してください。別のネットワークで送ると資金を失う可能性があります。
</details>
