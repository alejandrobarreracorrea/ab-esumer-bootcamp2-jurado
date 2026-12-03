#!/usr/bin/env python3
"""Retroalimentación del Bootcamp 2 Carsystem 360 para una mesa.

Lee la calificación de una mesa (JSON), la valida contra la rúbrica del nivel, calcula la nota ponderada,
genera el HTML para estudiantes (solo nota y comentarios) y actualiza la hoja de notas del jurado.

Uso:
    python tools/retro.py mesa.json [--out salida/] [--pdf]

Solo biblioteca estándar (Python 3.9+). El PDF usa Chrome/Chromium/Edge en modo headless si está instalado;
si no, abre el HTML en el navegador e imprímelo como PDF.
"""
from __future__ import annotations

import argparse
import csv
import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

WEIGHTS: dict[str, dict[str, int]] = {
    "intermedio": {"flow": 25, "dashboard": 15, "security": 15, "business": 15, "teamwork": 15, "ai": 10,
                   "architecture": 5},
    "alto": {"flow": 25, "dashboard": 15, "security": 15, "business": 15, "teamwork": 15, "ai": 10,
             "reproducible": 5},
}
NAMES = {
    "flow": "El flujo funciona",
    "dashboard": "Tablero e indicadores",
    "security": "Seguridad y nube",
    "business": "Frente de negocio",
    "teamwork": "Aportes y trabajo en equipo",
    "ai": "Uso responsable de la IA",
    "architecture": "Arquitectura sencilla",
    "reproducible": "Ejecución reproducible",
}
NIVEL_TXT = {"intermedio": "Nivel intermedio · prototipo funcional", "alto": "Nivel alto · producto mínimo viable"}
CSV_HEADER = ["mesa", "jurado", "nivel", *NAMES.keys(), "nota_final"]


def load(path) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8"))


_SCORE = re.compile(r"-?[0-9](\.[05]0*)?")


def _to_score(value, key: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float, str)):
        raise ValueError(f"La nota de «{key}» no es un número: {value!r}")
    text = str(value).replace(",", ".").strip()
    if not _SCORE.fullmatch(text):
        raise ValueError(f"La nota de «{key}» debe ir de 0 a 5 en pasos de 0,5 (llegó {value!r})")
    n = abs(float(text))
    if n > 5 or (float(text) < 0 and n != 0):
        raise ValueError(f"La nota de «{key}» debe ir de 0 a 5 en pasos de 0,5 (llegó {value!r})")
    return n + 0.0


def validate(data: dict) -> None:
    """Valida y normaliza en el sitio (nivel en minúscula, notas como float). Lanza ValueError en español."""
    if not isinstance(data, dict):
        raise ValueError("El JSON de la mesa debe ser un objeto (ver plantillas/mesa-ejemplo.json)")
    nivel = str(data.get("nivel") or "").strip().lower()
    if nivel not in WEIGHTS:
        raise ValueError("Falta el nivel de la mesa (intermedio o alto): pregúntale al jurado antes de calificar")
    data["nivel"] = nivel
    for campo in ("mesa", "jurado"):
        valor = data.get(campo)
        valor = "" if valor is None else re.sub(r"\s+", " ", str(valor)).strip()
        if not valor:
            raise ValueError(f"Falta «{campo}»")
        data[campo] = valor
    crit = data.get("criterios") or {}
    if not isinstance(crit, dict):
        raise ValueError("«criterios» debe ser un objeto con una entrada por criterio")
    esperados = set(WEIGHTS[nivel])
    faltan = sorted(esperados - set(crit))
    sobran = sorted(set(crit) - esperados)
    if faltan:
        raise ValueError(f"Faltan criterios del nivel {nivel}: {', '.join(faltan)}")
    if sobran:
        raise ValueError(f"Criterios que no son del nivel {nivel}: {', '.join(sobran)}")
    for key in WEIGHTS[nivel]:
        item = crit[key]
        if not isinstance(item, dict):
            raise ValueError(f"El criterio «{key}» debe tener nota, bien y mejorar")
        item["nota"] = _to_score(item.get("nota"), key)


