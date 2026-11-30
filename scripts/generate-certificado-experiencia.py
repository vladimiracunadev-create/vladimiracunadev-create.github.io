#!/usr/bin/env python3
"""Generate the public transcription of the CEIS experience certificate x 22 locales.

The signed and stamped original is **not** published (it stays local, outside the
repository). Every public PDF is a transcription that omits signature, stamp,
signatory details and identification numbers, and says so. Text lives in
data/certificado-ceis.json.

Usage:
    python scripts/generate-certificado-experiencia.py
"""

from __future__ import annotations

import html
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
BASE_NAME = "certificado-experiencia-ceis"
CONTRACT = json.loads((ROOT / "data" / "portfolio-i18n.json").read_text(encoding="utf-8"))
DATA = json.loads((ROOT / "data" / "certificado-ceis.json").read_text(encoding="utf-8"))

# Same headless Chrome/Edge renderer used by the other official-document family.
_spec = importlib.util.spec_from_file_location("inhab", ROOT / "scripts" / "generate-consulta-inhabilidades.py")
_renderer = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_renderer)


def page(code: str, direction: str, text: dict) -> str:
    e = html.escape
    meta = DATA["meta"]
    items = "".join(f"<li>{e(item)}</li>" for item in text["items"])
    tech = ", ".join(meta["technologies"])
    return f"""<!DOCTYPE html>
<html lang="{e(code)}" dir="{direction}"><head><meta charset="utf-8"><title>{e(text['title'])}</title><style>
@page {{ size: A4; margin: 14mm 16mm; }}
body {{ font-family: "Segoe UI","Nirmala UI","Yu Gothic","Malgun Gothic","Microsoft YaHei","Microsoft JhengHei","Leelawadee UI",Tahoma,Arial,sans-serif; color:#162033; font-size:9.6pt; line-height:1.42; margin:0; }}
.note {{ border:1px solid #b45309; background:#fffbeb; color:#78350f; padding:2.5mm 4mm; font-size:8.2pt; margin:0 0 5mm; }}
.org {{ text-align:center; font-weight:700; letter-spacing:.04em; margin:0 0 1mm; }}
h1 {{ text-align:center; font-size:16pt; color:#15375b; border-bottom:2px solid #2563eb; padding-bottom:2.5mm; margin:0 0 4mm; }}
h2 {{ font-size:11pt; color:#174a7e; margin:4mm 0 1.5mm; break-after:avoid; }}
p {{ margin:0 0 2.5mm; }}
ol {{ margin:0; padding-inline-start:6mm; }}
li {{ margin:0 0 .8mm; break-inside:avoid; }}
.date {{ margin-top:4mm; text-align:end; }}
.foot {{ margin-top:5mm; padding-top:2.5mm; border-top:1px solid #cbd5e1; font-size:7.8pt; color:#526071; }}
</style></head><body>
<p class="note">{e(text['note'])}</p>
<p class="org">{e(meta['organization'])}</p>
<h1>{e(text['title'])}</h1>
<p>{e(text['intro'])}</p>
<p>{e(text['scope'])}</p>
<h2>{e(text['h_func'])}</h2>
<ol>{items}</ol>
<h2>{e(text['h_tech'])}</h2>
<p dir="ltr" style="text-align:start">{e(tech)}.</p>
<p>{e(text['closing'])}</p>
<p class="date">{e(text['date'])}</p>
<p class="foot" dir="ltr">https://vladimiracunadev-create.github.io/assets/{BASE_NAME}.pdf</p>
</body></html>"""


def main() -> None:
    for locale in CONTRACT["locales"]:
        code = locale["code"]
        target = ASSETS / f"{BASE_NAME}{locale['suffix']}.pdf"
        _renderer.render(target, page(code, locale["direction"], DATA["locales"][code]), f"ceis-{code}")
        print(f"OK {code}: {target.name}")


if __name__ == "__main__":
    main()
