#!/usr/bin/env python3
"""Compacta o HTML de um documento SEI para leitura de estilo.

Entrada: arquivo com a saída de sei_ler_documento(formato="html"), seja o JSON
{"result": "..."} que o harness salva quando a resposta é grande, seja HTML puro.

Uso:
  python3 -I seihtml.py ARQUIVO [ARQUIVO...]   # uma linha por parágrafo: [tag.Classe] texto
  python3 -I seihtml.py --css ARQUIVO          # lista as classes CSS definidas no <style> do documento
  python3 -I seihtml.py --raw TRECHO ARQUIVO   # HTML original em volta de cada ocorrência de TRECHO

Marcas na saída: **negrito**, _itálico_, __sublinhado__, ⏎ = <br>,
⟦ref:N⟧ = link SEI para outro documento, ⟦unidade id=N:Texto⟧ = âncora de unidade,
[img] = imagem, (vazio) = parágrafo em branco.
"""
import html
import json
import re
import sys
from typing import cast


def unwrap(raw: str) -> str:
    """Tira o HTML do JSON {"result": "..."} salvo pelo harness; devolve raw se não for esse JSON."""
    try:
        data = cast(object, json.loads(raw))
    except ValueError:
        return raw
    if not isinstance(data, dict):
        return raw
    result = cast(dict[str, object], data).get("result")
    return result if isinstance(result, str) else raw


def load(path: str) -> str:
    raw = unwrap(open(path, encoding="utf-8", errors="replace").read())
    if "&lt;" in raw[:2000]:
        raw = html.unescape(raw)
    return re.sub(r'data:[^"\')]+', "data:...", raw)


def css_classes(s: str) -> list[str]:
    styles = " ".join(re.findall(r"(?is)<style[^>]*>(.*?)</style>", s))
    return sorted(set(re.findall(r"p\.([^\s{.,:]+)\s*\{", html.unescape(styles))))


def inline(inner: str) -> str:
    rules = [
        (r"(?i)<br\s*/?>", " ⏎ "),
        (r"(?is)<(strong|b)\b[^>]*>|</(strong|b)>", "**"),
        (r"(?is)<(em|i)\b[^>]*>|</(em|i)>", "_"),
        (r"(?is)<u\b[^>]*>|</u>", "__"),
        (r"(?is)<img[^>]*>", "[img]"),
        (r"(?is)<[^>]+>", ""),
    ]
    for pattern, repl in rules:
        inner = re.sub(pattern, repl, inner)
    return re.sub(r"\s+", " ", html.unescape(inner)).strip()


def paragraphs(s: str) -> list[str]:
    for pattern in (r"(?is)<head.*?</head>", r"(?is)<style.*?</style>",
                    r"(?is)<script.*?</script>", r"(?is)<div unselectable.*?</div>"):
        s = re.sub(pattern, "", s)
    s = re.sub(r'(?is)<a [^>]*class="[^"]*ancora_?sei[^"]*"[^>]*>(.*?)</a>', r"⟦ref:\1⟧", s)
    s = re.sub(r"(?is)<a [^>]*protocolo_visualizar[^>]*>(.*?)</a>", r"⟦ref:\1⟧", s)
    s = re.sub(r'(?is)<span [^>]*class="[^"]*ancoraSei[^"]*"[^>]*data-id="(\d+)"[^>]*>(.*?)</span>',
               r"⟦unidade id=\1:\2⟧", s)
    out: list[str] = []
    for tag in re.finditer(r"(?is)<(p|td|th|h\d|li)(\s[^>]*)?>(.*?)</\1>", s):
        name: str = tag.group(1)
        attrs = html.unescape(tag.group(2) or "")
        inner: str = tag.group(3)
        cls = re.search(r'class="([^"]*)"', attrs)
        text = inline(inner) or "(vazio)"
        out.append(f"[{name}.{cls.group(1) if cls else '-'}] {text}")
    return out


def raw_around(s: str, needle: str, width: int = 600) -> list[str]:
    body = re.sub(r"(?is)<head.*?</head>", "", s)
    return [body[max(m.start() - width, 0):m.end() + width]
            for m in re.finditer(re.escape(needle), body)]


def main(argv: list[str]) -> None:
    if not argv:
        sys.exit(__doc__)
    if argv[0] == "--css":
        for path in argv[1:]:
            print(f"##### {path}")
            print("\n".join(css_classes(load(path))) or "(documento sem <style>)")
        return
    if argv[0] == "--raw":
        needle = argv[1]
        for path in argv[2:]:
            print(f"##### {path}")
            print("\n-----\n".join(raw_around(load(path), needle)) or f"(trecho {needle!r} não encontrado)")
        return
    for path in argv:
        print(f"##### {path}")
        print("\n".join(paragraphs(load(path))))


if __name__ == "__main__":
    main(sys.argv[1:])
