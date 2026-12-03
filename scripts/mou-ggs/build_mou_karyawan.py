"""Builds one filled MOU per employee in karyawan.json: public/downloads/mou-ggs-<slug>-a4.pdf + public/mou-ggs/<slug>/page-N.png (240 DPI)."""
import json, os, subprocess, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[1]
for e in json.load(open(HERE / 'karyawan.json')):
    pdf = ROOT / f"public/downloads/mou-ggs-{e['slug']}-a4.pdf"; out = ROOT / f"public/mou-ggs/{e['slug']}"
    out.mkdir(parents=True, exist_ok=True)
    subprocess.run([sys.executable, str(HERE / 'build_mou.py'), str(pdf)], check=True, env={**os.environ, 'GGS_EMP': json.dumps(e)})
    subprocess.run(['pdftoppm', '-r', '240', '-png', str(pdf), str(out / 'page')], check=True)
    for f in out.glob('page-*.png'):
        f.rename(out / f"page-{int(f.stem.split('-')[1])}.png")
