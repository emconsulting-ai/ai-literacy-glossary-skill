#!/usr/bin/env python3
"""Valida um glossário de literacia em IA (JSON) e exporta para .docx e/ou .md.

Uso:
  python build_glossary.py glossary.json --docx saida.docx --md saida.md
  python build_glossary.py glossary.json --docx-por-nivel pasta_saida/

Requer python-docx para saída .docx (pip install python-docx).
"""
import argparse
import json
import sys
from pathlib import Path

REQUIRED = ["termo", "nivel", "definicao", "ilustrando_o_conceito", "exemplo_pratico"]


def validate(data):
    """Retorna (erros, avisos)."""
    errors, warnings = [], []
    entries = data.get("verbetes", [])
    if not entries:
        errors.append("Nenhum verbete encontrado em 'verbetes'.")
    terms = [e.get("termo", "") for e in entries]
    seen = set()
    for t in terms:
        if t.lower() in seen:
            errors.append(f"Termo duplicado: {t}")
        seen.add(t.lower())
    for e in entries:
        name = e.get("termo", "<sem termo>")
        for f in REQUIRED:
            if not e.get(f):
                errors.append(f"{name}: campo obrigatório ausente '{f}'")
        lvl = e.get("nivel")
        if not isinstance(lvl, int) or not 1 <= lvl <= 12:
            errors.append(f"{name}: 'nivel' deve ser inteiro de 1 a 12")
        src = e.get("fonte")
        if src is not None and not (isinstance(src, dict) and src.get("url", "").startswith("http")):
            errors.append(f"{name}: 'fonte' deve ser null ou {{titulo, url}}")
        for rel in e.get("veja_tambem", []) or []:
            if rel.lower() not in seen:
                warnings.append(f"{name}: 'veja_tambem' aponta para termo inexistente: {rel}")
        for f in ("definicao", "ilustrando_o_conceito", "exemplo_pratico"):
            if "—" in (e.get(f) or ""):
                warnings.append(f"{name}: travessão (—) em '{f}'; prefira vírgula ou ponto")
    return errors, warnings


def sorted_entries(data):
    return sorted(data["verbetes"], key=lambda e: (e["nivel"], e["termo"].lower()))


def to_markdown(data, entries):
    out = [f"# {data.get('titulo', 'Glossário de IA')}", ""]
    current = None
    notes = []
    for e in entries:
        if e["nivel"] != current:
            current = e["nivel"]
            out += [f"## Nível {current}", ""]
        out += [f"### {e['termo']}", "", e["definicao"], "",
                f"**Ilustrando o conceito.** {e['ilustrando_o_conceito']}", "",
                f"**Exemplo prático.** {e['exemplo_pratico']}"]
        if e.get("fonte"):
            notes.append(e["fonte"])
            out[-1] += f" [^{len(notes)}]"
        out.append("")
        if e.get("veja_tambem"):
            out += [f"*Veja também:* {', '.join(e['veja_tambem'])}", ""]
    for i, n in enumerate(notes, 1):
        out.append(f"[^{i}]: {n['titulo']}. {n['url']}")
    return "\n".join(out) + "\n"


def to_docx(data, entries, path):
    try:
        from docx import Document
        from docx.shared import Pt
    except ImportError:
        sys.exit("python-docx não instalado: pip install python-docx")
    doc = Document()
    style = doc.styles["Normal"]
    style.font.name = "Calibri"
    style.font.size = Pt(11)
    doc.add_heading(data.get("titulo", "Glossário de IA"), 0)
    if data.get("publico"):
        doc.add_paragraph(f"Público: {data['publico']}")
    current = None
    for e in entries:
        if e["nivel"] != current:
            current = e["nivel"]
            doc.add_heading(f"Nível {current}", 1)
        doc.add_heading(e["termo"], 2)
        doc.add_paragraph(e["definicao"])
        p = doc.add_paragraph()
        p.add_run("Ilustrando o conceito. ").bold = True
        p.add_run(e["ilustrando_o_conceito"])
        p = doc.add_paragraph()
        p.add_run("Exemplo prático. ").bold = True
        p.add_run(e["exemplo_pratico"])
        if e.get("fonte"):
            # python-docx não cria notas de rodapé nativas; a fonte vai em linha menor logo abaixo.
            src = doc.add_paragraph()
            r = src.add_run(f"Fonte: {e['fonte']['titulo']}. {e['fonte']['url']}")
            r.font.size = Pt(8)
            r.italic = True
        if e.get("veja_tambem"):
            r = doc.add_paragraph().add_run("Veja também: " + ", ".join(e["veja_tambem"]))
            r.italic = True
    doc.save(path)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("json_file")
    ap.add_argument("--docx")
    ap.add_argument("--md")
    ap.add_argument("--docx-por-nivel", help="pasta para gerar um .docx por nível")
    args = ap.parse_args()

    data = json.loads(Path(args.json_file).read_text(encoding="utf-8"))
    errors, warnings = validate(data)
    for w in warnings:
        print("AVISO:", w)
    if errors:
        for e in errors:
            print("ERRO:", e)
        sys.exit(1)
    entries = sorted_entries(data)
    print(f"OK: {len(entries)} verbetes válidos")

    if args.md:
        Path(args.md).write_text(to_markdown(data, entries), encoding="utf-8")
        print("Markdown:", args.md)
    if args.docx:
        to_docx(data, entries, args.docx)
        print("DOCX:", args.docx)
    if args.docx_por_nivel:
        outdir = Path(args.docx_por_nivel)
        outdir.mkdir(parents=True, exist_ok=True)
        for lvl in sorted({e["nivel"] for e in entries}):
            sub = [e for e in entries if e["nivel"] == lvl]
            p = outdir / f"nivel-{lvl:02d}.docx"
            to_docx(data, sub, p)
            print("DOCX:", p)


if __name__ == "__main__":
    main()