def final_score(data: dict) -> float:
    validate(data)
    pesos = WEIGHTS[data["nivel"]]
    total = sum(data["criterios"][k]["nota"] * p for k, p in pesos.items()) / 100
    return round(total + 1e-9, 2)


def _fmt(n: float) -> str:
    return f"{n:.2f}".replace(".", ",")


def safe_filename(mesa: str, jurado: str) -> str:
    def clean(s: str, limit: int) -> str:
        s = re.sub(r"[\x00-\x1f\x7f]+", "", str(s))
        s = re.sub(r'[/\\:*?"<>|]+', "-", s)
        s = re.sub(r"\s+", " ", s).strip()
        while len(s.encode("utf-8")) > limit:
            s = s[:-1]
        return s.rstrip(" .")
    return f"Retroalimentación Bootcamp 2 — {clean(mesa, 60)} — {clean(jurado, 80)}"


CSS = """@page{size:Letter;margin:18mm}
body{font-family:"Helvetica Neue",Arial,sans-serif;color:#1d2433;font-size:11pt;line-height:1.5;margin:0}
header{border-bottom:3px solid #0f4c81;padding-bottom:10px;margin-bottom:16px}
h1{font-size:19pt;margin:0 0 4px}
.sub{color:#4a5568;margin:0}
.nota{display:flex;align-items:baseline;gap:12px;margin:14px 0}
.nota b{font-size:34pt;color:#0f4c81}
table{border-collapse:collapse;width:100%;margin:8px 0 16px;font-size:10pt}
th,td{border-bottom:1px solid #d5dbe5;padding:5px 8px;text-align:left}
th{background:#eef3f9}
.n{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
section{break-inside:avoid;margin-bottom:12px}
h2{font-size:12pt;margin:0 0 4px;color:#0f4c81}
p{margin:2px 0}
.lbl{font-weight:700}
footer{margin-top:18px;color:#718096;font-size:9pt}"""


def render_html(data: dict) -> str:
    """HTML para estudiantes: nota, tabla de criterios y comentarios. Nunca incluye evidencias internas."""
    nota = final_score(data)
    e = html.escape
    pesos = WEIGHTS[data["nivel"]]
    filas = "".join(
        f"<tr><td>{e(NAMES[k])}</td><td class=n>{p} %</td><td class=n>{_fmt(data['criterios'][k]['nota'])}</td></tr>"
        for k, p in pesos.items())
    secciones = []
    for k in pesos:
        c = data["criterios"][k]
        partes = [f"<h2>{e(NAMES[k])} · {_fmt(c['nota'])}</h2>"]
        if str(c.get("bien") or "").strip():
            partes.append(f"<p><span class=lbl>Lo que hicieron bien:</span> {e(str(c['bien']).strip())}</p>")
        if str(c.get("mejorar") or "").strip():
            partes.append(f"<p><span class=lbl>Para mejorar:</span> {e(str(c['mejorar']).strip())}</p>")
        secciones.append("<section>" + "".join(partes) + "</section>")
    general = str(data.get("comentario_general") or "").strip()
    general_html = f"<section><h2>Comentario general</h2><p>{e(general)}</p></section>" if general else ""
    titulo = safe_filename(data["mesa"], data["jurado"])
    return f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><title>{e(titulo)}</title>
