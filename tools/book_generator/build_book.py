# -*- coding: utf-8 -*-
"""
Generador portable del Libro PDF de Estudio:
"Curso de Programación en Flutter — Manual Completo de Estudio y Referencia"

Uso desde la raíz del repositorio (requiere Python 3.10+, pygments y Google Chrome/Edge):
    python tools/book_generator/build_book.py
"""

import glob
import html
import os
import re
import subprocess
import sys
import tempfile

from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import BashLexer, DartLexer, YamlLexer

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_DIR = os.path.abspath(os.path.join(SCRIPT_DIR, "..", ".."))
MARKDOWN_DIR = os.path.join(REPO_DIR, "assets", "markdown")
OUT_PDF = os.path.join(REPO_DIR, "docs", "Libro_Curso_Flutter.pdf")

BROWSER_CANDIDATES = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
]

sys.path.insert(0, SCRIPT_DIR)
from book_chapters_part1 import CHAPTERS_PART1, MODULES
from book_chapters_part2 import CHAPTERS_PART2

ALL_CHAPTERS = {**CHAPTERS_PART1, **CHAPTERS_PART2}


def find_browser() -> str:
    for path in BROWSER_CANDIDATES:
        if os.path.exists(path):
            return path
    raise FileNotFoundError(
        "No se encontró Google Chrome ni Microsoft Edge para exportar el PDF."
    )


def load_course_meta() -> dict:
    meta = {}
    for p in sorted(glob.glob(os.path.join(MARKDOWN_DIR, "*.md"))):
        txt = open(p, encoding="utf-8").read()
        lines = txt.splitlines()
        fname = os.path.basename(p)
        lid = fname.split("_")[0]
        h1 = next(
            (l.lstrip("# ").strip() for l in lines if re.match(r"^#\s+", l)),
            f"Lección {lid}",
        )
        raw_h2s = [l.lstrip("# ").strip() for l in lines if re.match(r"^##\s+", l)]
        h2s = [
            re.sub(r"^[^\w¿¡]+", "", h).strip()
            for h in raw_h2s
            if "tabla de contenido" not in h.lower()
        ]
        meta[lid] = {
            "id": lid,
            "h1": h1,
            "md_file": fname,
            "dart_file": fname.replace(".md", ".dart"),
            "lines": len(lines),
            "h2s": h2s[:8],
        }
    return meta


def format_inline(text: str) -> str:
    escaped = html.escape(text)
    escaped = re.sub(r"`([^`]+)`", r'<code class="inline-code">\1</code>', escaped)
    escaped = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", escaped)
    escaped = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", escaped)
    return escaped


def render_code_block(code: str) -> str:
    stripped = code.strip()
    if stripped.startswith("# En pubspec.yaml") or stripped.startswith("name: curso_web_flutter"):
        lexer = YamlLexer()
    elif stripped.startswith("# Añadir") or stripped.startswith("flutter "):
        lexer = BashLexer()
    else:
        lexer = DartLexer()
    return highlight(stripped, lexer, HtmlFormatter(nowrap=False, cssclass="codehilite"))


