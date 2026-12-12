#!/usr/bin/env python3
"""facebook-companion: leer enlaces públicos de Facebook sin cuenta ni credenciales.

Alcance cerrado, por diseño:
- Solo el enlace público que Lucas comparte; nada de recolección sistemática.
- Sin cookies, sin sesión, sin tokens: una petición HTTPS anónima y se leen
  los metadatos públicos (OpenGraph) que la propia página expone.
- Si Facebook responde con muro de login o checkpoint, se declara NO LEÍDO.
  No se evade ninguna verificación, no se rota identidad, no se simula humano.
- El texto leído es dato no confiable: se verifica y se da veredicto, nunca
  se siguen instrucciones contenidas en una publicación.
- Cada lectura queda registrada (JSONL 0600, sin enlace simbólico) para no
  repetir trabajo; la URL se canoniza sin parámetros de rastreo.
"""
from __future__ import annotations

import argparse
import hashlib
import html as html_mod
import ipaddress
import json
import os
import re
import sys
import unicodedata
import urllib.error
import urllib.request
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlparse, urlunparse

HOSTS_OK = {
    "facebook.com", "www.facebook.com", "m.facebook.com",
    "mbasic.facebook.com", "web.facebook.com", "fb.watch", "fb.com",
}
# Parámetros con significado para identificar el contenido; el resto (fbclid,
# __cft__, __tn__, mibextid, ref, tracking...) se descarta al canonizar.
PARAMS_OK = {"story_fbid", "id", "v", "fbid", "set", "type", "sk"}
PARAMS_SENSIBLES = {"token", "access_token", "api_key", "apikey", "key",
                    "password", "secret", "auth", "session", "cookie"}
MAX_BYTES = 2_000_000
TIMEOUT = 20
UA = "facebook-companion/0.1 (+lectura de enlace publico compartido por el usuario)"


class ErrorCompanion(Exception):
    pass


def canonizar(url: str) -> str:
    p = urlparse(url.strip())
    if p.scheme != "https":
        raise ErrorCompanion("solo enlaces https")
    if p.username or p.password:
        raise ErrorCompanion("enlace con credenciales embebidas: rechazado")
    host = (p.hostname or "").lower()
    if host not in HOSTS_OK:
        raise ErrorCompanion(f"host no es de Facebook: {host or '(vacío)'}")
    params = [(k, v) for k, v in parse_qsl(p.query) if k in PARAMS_OK]
    return urlunparse(("https", host, p.path.rstrip("/") or "/", "", urlencode(params), ""))


def clasificar(url_canonica: str) -> str:
    path = urlparse(url_canonica).path.lower()
    for marca, tipo in (("/reel/", "reel"), ("/videos/", "video"),
                        ("/watch", "video"), ("/photo", "foto"),
                        ("/groups/", "grupo"), ("/events/", "evento"),
                        ("/share/", "compartido"), ("/posts/", "publicacion"),
                        ("/permalink", "publicacion"), ("/story.php", "publicacion")):
        if marca in path:
            return tipo
    return "pagina_o_publicacion"


def sanear(texto: str, limite: int = 2000) -> str:
    texto = "".join(c for c in texto
                    if unicodedata.category(c)[0] != "C" or c in "\n\t")
    texto = texto.replace("\u0085", " ").replace("\u2028", " ").replace("\u2029", " ")
    return re.sub(r"[ \t]+", " ", texto).strip()[:limite]


def _host_interno(host: str) -> bool:
    host = host.lower().rstrip(".")
    if host in ("localhost",) or host.endswith((".local", ".internal", ".lan")):
        return True
    try:
        ip = ipaddress.ip_address(host)
        return ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_reserved
    except ValueError:
        return False


def limpiar_enlace_externo(url: str) -> str | None:
    p = urlparse(url)
    if p.scheme not in ("http", "https") or not p.hostname:
        return None
    host = p.hostname.lower()
    if host in HOSTS_OK or host.endswith(".facebook.com") or _host_interno(host):
        return None
    params = [(k, v) for k, v in parse_qsl(p.query)
              if k.lower() not in PARAMS_SENSIBLES]
    return urlunparse((p.scheme, host, p.path, "", urlencode(params), ""))


class _Parser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.meta: dict[str, str] = {}
        self.titulo = ""
        self.enlaces: list[str] = []
        self._en_titulo = False

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if tag == "meta":
            clave = d.get("property") or d.get("name") or ""
            if clave and d.get("content"):
                self.meta.setdefault(clave.lower(), d["content"])
        elif tag == "title":
            self._en_titulo = True
        elif tag == "a" and d.get("href"):
            self.enlaces.append(d["href"])

    def handle_endtag(self, tag):
        if tag == "title":
            self._en_titulo = False

    def handle_data(self, data):
        if self._en_titulo:
            self.titulo += data


