"""Gera o PDF do documento final (issue #33, C-9).

Converte docs/documento-final.md em HTML e imprime em PDF com o Chrome (ou o
Edge) em modo headless. Os links para arquivos do repositório viram links do
GitHub, para funcionarem no PDF; as âncoras internas seguem o formato do
GitHub; as imagens entram no PDF.

Uso (na raiz do repositório):
    pip install markdown
    python scripts/gerar_pdf.py

Saída: docs/documento-final.pdf
"""

from __future__ import annotations

import re
import subprocess
import tempfile
from pathlib import Path

import markdown

RAIZ = Path(__file__).resolve().parents[1]
ENTRADA = RAIZ / "docs" / "documento-final.md"
SAIDA = RAIZ / "docs" / "documento-final.pdf"
REPO = "https://github.com/ArlindoSPJr/Lab05-ExperimentacaoDeSoftware/blob/main/"
NAVEGADORES = [
    Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
    Path(r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"),
    Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
    Path("/usr/bin/google-chrome"),
    Path("/usr/bin/chromium"),
]

CSS = """
@page { size: A4; margin: 18mm 15mm; }
body { font-family: "Segoe UI", Arial, sans-serif; font-size: 10.5pt; line-height: 1.45; color: #1f2328; }
h1 { font-size: 20pt; margin-bottom: 4pt; }
h2 { font-size: 15pt; border-bottom: 1px solid #d0d7de; padding-bottom: 3pt; margin-top: 22pt; break-after: avoid; }
h3 { font-size: 12.5pt; margin-top: 16pt; break-after: avoid; }
h4 { font-size: 11pt; break-after: avoid; }
table { border-collapse: collapse; width: 100%; font-size: 8.5pt; margin: 8pt 0; break-inside: auto; }
th, td { border: 1px solid #d0d7de; padding: 3pt 5pt; vertical-align: top; text-align: left; }
th { background: #f6f8fa; }
tr { break-inside: avoid; }
code { font-family: Consolas, monospace; font-size: 9pt; background: #f6f8fa; padding: 0 2pt; border-radius: 3px; }
blockquote { border-left: 3px solid #d0d7de; margin: 8pt 0; padding: 2pt 10pt; color: #57606a; }
img { max-width: 100%; display: block; margin: 8pt auto; break-inside: avoid; }
a { color: #0969da; text-decoration: none; }
"""


def slug_github(texto: str, separador: str = "-") -> str:
    """Âncora no formato do GitHub: minúsculas, sem pontuação, espaços viram hífens."""
    texto = re.sub(r"<[^>]+>", "", texto).strip().lower()
    texto = re.sub(r"[^\w\- ]", "", texto)
    return texto.replace(" ", separador)


def ajustar_links(html: str) -> str:
    """Links relativos viram URLs do GitHub; imagens relativas viram caminhos locais absolutos."""

    def href(m: re.Match) -> str:
        alvo = m.group(1)
        if alvo.startswith(("http://", "https://", "#", "mailto:")):
            return m.group(0)
        caminho, _, ancora = alvo.partition("#")
        relativo = (ENTRADA.parent / caminho).resolve().relative_to(RAIZ).as_posix()
        return f'href="{REPO}{relativo}{"#" + ancora if ancora else ""}"'

    def src(m: re.Match) -> str:
        alvo = m.group(1)
        if alvo.startswith(("http://", "https://", "data:", "file:")):
            return m.group(0)
        return f'src="{(ENTRADA.parent / alvo).resolve().as_uri()}"'

    html = re.sub(r'href="([^"]+)"', href, html)
    return re.sub(r'src="([^"]+)"', src, html)


def navegador() -> Path:
    for caminho in NAVEGADORES:
        if caminho.exists():
            return caminho
    raise FileNotFoundError("Chrome ou Edge não encontrado; ajuste NAVEGADORES em scripts/gerar_pdf.py")


def main() -> None:
    texto = ENTRADA.read_text(encoding="utf-8")
    corpo = markdown.markdown(
        texto,
        extensions=["tables", "fenced_code", "sane_lists", "toc"],
        extension_configs={"toc": {"slugify": slug_github}},
    )
    html = (
        '<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">'
        f"<title>Documento final — Lab05</title><style>{CSS}</style></head>"
        f"<body>{ajustar_links(corpo)}</body></html>"
    )
    with tempfile.TemporaryDirectory() as tmp:
        arquivo = Path(tmp) / "documento-final.html"
        arquivo.write_text(html, encoding="utf-8")
        subprocess.run(
            [str(navegador()), "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
             f"--print-to-pdf={SAIDA}", arquivo.as_uri()],
            check=True, capture_output=True, timeout=180,
        )
    print(f"PDF gerado em {SAIDA}")


if __name__ == "__main__":
    main()