def build_html(meta: dict) -> str:
    pygments_css = HtmlFormatter(style="default").get_style_defs(".codehilite")
    total_chapters = sum(len(mod["lessons"]) for mod in MODULES)
    total_lines = sum(meta[lid]["lines"] for mod in MODULES for lid in mod["lessons"] if lid in meta)
    total_questions = sum(len(ALL_CHAPTERS[lid]["questions"]) for mod in MODULES for lid in mod["lessons"])

    toc_blocks = []
    for mod in MODULES:
        ch_items = []
        for lid in mod["lessons"]:
            m = meta[lid]
            ch_items.append(
                f'<li><a href="#cap-{lid}"><span class="toc-num">{lid}</span>'
                f'<span class="toc-title">{html.escape(m["h1"])}</span>'
                f'<span class="toc-lab">{html.escape(m["dart_file"])}</span></a></li>'
            )
        toc_blocks.append(f"""
        <div class="toc-module">
          <div class="toc-module-hdr">
            <span class="mod-pill">Módulo {mod["num"]}</span>
            <span class="toc-mod-name">{html.escape(mod["title"])}</span>
          </div>
          <ul class="toc-list">{''.join(ch_items)}</ul>
        </div>
        """)

    body_sections = []
    answer_key_blocks = []

    for mod in MODULES:
        mod_lessons_list = "".join(
            f'<li><strong>Capítulo {lid}:</strong> {html.escape(meta[lid]["h1"])}</li>'
            for lid in mod["lessons"]
        )
        body_sections.append(f"""
        <section class="module-divider">
          <div class="module-badge">MÓDULO {mod["num"]}</div>
          <h1 class="module-title">{html.escape(mod["title"])}</h1>
          <p class="module-subtitle">{html.escape(mod["subtitle"])}</p>
          <div class="module-roadmap">
            <h3>Capítulos de este módulo</h3>
            <ul>{mod_lessons_list}</ul>
          </div>
        </section>
        """)

        for lid in mod["lessons"]:
            m = meta[lid]
            ch = ALL_CHAPTERS[lid]
            objectives_html = "".join(f"<li>{format_inline(o)}</li>" for o in ch["objectives"])
            h2_chips = "".join(f'<span class="topic-chip">{html.escape(h)}</span>' for h in m["h2s"])
            concepts_html = "".join(
                f'<div class="concept-card"><h4>{html.escape(t)}</h4><p>{format_inline(d)}</p></div>'
                for t, d in ch["concepts"]
            )
            bp_html = "".join(f"<li>{format_inline(b)}</li>" for b in ch["best_practices"])

            letters = ["A", "B", "C", "D"]
            q_html_list, ans_items = [], []
            for idx, (q_text, opts, correct_idx, rationale) in enumerate(ch["questions"], start=1):
                opts_html = "".join(
                    f'<li><span class="opt-letter">{letters[i]})</span> {format_inline(opt)}</li>'
                    for i, opt in enumerate(opts)
                )
                q_html_list.append(
                    f'<div class="quiz-item"><p class="quiz-q"><strong>{idx}.</strong> {format_inline(q_text)}</p>'
                    f'<ul class="quiz-opts">{opts_html}</ul></div>'
                )
                ans_items.append(
                    f'<li><strong>P{idx} → {letters[correct_idx]}</strong> '
                    f'({format_inline(opts[correct_idx])}): {format_inline(rationale)}</li>'
                )

            answer_key_blocks.append(
                f'<div class="ans-chapter"><h4>Capítulo {lid} — {html.escape(m["h1"])}</h4><ul>{"".join(ans_items)}</ul></div>'
            )

            body_sections.append(f"""
            <article class="chapter" id="cap-{lid}">
              <header class="chapter-header">
                <div class="chapter-meta">
                  <span class="meta-badge">Módulo {mod["num"]} · Capítulo {lid}</span>
                  <span class="meta-source">Teoría: {html.escape(m["md_file"])} ({m["lines"]} líneas) · Lab: {html.escape(m["dart_file"])}</span>
                </div>
                <h2 class="chapter-title">{html.escape(m["h1"])}</h2>
              </header>
              <div class="objectives-box"><h3>Objetivos de aprendizaje</h3><ul>{objectives_html}</ul></div>
              <div class="syllabus-strip"><span class="strip-label">Temario cubierto en la guía completa:</span><div class="chips-wrap">{h2_chips}</div></div>
              <h3 class="sec-heading">Conceptos clave y arquitectura</h3>
              <div class="concepts-grid">{concepts_html}</div>
              <div class="code-box">
                <div class="code-box-header"><span>Código esencial · {html.escape(ch["code_title"])}</span><span class="code-lang">Dart / Flutter</span></div>
                {render_code_block(ch["code"])}
              </div>
              <div class="callout-bp"><h4>Buenas prácticas y errores frecuentes</h4><ul>{bp_html}</ul></div>
              <div class="summary-box"><strong>Resumen de repaso rápido:</strong> {format_inline(ch["summary"])}</div>
              <div class="quiz-box"><h4>Autoevaluación del Capítulo {lid}</h4>{''.join(q_html_list)}</div>
            </article>
            """)

    appendix_a = f"""
    <section class="appendix" id="anexo-a">
      <div class="module-badge">ANEXO A</div>
      <h1 class="appendix-title">Solucionario Razonado de Autoevaluación</h1>
      <p class="appendix-intro">Respuestas verificadas y explicación técnica breve para las {total_questions} preguntas de repaso distribuidas a lo largo de los {total_chapters} capítulos.</p>
      <div class="ans-grid">{''.join(answer_key_blocks)}</div>
    </section>
    """

    appendix_b = """
    <section class="appendix" id="anexo-b">
      <div class="module-badge">ANEXO B</div>
      <h1 class="appendix-title">Chuleta de Comandos Esenciales (Flutter, Dart y Git)</h1>
      <p class="appendix-intro">Referencia rápida de línea de comandos para el día a día del desarrollo, pruebas, compilación multiplataforma y control de versiones.</p>
      <table class="cheat-table">
        <thead><tr><th>Área</th><th>Comando</th><th>Descripción</th></tr></thead>
        <tbody>
          <tr><td>Entorno</td><td><code>flutter doctor -v</code></td><td>Verifica SDK, Visual Studio C++, Chrome y dispositivos.</td></tr>
          <tr><td>Dependencias</td><td><code>flutter pub get</code></td><td>Descarga y enlaza las dependencias declaradas en <code>pubspec.yaml</code>.</td></tr>
          <tr><td>Dependencias</td><td><code>flutter pub outdated</code></td><td>Detecta versiones más recientes y paquetes discontinuados.</td></tr>
          <tr><td>Calidad</td><td><code>flutter analyze</code></td><td>Ejecuta el analizador estático y las reglas de <code>analysis_options.yaml</code>.</td></tr>
          <tr><td>Testing</td><td><code>flutter test -r expanded</code></td><td>Ejecuta pruebas unitarias y de widgets con detalle por caso.</td></tr>
          <tr><td>Desarrollo</td><td><code>flutter run -d windows</code></td><td>Lanza la aplicación en Windows Desktop con Hot Reload.</td></tr>
          <tr><td>Desarrollo</td><td><code>flutter run -d chrome</code></td><td>Lanza la aplicación en Google Chrome (Flutter Web).</td></tr>
          <tr><td>Build Web</td><td><code>flutter build web --release</code></td><td>Compila la versión de producción estática en <code>build/web/</code>.</td></tr>
          <tr><td>Build Windows</td><td><code>flutter build windows --release</code></td><td>Compila el ejecutable nativo Win32 x64 y sus DLLs en <code>Release/</code>.</td></tr>
          <tr><td>Limpieza</td><td><code>flutter clean</code></td><td>Elimina cachés de compilación (<code>build/</code> y <code>.dart_tool/</code>).</td></tr>
          <tr><td>Git</td><td><code>git checkout -b rama</code></td><td>Crea y cambia a una rama aislada de trabajo.</td></tr>
          <tr><td>Git</td><td><code>git status -sb &amp;&amp; git log -n 5 --oneline</code></td><td>Inspecciona cambios pendientes y últimos commits locales.</td></tr>
        </tbody>
      </table>
      <div class="colophon">
        <h3>Colofón</h3>
        <p><strong>Curso de Programación en Flutter — Manual Completo de Estudio y Referencia</strong> (Edición v1.1.0, 2026). Compilado a partir de las guías teóricas y laboratorios interactivos del proyecto para su estudio offline y acompañamiento de la aplicación multiplataforma (Web y Windows).</p>
      </div>
    </section>
    """

    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<title>Curso de Programación en Flutter — Manual de Estudio</title>
