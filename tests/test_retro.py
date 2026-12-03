import csv
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import retro  # noqa: E402


def mesa(nivel="intermedio", **notas):
    claves = list(retro.WEIGHTS[nivel]) if nivel in retro.WEIGHTS else list(retro.WEIGHTS["intermedio"])
    crit = {k: {"nota": notas.get(k, 4), "bien": f"Bien en {k}.", "mejorar": f"Mejorar {k}."} for k in claves}
    return {"mesa": "A-03", "jurado": "Jurado Uno", "nivel": nivel, "criterios": crit,
            "comentario_general": "Buen trabajo."}


def test_weights_sum_100():
    for nivel, pesos in retro.WEIGHTS.items():
        assert sum(pesos.values()) == 100, nivel


def test_final_score_intermedio():
    assert retro.final_score(mesa()) == 4.00
    d = mesa(flow=5, dashboard=3, security=3, business=3, teamwork=3, ai=3, architecture=3)
    assert retro.final_score(d) == 3.50


def test_final_score_alto():
    d = mesa("alto", flow=5, reproducible=0)
    assert retro.final_score(d) == round(0.25 * 5 + 0.70 * 4 + 0.05 * 0, 2)


@pytest.mark.parametrize("bad", [4.3, 6, -1, "cuatro"])
def test_rejects_off_scale(bad):
    d = mesa(flow=bad)
    with pytest.raises(ValueError, match="flow"):
        retro.validate(d)


def test_accepts_half_steps_and_strings_with_comma():
    d = mesa(flow="4,5", dashboard=0)
    retro.validate(d)
    assert d["criterios"]["flow"]["nota"] == 4.5


def test_rejects_missing_and_wrong_level_criteria():
    d = mesa("alto")
    d["criterios"]["architecture"] = {"nota": 3, "bien": "", "mejorar": ""}
    with pytest.raises(ValueError, match="architecture"):
        retro.validate(d)
    d = mesa("intermedio")
    del d["criterios"]["ai"]
    with pytest.raises(ValueError, match="ai"):
        retro.validate(d)


@pytest.mark.parametrize("nivel", ["", None, "medio"])
def test_missing_level_asks_jury(nivel):
    d = mesa()
    d["nivel"] = nivel
    with pytest.raises(ValueError, match="pregúntale al jurado"):
        retro.validate(d)


def test_level_is_case_insensitive():
    d = mesa("alto")
    d["nivel"] = " Alto "
    retro.validate(d)
    assert d["nivel"] == "alto"


def test_html_escapes():
    d = mesa()
    d["criterios"]["flow"]["bien"] = "<script>alert(1)</script> & más"
    html = retro.render_html(d)
    assert "<script>alert(1)" not in html
    assert "&lt;script&gt;" in html and "&amp; más" in html
    assert "4.00" in html or "4,00" in html


def test_html_has_no_internal_evidence():
    d = mesa()
    d["criterios"]["flow"]["evidencia"] = "SECRETO-INTERNO"
    assert "SECRETO-INTERNO" not in retro.render_html(d)


def test_safe_filename():
    name = retro.safe_filename("Mesa A/03", "Ana Pérez")
    assert "/" not in name and "Pérez" in name
    assert name == "Retroalimentación Bootcamp 2 — Mesa A-03 — Ana Pérez"


def test_notas_row_upserts(tmp_path):
    csv_path = tmp_path / "notas.csv"
    retro.upsert_notas(csv_path, mesa())
    retro.upsert_notas(csv_path, mesa(flow=5))
    other = mesa()
    other["mesa"] = "B-01"
    retro.upsert_notas(csv_path, other)
    rows = list(csv.reader(csv_path.open(encoding="utf-8")))
    assert len(rows) == 3  # encabezado + 2 mesas
    assert rows[1][0] == "A-03" and rows[1][-1] == f"{retro.final_score(mesa(flow=5)):.2f}"


def test_cli_writes_html(tmp_path):
    f = tmp_path / "m.json"
    f.write_text(json.dumps(mesa(), ensure_ascii=False), encoding="utf-8")
    out = tmp_path / "salida"
    assert retro.main([str(f), "--out", str(out)]) == 0
    assert (out / "Retroalimentación Bootcamp 2 — A-03 — Jurado Uno.html").exists()
    assert (out / "notas.csv").exists()


def test_cli_reports_validation_error(tmp_path, capsys):
    d = mesa()
    d["nivel"] = ""
    f = tmp_path / "m.json"
    f.write_text(json.dumps(d), encoding="utf-8")
    assert retro.main([str(f), "--out", str(tmp_path)]) == 1
    assert "pregúntale al jurado" in capsys.readouterr().err


def test_example_template_is_valid():
    ejemplo = Path(__file__).resolve().parents[1] / "plantillas" / "mesa-ejemplo.json"
    retro.validate(retro.load(ejemplo))