<style>{CSS}</style></head><body>
<header><h1>Bootcamp 2 Carsystem 360 · Mesa {e(str(data['mesa']))}</h1>
<p class=sub>{e(NIVEL_TXT[data['nivel']])} · Jurado: {e(str(data['jurado']))}</p></header>
<div class=nota><b>{_fmt(nota)}</b><span>nota final sobre 5,00</span></div>
<table><tr><th>Criterio</th><th class=n>Peso</th><th class=n>Nota</th></tr>{filas}</table>
{''.join(secciones)}{general_html}
<footer>Calificación de lo entregado, según los criterios del Bootcamp 2 (Esumer).</footer>
</body></html>"""


def notas_row(data: dict) -> list[str]:
    nota = final_score(data)
    crit = data["criterios"]
    cols = [f"{crit[k]['nota']:.1f}" if k in crit else "" for k in NAMES]
    return [str(data["mesa"]), str(data["jurado"]), data["nivel"], *cols, f"{nota:.2f}"]


def upsert_notas(csv_path, data: dict) -> None:
    """Agrega o reemplaza la fila de (mesa, jurado) en la hoja de notas del jurado."""
    csv_path = Path(csv_path)
    row = notas_row(data)
    rows: list[list[str]] = []
    if csv_path.exists():
        try:
            with csv_path.open(encoding="utf-8-sig", newline="") as f:
                leidas = [r for r in csv.reader(f) if r]
            if not leidas or leidas[0] != CSV_HEADER:
                raise ValueError("encabezado distinto")
            rows = [r for r in leidas[1:] if len(r) == len(CSV_HEADER)]
        except (UnicodeDecodeError, ValueError, csv.Error):
            backup = csv_path.with_name(csv_path.name + ".bak")
            os.replace(csv_path, backup)
            print(f"Aviso: {csv_path.name} no se pudo leer (¿se guardó desde Excel?). Lo dejé en {backup.name} "
                  "y empecé uno nuevo.", file=sys.stderr)
            rows = []
    rows = [r for r in rows if (r[0], r[1]) != (row[0], row[1])] + [row]
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=csv_path.parent, suffix=".tmp")
    try:
        with os.fdopen(fd, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.writer(f)
            w.writerow(CSV_HEADER)
            w.writerows(rows)
        os.replace(tmp, csv_path)
    finally:
        if os.path.exists(tmp):
            os.remove(tmp)


def _browser() -> str | None:
    candidates = ["google-chrome", "chromium", "chromium-browser", "chrome", "msedge",
                  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
                  "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
                  r"C:\Program Files\Google\Chrome\Application\chrome.exe",
                  r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
                  os.path.expandvars(r"%LOCALAPPDATA%\Google\Chrome\Application\chrome.exe"),
                  r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
                  r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"]
    for c in candidates:
        found = shutil.which(c) or (c if Path(c).exists() else None)
        if found:
            return found
    return None


def to_pdf(html_path: Path) -> Path | None:
    exe = _browser()
    if not exe:
        return None
    pdf = html_path.with_suffix(".pdf")
    if pdf.exists():
        pdf.unlink()  # nunca reportar un PDF viejo con otra nota
    with tempfile.TemporaryDirectory() as profile:
        try:
            subprocess.run([exe, "--headless", "--disable-gpu", "--no-pdf-header-footer", f"--user-data-dir={profile}",
                            f"--print-to-pdf={pdf}", html_path.resolve().as_uri()],
                           check=False, capture_output=True, timeout=120)
        except (subprocess.TimeoutExpired, OSError):
            return None
    return pdf if pdf.exists() and pdf.stat().st_size > 0 else None


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Retroalimentación del Bootcamp 2 para una mesa")
    ap.add_argument("json", help="Calificación de la mesa (ver plantillas/mesa-ejemplo.json)")
    ap.add_argument("--out", default="salida", help="Carpeta de salida (por defecto: salida/)")
    ap.add_argument("--pdf", action="store_true", help="Generar también el PDF con Chrome/Edge headless")
    args = ap.parse_args(argv)
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    try:
        data = load(args.json)
        validate(data)
    except (ValueError, json.JSONDecodeError, OSError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    out = Path(args.out)
    html_path = out / f"{safe_filename(data['mesa'], data['jurado'])}.html"
    try:
        out.mkdir(parents=True, exist_ok=True)
        html_path.write_text(render_html(data), encoding="utf-8")
        upsert_notas(out / "notas.csv", data)
    except OSError as exc:
        print(f"Error al escribir en {out}: {exc}", file=sys.stderr)
        return 1
    print(f"Nota final de {data['mesa']}: {_fmt(final_score(data))}")
    print(f"HTML: {html_path}")
    if args.pdf:
        pdf = to_pdf(html_path)
        print(f"PDF: {pdf}" if pdf else "No encontré Chrome/Edge: abre el HTML en el navegador e imprímelo como PDF.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