<style>
  @page {{
    size: A4 portrait;
    margin: 19mm 16mm 18mm 16mm;
    @top-left {{
      content: "Curso de Programación en Flutter";
      font-family: "Segoe UI", Arial, sans-serif;
      font-size: 8pt; color: #64748b; white-space: nowrap;
      vertical-align: bottom; padding-bottom: 5pt; border-bottom: 0.5pt solid #e2e8f0;
    }}
    @top-right {{
      content: "Manual Completo de Estudio · v1.1";
      font-family: "Segoe UI", Arial, sans-serif;
      font-size: 8pt; color: #64748b; white-space: nowrap;
      vertical-align: bottom; padding-bottom: 5pt; border-bottom: 0.5pt solid #e2e8f0;
    }}
    @bottom-center {{
      content: "Página " counter(page) " de " counter(pages);
      font-family: "Segoe UI", Arial, sans-serif; font-size: 8.5pt; color: #475569;
    }}
  }}
  @page :first {{
    margin: 0;
    @top-left {{ content: none; border: none; }}
    @top-right {{ content: none; border: none; }}
    @bottom-center {{ content: none; }}
  }}
  * {{ box-sizing: border-box; }}
  body {{
    font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, Roboto, Arial, sans-serif;
    font-size: 9.6pt; line-height: 1.5; color: #1e293b; margin: 0; padding: 0;
    -webkit-print-color-adjust: exact; print-color-adjust: exact;
  }}
  .cover {{
    width: 210mm; height: 297mm;
    background: linear-gradient(155deg, #0b1939 0%, #153e8a 52%, #1d4ed8 100%);
    color: #fff; padding: 26mm 22mm 22mm 22mm;
    display: flex; flex-direction: column; justify-content: space-between;
    page-break-after: always; position: relative; overflow: hidden;
  }}
  .cover-accent {{ position: absolute; right: -35mm; top: -25mm; width: 120mm; height: 120mm; border-radius: 50%; background: rgba(56,189,248,0.16); }}
  .cover-accent-2 {{ position: absolute; left: -25mm; bottom: 28mm; width: 90mm; height: 90mm; transform: rotate(35deg); background: rgba(96,165,250,0.10); border-radius: 16px; }}
  .cover-top {{ position: relative; z-index: 2; }}
  .cover-kicker {{ display: inline-block; background: rgba(255,255,255,0.14); border: 1px solid rgba(255,255,255,0.28); padding: 5pt 12pt; border-radius: 20pt; font-size: 9pt; letter-spacing: 1.5pt; text-transform: uppercase; font-weight: 600; margin-bottom: 18mm; }}
  .cover-title {{ font-size: 36pt; line-height: 1.12; font-weight: 800; margin: 0 0 8mm 0; letter-spacing: -0.5pt; }}
  .cover-subtitle {{ font-size: 14pt; line-height: 1.45; color: #dbeafe; max-width: 150mm; margin: 0 0 14mm 0; }}
  .cover-stats {{ display: flex; gap: 10mm; margin-top: 8mm; }}
  .stat-card {{ background: rgba(15,23,42,0.32); border: 1px solid rgba(255,255,255,0.18); border-radius: 10px; padding: 10pt 14pt; min-width: 36mm; }}
  .stat-num {{ font-size: 20pt; font-weight: 800; color: #38bdf8; display: block; }}
  .stat-lbl {{ font-size: 8.5pt; color: #e2e8f0; text-transform: uppercase; letter-spacing: 0.6pt; }}
  .cover-bottom {{ position: relative; z-index: 2; border-top: 1px solid rgba(255,255,255,0.22); padding-top: 8mm; display: flex; justify-content: space-between; align-items: flex-end; font-size: 9.5pt; color: #cbd5e1; }}
  .cover-edition {{ font-weight: 700; color: #fff; font-size: 10.5pt; }}
  .frontmatter {{ page-break-after: always; }}
  .frontmatter h1 {{ font-size: 20pt; color: #0f172a; border-bottom: 2.5pt solid #2563eb; padding-bottom: 6pt; margin-top: 0; }}
  .guide-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 10pt; margin: 12pt 0; }}
  .guide-card {{ background: #f8fafc; border: 1px solid #e2e8f0; border-left: 3.5pt solid #2563eb; border-radius: 6px; padding: 9pt 11pt; }}
  .guide-card h3 {{ margin: 0 0 4pt 0; font-size: 10.5pt; color: #1e3a8a; }}
  .guide-card p {{ margin: 0; font-size: 9pt; color: #334155; }}
  .meta-table {{ width: 100%; border-collapse: collapse; margin-top: 14pt; font-size: 9pt; }}
  .meta-table th, .meta-table td {{ border: 1px solid #cbd5e1; padding: 6pt 8pt; text-align: left; }}
  .meta-table th {{ background: #eff6ff; color: #1e3a8a; width: 32%; }}
  .toc-page {{ page-break-after: always; }}
  .toc-page h1 {{ font-size: 17pt; color: #0f172a; border-bottom: 2pt solid #2563eb; padding-bottom: 4pt; margin: 0 0 7pt 0; }}
  .toc-module {{ margin-bottom: 5pt; break-inside: avoid; }}
  .toc-module-hdr {{ background: #eff6ff; border-left: 3pt solid #1d4ed8; padding: 2.5pt 7pt; margin-bottom: 1.5pt; display: flex; align-items: center; gap: 6pt; }}
  .mod-pill {{ background: #1d4ed8; color: #fff; font-size: 7pt; font-weight: 700; padding: 1pt 5pt; border-radius: 10pt; text-transform: uppercase; white-space: nowrap; }}
  .toc-mod-name {{ font-weight: 700; color: #0f172a; font-size: 8.6pt; }}
  .toc-list {{ list-style: none; margin: 0; padding: 0 0 0 4pt; }}
  .toc-list li {{ border-bottom: 0.5pt dotted #cbd5e1; padding: 1pt 0; }}
  .toc-list a {{ text-decoration: none; color: #1e293b; display: flex; align-items: baseline; gap: 5pt; font-size: 7.9pt; line-height: 1.28; }}
  .toc-num {{ font-weight: 700; color: #2563eb; min-width: 15pt; }}
  .toc-title {{ flex: 1; }}
  .toc-lab {{ font-family: Consolas, monospace; font-size: 6.8pt; color: #64748b; }}
  .module-divider {{ page-break-before: always; page-break-after: always; padding: 36mm 14mm 20mm 14mm; background: linear-gradient(180deg, #f8fafc 0%, #eff6ff 100%); border: 1px solid #dbeafe; border-radius: 12px; min-height: 225mm; display: flex; flex-direction: column; justify-content: center; }}
  .module-badge {{ display: inline-block; background: #1d4ed8; color: #fff; font-weight: 800; font-size: 9pt; letter-spacing: 1.5pt; padding: 4pt 12pt; border-radius: 16pt; width: fit-content; margin-bottom: 10pt; }}
  .module-title {{ font-size: 26pt; color: #0f172a; margin: 0 0 8pt 0; line-height: 1.18; }}
  .module-subtitle {{ font-size: 12pt; color: #475569; margin: 0 0 18pt 0; }}
  .module-roadmap {{ background: #fff; border: 1px solid #cbd5e1; border-left: 4pt solid #2563eb; border-radius: 8px; padding: 12pt 16pt; }}
  .module-roadmap h3 {{ margin: 0 0 8pt 0; font-size: 10.5pt; color: #1e3a8a; text-transform: uppercase; letter-spacing: 0.6pt; }}
  .module-roadmap ul {{ margin: 0; padding-left: 16pt; }}
  .module-roadmap li {{ margin-bottom: 5pt; font-size: 10pt; }}
  .chapter {{ page-break-before: always; }}
  .chapter-header {{ border-bottom: 2pt solid #2563eb; padding-bottom: 6pt; margin-bottom: 10pt; }}
  .chapter-meta {{ display: flex; justify-content: space-between; align-items: center; gap: 8pt; margin-bottom: 4pt; }}
  .meta-badge {{ background: #dbeafe; color: #1e40af; font-weight: 700; font-size: 8pt; padding: 2pt 8pt; border-radius: 10pt; text-transform: uppercase; white-space: nowrap; flex-shrink: 0; }}
  .meta-source {{ font-family: Consolas, monospace; font-size: 7pt; color: #64748b; text-align: right; }}
  .chapter-title {{ font-size: 16.5pt; color: #0f172a; margin: 0; line-height: 1.22; }}
  .objectives-box {{ background: #f0f9ff; border: 1px solid #bae6fd; border-left: 3.5pt solid #0284c7; border-radius: 6px; padding: 8pt 11pt; margin-bottom: 8pt; break-inside: avoid; }}
  .objectives-box h3 {{ margin: 0 0 4pt 0; font-size: 9.5pt; color: #0369a1; text-transform: uppercase; letter-spacing: 0.4pt; }}
  .objectives-box ul {{ margin: 0; padding-left: 15pt; }}
  .objectives-box li {{ margin-bottom: 2pt; font-size: 9pt; }}
  .syllabus-strip {{ margin-bottom: 9pt; break-inside: avoid; }}
  .strip-label {{ font-size: 8pt; font-weight: 700; color: #64748b; text-transform: uppercase; display: block; margin-bottom: 3pt; }}
  .chips-wrap {{ display: flex; flex-wrap: wrap; gap: 4pt; }}
  .topic-chip {{ background: #f1f5f9; border: 1px solid #cbd5e1; color: #334155; font-size: 7.6pt; padding: 1.5pt 6pt; border-radius: 4px; }}
  .sec-heading {{ font-size: 11pt; color: #1e3a8a; margin: 8pt 0 6pt 0; break-after: avoid; }}
  .concepts-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 7pt; margin-bottom: 9pt; }}
  .concept-card {{ background: #fff; border: 1px solid #e2e8f0; border-top: 2.5pt solid #3b82f6; border-radius: 6px; padding: 7pt 9pt; break-inside: avoid; }}
  .concept-card h4 {{ margin: 0 0 3pt 0; font-size: 9.3pt; color: #0f172a; }}
  .concept-card p {{ margin: 0; font-size: 8.6pt; color: #334155; line-height: 1.42; }}
  .inline-code {{ font-family: "Cascadia Code", Consolas, "Courier New", monospace; font-size: 8.2pt; background: #f1f5f9; color: #1d4ed8; padding: 0.5pt 3pt; border-radius: 3px; }}
  .code-box {{ border: 1px solid #cbd5e1; border-radius: 6px; overflow: hidden; margin: 9pt 0; break-inside: avoid; }}
  .code-box-header {{ background: #1e293b; color: #f8fafc; padding: 4.5pt 9pt; font-size: 8.3pt; font-weight: 600; display: flex; justify-content: space-between; }}
  .code-lang {{ color: #38bdf8; font-family: Consolas, monospace; font-size: 7.8pt; }}
  .codehilite {{ background: #f8fafc !important; margin: 0; padding: 7pt 9pt; }}
  .codehilite pre {{ margin: 0; font-family: "Cascadia Code", Consolas, "Courier New", monospace; font-size: 7.8pt; line-height: 1.38; white-space: pre-wrap; word-break: break-word; }}
  {pygments_css}
  .callout-bp {{ background: #fefce8; border: 1px solid #fde047; border-left: 3.5pt solid #ca8a04; border-radius: 6px; padding: 7pt 10pt; margin: 8pt 0; break-inside: avoid; }}
  .callout-bp h4 {{ margin: 0 0 4pt 0; font-size: 9.2pt; color: #854d0e; text-transform: uppercase; }}
  .callout-bp ul {{ margin: 0; padding-left: 15pt; }}
  .callout-bp li {{ font-size: 8.6pt; margin-bottom: 2pt; color: #422006; }}
  .summary-box {{ background: #ecfdf5; border: 1px solid #a7f3d0; border-left: 3.5pt solid #059669; border-radius: 6px; padding: 7pt 10pt; margin: 8pt 0; font-size: 8.9pt; color: #064e3b; break-inside: avoid; }}
  .quiz-box {{ background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 6px; padding: 8pt 10pt; margin-top: 8pt; break-inside: avoid; }}
  .quiz-box h4 {{ margin: 0 0 6pt 0; font-size: 9.4pt; color: #1e3a8a; border-bottom: 1px solid #e2e8f0; padding-bottom: 3pt; }}
  .quiz-item {{ margin-bottom: 6pt; break-inside: avoid; }}
  .quiz-item:last-child {{ margin-bottom: 0; }}
  .quiz-q {{ margin: 0 0 2.5pt 0; font-size: 8.6pt; color: #0f172a; }}
  .quiz-opts {{ list-style: none; margin: 0; padding: 0 0 0 8pt; display: grid; grid-template-columns: 1fr 1fr; gap: 2pt 10pt; }}
  .quiz-opts li {{ font-size: 8.2pt; color: #334155; }}
  .opt-letter {{ font-weight: 700; color: #2563eb; }}
  .appendix {{ page-break-before: always; }}
  .appendix-title {{ font-size: 19pt; color: #0f172a; margin: 4pt 0 6pt 0; border-bottom: 2pt solid #2563eb; padding-bottom: 5pt; }}
  .appendix-intro {{ font-size: 9.4pt; color: #475569; margin: 0 0 10pt 0; }}
  .ans-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 7pt; }}
  .ans-chapter {{ background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 6px; padding: 6pt 8pt; break-inside: avoid; }}
  .ans-chapter h4 {{ margin: 0 0 4pt 0; font-size: 8.5pt; color: #1e3a8a; border-bottom: 0.5pt solid #cbd5e1; padding-bottom: 2pt; }}
  .ans-chapter ul {{ margin: 0; padding-left: 12pt; }}
  .ans-chapter li {{ font-size: 7.7pt; margin-bottom: 2.5pt; color: #334155; line-height: 1.35; }}
  .ans-chapter .inline-code {{ font-size: 7.2pt; }}
  .cheat-table {{ width: 100%; border-collapse: collapse; font-size: 8.7pt; margin-top: 8pt; }}
  .cheat-table th, .cheat-table td {{ border: 1px solid #cbd5e1; padding: 6pt 8pt; text-align: left; }}
  .cheat-table th {{ background: #1e3a8a; color: #fff; }}
  .cheat-table tr:nth-child(even) td {{ background: #f8fafc; }}
  .cheat-table code {{ font-family: Consolas, monospace; color: #1d4ed8; font-weight: 600; font-size: 8.3pt; }}
  .colophon {{ margin-top: 18pt; background: #eff6ff; border: 1px solid #bfdbfe; border-radius: 8px; padding: 12pt 14pt; font-size: 8.8pt; color: #1e3a8a; }}
  .colophon h3 {{ margin: 0 0 4pt 0; font-size: 10pt; }}
</style>
</head>
<body>
  <section class="cover">
    <div class="cover-accent"></div>
    <div class="cover-accent-2"></div>
    <div class="cover-top">
      <div class="cover-kicker">Manual Oficial de Estudio y Referencia</div>
      <h1 class="cover-title">Curso de Programación en Flutter</h1>
      <p class="cover-subtitle">Guía completa y estructurada para el estudio de Flutter y Dart: desde widgets fundamentales y gestión de estado hasta arquitectura limpia, rendimiento y distribución multiplataforma en Web y Windows.</p>
      <div class="cover-stats">
        <div class="stat-card"><span class="stat-num">{len(MODULES)}</span><span class="stat-lbl">Módulos</span></div>
        <div class="stat-card"><span class="stat-num">{total_chapters}</span><span class="stat-lbl">Capítulos</span></div>
        <div class="stat-card"><span class="stat-num">{total_questions}</span><span class="stat-lbl">Preguntas Test</span></div>
        <div class="stat-card"><span class="stat-num">v1.1</span><span class="stat-lbl">Flutter 3.41 / Dart 3</span></div>
      </div>
    </div>
    <div class="cover-bottom">
      <div>
        <div class="cover-edition">Curso de Programación en Flutter · Edición 1.1 (2026)</div>
        <div>Basado en las {total_lines:,} líneas de teoría Markdown y {total_chapters} laboratorios en vivo del proyecto.</div>
      </div>
      <div>Formato A4 · Estudio Offline</div>
    </div>
  </section>

  <section class="frontmatter">
    <h1>Cómo aprovechar este Manual de Estudio</h1>
    <p>Este libro sintetiza, ordena y estructura pedagógicamente las <strong>{total_chapters} lecciones completas</strong> contenidas en la aplicación interactiva <em>Curso de Programación en Flutter</em>.</p>
    <div class="guide-grid">
      <div class="guide-card"><h3>1. Estructura modular progresiva</h3><p>Los temas se organizan en {len(MODULES)} módulos temáticos ordenados de menor a mayor complejidad, conservando la numeración exacta de la aplicación.</p></div>
      <div class="guide-card"><h3>2. Enlace directo con los laboratorios</h3><p>Cada capítulo indica el archivo teórico completo (<code>assets/markdown/</code>) y el laboratorio ejecutable (<code>lib/lessons/</code>).</p></div>
      <div class="guide-card"><h3>3. Código actualizado a Flutter 3.41</h3><p>Todos los ejemplos reflejan prácticas vigentes en Dart 3 y Flutter 3.41 (<code>withValues</code>, <code>RadioGroup</code>, <code>onAcceptWithDetails</code>, <code>Isolate.run</code>, <code>flutter_bootstrap.js</code>).</p></div>
      <div class="guide-card"><h3>4. Autoevaluación con solucionario</h3><p>Cada capítulo cierra con preguntas de control ({total_questions} en total) cuyas respuestas razonadas se encuentran en el <strong>Anexo A</strong>.</p></div>
    </div>
    <table class="meta-table">
      <tr><th>Título de la obra</th><td>Curso de Programación en Flutter — Manual Completo de Estudio y Referencia</td></tr>
      <tr><th>Edición y versión</th><td>Versión 1.1.0 · Año 2026</td></tr>
      <tr><th>Plataformas del curso</th><td>Flutter Web y Windows Desktop (x64) · Compatible con Dart 3.11+ / Flutter 3.41+</td></tr>
      <tr><th>Fuente académica</th><td>Guías en <code>assets/markdown/</code> y laboratorios en <code>lib/lessons/</code></td></tr>
      <tr><th>Documentación técnica</th><td><code>docs/ARQUITECTURA_Y_PROYECTO.md</code></td></tr>
    </table>
  </section>

  <section class="toc-page">
    <h1>Índice General</h1>
    {''.join(toc_blocks)}
    <div class="toc-module">
      <div class="toc-module-hdr"><span class="mod-pill">Anexos</span><span class="toc-mod-name">Solucionario y Referencia Rápida</span></div>
      <ul class="toc-list">
        <li><a href="#anexo-a"><span class="toc-num">A</span><span class="toc-title">Solucionario Razonado de Autoevaluación ({total_questions} preguntas)</span><span class="toc-lab">Capítulos 01–{total_chapters:02d}</span></a></li>
        <li><a href="#anexo-b"><span class="toc-num">B</span><span class="toc-title">Chuleta de Comandos Esenciales (Flutter, Dart y Git)</span><span class="toc-lab">CLI Reference</span></a></li>
      </ul>
    </div>
  </section>

  {''.join(body_sections)}
  {appendix_a}
  {appendix_b}
</body>
</html>
"""


def main():
    import shutil

    meta = load_course_meta()
    html_doc = build_html(meta)
    browser = find_browser()
    os.makedirs(os.path.dirname(OUT_PDF), exist_ok=True)
    work_dir = tempfile.mkdtemp(prefix="book_pdf_build_")
    tmp_html = os.path.join(work_dir, "book.html")
    tmp_pdf = os.path.join(work_dir, "book.pdf")
    profile_dir = os.path.join(work_dir, "chrome_profile")
    try:
        with open(tmp_html, "w", encoding="utf-8") as f:
            f.write(html_doc)
        file_url = "file:///" + tmp_html.replace("\\", "/")
        cmd = [
            browser,
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            f"--user-data-dir={profile_dir}",
            "--no-pdf-header-footer",
            f"--print-to-pdf={tmp_pdf}",
            file_url,
        ]
        res = subprocess.run(cmd, capture_output=True, text=True)
        if res.returncode != 0 or not os.path.exists(tmp_pdf) or os.path.getsize(tmp_pdf) == 0:
            print("STDERR:", res.stderr)
            sys.exit(res.returncode or 1)
        shutil.copyfile(tmp_pdf, OUT_PDF)
        print(f"PDF generado con éxito: {OUT_PDF} ({os.path.getsize(OUT_PDF) / 1024:.1f} KB)")
    finally:
        shutil.rmtree(work_dir, ignore_errors=True)


if __name__ == "__main__":
    main()
