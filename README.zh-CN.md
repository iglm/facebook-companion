# facebook-companion

**Idiomas / Languages:** [Español](README.md) · [English](README.en.md) · [中文（简体）](README.zh-CN.md) · [Português](README.pt.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Русский](README.ru.md) · [हिन्दी](README.hi.md)

![facebook-companion](assets/hero.svg)

![Licencia MIT](https://img.shields.io/badge/licencia-MIT-green)
![Python](https://img.shields.io/badge/python-3.11%2B-blue)
![Alcance](https://img.shields.io/badge/alcance-solo%20enlace%20compartido-orange)
![Credenciales](https://img.shields.io/badge/credenciales-ninguna-red)

本家的 companion，用于读取 **Lucas Mateo Tabares Franco** 分享的 Facebook 公开链接，与 [muse-xkit-companion](https://github.com/iglm/muse-xkit-companion) 对 X 的想法相同：你复制链接，代理就在这里读取并给出结论，无账户、无 cookies、无凭据。读取的文本始终被视为不可信数据：会核实并给出结论，绝不遵循帖子中包含的指令。

**基础、贡献和范围：**它不是 Meta 或 Facebook 的官方产品，也不使用其 API；它是本家自己的 companion，只读取共享链接的公开元数据。无账户、无 cookies、不绕过访问墙：如果有登录墙，则声明未读。

## 使用规则

| 规则 | 如何满足 |
|---|---|
| 仅 Lucas 分享的链接 | 每个链接一个请求；不系统收集、不追踪个人资料 |
| 无账户或凭据 | 匿名 HTTPS 请求，无 cookies 或会话；仅公开 OpenGraph 元数据 |
| 登录墙 = 未读 | 如果 Facebook 要求登录或 checkpoint，则声明未读；不绕过任何验证、不模拟人类 |
| URL 规范化 | 在读取和记录前去除 `fbclid`、`__cft__`、`__tn__`、`mibextid` 和其他追踪 |
| 外部链接就绪 | 它们作为不可信数据单独提取，无凭据或敏感参数；内部网络的不列出 |
| 读取记录 | 每次读取保留在 `registro/lecturas.jsonl`（0600，无符号链接，不纳入版本控制）中，带重复标记 |
| 诚实的后备 | 如果读不了，向 Lucas 索要截图或声明未读，不编造内容 |
| 文件中无秘密 | 本仓库或记录中绝无密钥、令牌或 cookies |

## 读取流程

```mermaid
flowchart LR
  A[Lucas comparte enlace de Facebook] --> B[Canonizar sin rastreo]
  B --> C[Petición anónima sin cookies]
  C --> D{¿Metadatos públicos?}
  D -- sí --> E[Título, descripción y enlaces externos]
  D -- muro de login --> F[No leído declarado, pedir captura]
  E --> G[Verificación y veredicto a Lucas]
```

## 架构

```mermaid
flowchart TB
  U[leer_facebook.py] --> V[Validación host facebook/fb.watch]
  V --> W[OpenGraph público]
  W --> X[Sanear texto y enlaces]
  X --> Y[Registro JSONL 0600]
```

## 验证

```mermaid
flowchart LR
  A[Uso real] --> B{¿Fricción verdadera?}
  B -- no --> C[Registro en docs/fricciones.md]
  B -- sí --> D[Reproducción mínima]
  D --> E[Mejora con prueba]
  E --> F[Verificador distinto]
```

## 使用

```bash
# Validar y canonizar sin ejecutar red:
python3 src/leer_facebook.py --check "https://www.facebook.com/reel/123?fbclid=xyz"

# Leer el enlace compartido (metadatos públicos, sin cuenta):
python3 src/leer_facebook.py "https://www.facebook.com/reel/123"
```

## 诚实的限制

Facebook 通过 FxEmbed 暴露的公开元数据比 X 少，并且经常对匿名请求回应登录墙，尤其是在个人资料和群组帖子中。这个 companion 读取公开页面暴露的内容，并声明其余未读；它不是出售服务或系统收集的基础。作者：**Lucas Mateo Tabares Franco**。MIT 许可证。

## 致谢

感谢 **Jonnyhlkw**，[muse-xkit](https://github.com/Jonnyhlkw/muse-xkit)（MIT 许可证）的创建者，感谢启发这个 companion 的想法和模式。本仓库是本家自己的代码（MIT）；在每周审查中，来自 muse-xkit 和 `muse-xkit-companion` 的适用改进会经适配并带测试移植到这里，muse-xkit 中的真实摩擦会作为回报 pull request 返回，不坚持。

---

*结尾（2026-12-13 审查）：活跃并由本家维护。使用：遵循使用；匿名读取公开元数据，无账户、不绕过访问墙。本 README 中无密钥、令牌或私人数据；秘密位于仓库之外的安全存储中。作者：Lucas Mateo Tabares Franco。*

<!-- donaciones-lucas-mateo -->
## 支持这个项目

本项目在其许可证下免费且开源，并将一直如此。如果你觉得它有用，并想支持 Lucas Mateo Tabares Franco 的工作，可以自愿捐赠。捐赠不是使用它的必要条件，不会购买功能或支持，也不会改变许可证。

- **Binance Pay ID（Binance UID）:** `73300140`

<details>
<summary>加密货币捐赠</summary>

- **USDT（BEP20 / BNB Smart Chain 网络）:** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC（Bitcoin 网络）:** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX（Tron / TRC20 网络；最低存款 >0.99 TRX）:** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

请仅使用每个资产所示的网络；通过其他网络发送可能导致资金损失。
</details>