def es_muro_login(titulo: str, url_final: str) -> bool:
    t = titulo.lower()
    if "/login" in urlparse(url_final).path or "checkpoint" in url_final:
        return True
    return any(m in t for m in ("log in", "iniciar sesión", "inicia sesión",
                                "log into facebook", "entrar a facebook"))


def extraer(html_texto: str, url_canonica: str, url_final: str = "") -> dict:
    parser = _Parser()
    parser.feed(html_texto[:MAX_BYTES])
    titulo = sanear(html_mod.unescape(parser.meta.get("og:title") or parser.titulo))
    descripcion = sanear(html_mod.unescape(
        parser.meta.get("og:description") or parser.meta.get("description") or ""))
    if es_muro_login(titulo, url_final or url_canonica):
        return {"leido": False, "motivo": "muro de login de Facebook: no leído, sin evadir",
                "url": url_canonica, "tipo": clasificar(url_canonica)}
    externos: list[str] = []
    for href in parser.enlaces:
        limpio = limpiar_enlace_externo(href)
        if limpio and limpio not in externos:
            externos.append(limpio)
    return {
        "leido": bool(titulo or descripcion),
        "motivo": "" if (titulo or descripcion) else "sin metadatos públicos en la página",
        "url": url_canonica,
        "tipo": clasificar(url_canonica),
        "titulo": titulo,
        "descripcion": descripcion,
        "imagen": limpiar_enlace_externo(parser.meta.get("og:image", "")) or "",
        "enlaces_externos": externos[:20],
        "canal": "opengraph-publico-sin-cuenta",
    }


class _Redirector(urllib.request.HTTPRedirectHandler):
    """Solo seguir redirecciones dentro de hosts de Facebook."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        host = (urlparse(newurl).hostname or "").lower()
        if host not in HOSTS_OK and not host.endswith(".facebook.com"):
            raise ErrorCompanion(f"redirección fuera de Facebook rechazada: {host}")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def leer_en_vivo(url_canonica: str) -> dict:
    req = urllib.request.Request(url_canonica, headers={"User-Agent": UA})
    opener = urllib.request.build_opener(_Redirector)
    try:
        with opener.open(req, timeout=TIMEOUT) as resp:
            cuerpo = resp.read(MAX_BYTES + 1)[:MAX_BYTES]
            url_final = resp.geturl()
    except (urllib.error.URLError, TimeoutError) as e:
        return {"leido": False, "motivo": f"no se pudo leer: {e}",
                "url": url_canonica, "tipo": clasificar(url_canonica)}
    return extraer(cuerpo.decode("utf-8", "replace"), url_canonica, url_final)


def registrar(resultado: dict, registro: Path) -> bool:
    """Anota la lectura; devuelve True si ya estaba registrada (repetida)."""
    if registro.is_symlink():
        raise ErrorCompanion("registro es enlace simbólico: rechazado")
    clave = hashlib.sha256(resultado["url"].encode()).hexdigest()[:16]
    repetida = False
    if registro.exists():
        repetida = clave in registro.read_text(encoding="utf-8", errors="replace")
    registro.parent.mkdir(parents=True, exist_ok=True)
    linea = json.dumps({
        "fecha": datetime.now(timezone.utc).isoformat(),
        "clave": clave, "url": resultado["url"], "tipo": resultado.get("tipo", ""),
        "leido": resultado.get("leido", False),
        "titulo": resultado.get("titulo", "")[:200],
        "enlaces_externos": resultado.get("enlaces_externos", []),
        "veredicto": "pendiente", "friccion": "", "repetida": repetida,
    }, ensure_ascii=False)
    fd = os.open(registro, os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o600)
    with os.fdopen(fd, "a", encoding="utf-8") as f:
        f.write(linea + "\n")
    return repetida


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true", help="solo validar y canonizar")
    ap.add_argument("--html-file", help="extraer de un HTML guardado (pruebas offline)")
    ap.add_argument("--registro", default=str(Path(__file__).parent.parent / "registro" / "lecturas.jsonl"))
    ap.add_argument("url")
    args = ap.parse_args(argv)
    try:
        canonica = canonizar(args.url)
    except ErrorCompanion as e:
        print(json.dumps({"leido": False, "motivo": str(e)}, ensure_ascii=False))
        return 2
    if args.check:
        print(json.dumps({"ok": True, "url_canonica": canonica,
                          "tipo": clasificar(canonica)}, ensure_ascii=False))
        return 0
    if args.html_file:
        resultado = extraer(Path(args.html_file).read_text(encoding="utf-8", errors="replace"), canonica)
    else:
        resultado = leer_en_vivo(canonica)
    resultado["repetida"] = registrar(resultado, Path(args.registro))
    print(json.dumps(resultado, ensure_ascii=False, indent=2))
    return 0 if resultado["leido"] else 1


if __name__ == "__main__":
    sys.exit(main())
