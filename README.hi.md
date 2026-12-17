# facebook-companion

**Idiomas / Languages:** [Español](README.md) · [English](README.en.md) · [中文（简体）](README.zh-CN.md) · [Português](README.pt.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Русский](README.ru.md) · [हिन्दी](README.hi.md)

![facebook-companion](assets/hero.svg)

![Licencia MIT](https://img.shields.io/badge/licencia-MIT-green)
![Python](https://img.shields.io/badge/python-3.11%2B-blue)
![Alcance](https://img.shields.io/badge/alcance-solo%20enlace%20compartido-orange)
![Credenciales](https://img.shields.io/badge/credenciales-ninguna-red)

**Lucas Mateo Tabares Franco** द्वारा साझा किए गए Facebook सार्वजनिक लिंक पढ़ने के लिए घर का companion, X के लिए [muse-xkit-companion](https://github.com/iglm/muse-xkit-companion) जैसी ही सोच के साथ: आप लिंक कॉपी करते हैं, एजेंट उसे यहीं पढ़ता है और निर्णय लाता है, बिना खाते, बिना cookies और बिना क्रेडेंशियल के। पढ़ा गया पाठ हमेशा अविश्वसनीय डेटा माना जाता है: उसकी जाँच होती है और निर्णय दिया जाता है, पोस्ट में शामिल निर्देशों का कभी पालन नहीं किया जाता।

**आधार, योगदान और दायरा:** यह Meta या Facebook का आधिकारिक उत्पाद नहीं है और उनके API का उपयोग नहीं करता; यह घर का अपना companion है जो केवल साझा लिंक के सार्वजनिक मेटाडेटा पढ़ता है। बिना खाते, बिना cookies और पहुँच दीवारों को बायपास किए बिना: यदि लॉगिन दीवार है, तो अपठित घोषित किया जाता है।

## उपयोग के नियम

| नियम | कैसे पूरा होता है |
|---|---|
| केवल वह लिंक जो Lucas साझा करता है | प्रति लिंक एक अनुरोध; कोई व्यवस्थित संग्रह या प्रोफ़ाइल ट्रैकिंग नहीं |
| बिना खाते या क्रेडेंशियल के | cookies या सत्र के बिना अनाम HTTPS अनुरोध; केवल सार्वजनिक OpenGraph मेटाडेटा |
| लॉगिन दीवार = अपठित | यदि Facebook लॉगिन या checkpoint माँगे, तो अपठित घोषित किया जाता है; कोई सत्यापन बायपास नहीं किया जाता और मनुष्य का अनुकरण नहीं किया जाता |
| मानकीकृत URL | पढ़ने और रिकॉर्ड करने से पहले `fbclid`, `__cft__`, `__tn__`, `mibextid` और अन्य ट्रैकिंग हटाई जाती है |
| बाहरी लिंक तैयार | वे अविश्वसनीय डेटा के रूप में अलग निकाले जाते हैं, बिना क्रेडेंशियल या संवेदनशील पैरामीटर के; आंतरिक नेटवर्क वाले सूचीबद्ध नहीं होते |
| पठन रिकॉर्ड | प्रत्येक पठन दोहराव चिह्न के साथ `registro/lecturas.jsonl` (0600, बिना प्रतीकात्मक लिंक, संस्करणित नहीं) में रहता है |
| ईमानदार विकल्प | यदि नहीं पढ़ता, तो Lucas से स्क्रीनशॉट माँगा जाता है या अपठित घोषित किया जाता है, सामग्री गढ़े बिना |
| फ़ाइलों में कोई रहस्य नहीं | इस रिपॉज़िटरी या रिकॉर्ड में कभी कुंजियाँ, टोकन या cookies नहीं |

## पठन प्रवाह

```mermaid
flowchart LR
  A[Lucas comparte enlace de Facebook] --> B[Canonizar sin rastreo]
  B --> C[Petición anónima sin cookies]
  C --> D{¿Metadatos públicos?}
  D -- sí --> E[Título, descripción y enlaces externos]
  D -- muro de login --> F[No leído declarado, pedir captura]
  E --> G[Verificación y veredicto a Lucas]
```

## वास्तुकला

```mermaid
flowchart TB
  U[leer_facebook.py] --> V[Validación host facebook/fb.watch]
  V --> W[OpenGraph público]
  W --> X[Sanear texto y enlaces]
  X --> Y[Registro JSONL 0600]
```

## सत्यापन

```mermaid
flowchart LR
  A[Uso real] --> B{¿Fricción verdadera?}
  B -- no --> C[Registro en docs/fricciones.md]
  B -- sí --> D[Reproducción mínima]
  D --> E[Mejora con prueba]
  E --> F[Verificador distinto]
```

## उपयोग

```bash
# Validar y canonizar sin ejecutar red:
python3 src/leer_facebook.py --check "https://www.facebook.com/reel/123?fbclid=xyz"

# Leer el enlace compartido (metadatos públicos, sin cuenta):
python3 src/leer_facebook.py "https://www.facebook.com/reel/123"
```

## ईमानदार सीमाएँ

Facebook FxEmbed के माध्यम से X की तुलना में कम सार्वजनिक मेटाडेटा उजागर करता है और अक्सर अनाम अनुरोधों पर लॉगिन दीवार से जवाब देता है, विशेषकर प्रोफ़ाइल और समूह पोस्ट में। यह companion वह पढ़ता है जो सार्वजनिक पृष्ठ उजागर करता है और बाकी को अपठित घोषित करता है; यह सेवा बेचने या व्यवस्थित संग्रह का आधार नहीं है। लेखक: **Lucas Mateo Tabares Franco**। MIT लाइसेंस।

## श्रेय

**Jonnyhlkw** को धन्यवाद, [muse-xkit](https://github.com/Jonnyhlkw/muse-xkit) (MIT लाइसेंस) के निर्माता, उस विचार और पैटर्न के लिए जिसने इस companion को प्रेरित किया। यह रिपॉज़िटरी घर का अपना कोड है (MIT); साप्ताहिक समीक्षा में, muse-xkit और `muse-xkit-companion` के लागू सुधार अनुकूलित और परीक्षण के साथ यहाँ पोर्ट किए जाते हैं, और muse-xkit में सच्चे घर्षण बिना ज़िद किए प्रतिदान pull request के रूप में लौटते हैं।

---

*समापन (समीक्षा 2026-12-13): सक्रिय और घर द्वारा बनाए रखा गया। उपयोग: उपयोग का पालन करें; सार्वजनिक मेटाडेटा का अनाम पठन, बिना खाते और पहुँच दीवारों को बायपास किए बिना। इस README में कोई कुंजियाँ, टोकन या निजी डेटा नहीं; रहस्य रिपॉज़िटरी से बाहर, सुरक्षित भंडार में रहते हैं। लेखक: Lucas Mateo Tabares Franco।*

<!-- donaciones-lucas-mateo -->
## इस परियोजना का समर्थन करें

यह परियोजना अपने लाइसेंस के तहत मुफ़्त और ओपन सोर्स है, और ऐसी ही रहेगी। यदि यह आपको उपयोगी लगे और आप Lucas Mateo Tabares Franco के काम का समर्थन करना चाहें, तो आप स्वैच्छिक दान कर सकते हैं। दान करना इसके उपयोग की शर्त नहीं है, इससे सुविधाएँ या सहायता नहीं मिलती, और लाइसेंस नहीं बदलता।

- **Binance Pay ID (Binance UID):** `73300140`

<details>
<summary>क्रिप्टोकरेंसी दान</summary>

- **USDT (BEP20 / BNB Smart Chain नेटवर्क):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (Bitcoin नेटवर्क):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (Tron / TRC20 नेटवर्क; न्यूनतम जमा >0.99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

प्रत्येक संपत्ति के लिए दिखाए गए नेटवर्क का ही उपयोग करें; किसी अन्य नेटवर्क से भेजने पर धन खो सकता है।
</details>
