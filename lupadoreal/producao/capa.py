"""Gera capa 1200x675 a partir de NN-slug-meta.json. Uso: python3 capa.py meta.json saida_dir"""
import json, sys, subprocess, html, os

m = json.load(open(sys.argv[1]))
out = sys.argv[2]
e = lambda s: html.escape(s or "")
l1, l2 = m["capa_linha1"], m["capa_linha2"]
fs1 = 104 if len(l1) <= 14 else 88
fs2 = 76 if len(l2) <= 20 else 64
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="675" viewBox="0 0 1200 675">
<rect width="1200" height="675" fill="#0F3D3E"/>
<circle cx="1110" cy="620" r="230" fill="#1B5556"/>
<circle cx="1110" cy="620" r="150" fill="#E3A72F" opacity="0.18"/>
<text x="80" y="150" font-family="Poppins" font-weight="600" font-size="34" fill="#E3A72F" letter-spacing="4">{e(m["marcador"].upper())}</text>
<text x="80" y="285" font-family="Poppins" font-weight="700" font-size="{fs1}" fill="#F7F4EC">{e(l1)}</text>
<text x="80" y="395" font-family="Poppins" font-weight="700" font-size="{fs2}" fill="#E3A72F">{e(l2)}</text>
<text x="80" y="475" font-family="Poppins" font-weight="500" font-size="38" fill="#C9D6D2">{e(m["capa_sub"])}</text>
<g transform="translate(80 540) scale(0.17)">
  <rect x="300" y="300" width="70" height="190" rx="35" transform="rotate(-45 335 395)" fill="#E3A72F"/>
  <circle cx="230" cy="230" r="150" fill="#1B5556" stroke="#F7F4EC" stroke-width="42"/>
  <circle cx="230" cy="230" r="98" fill="#E3A72F"/>
  <text x="230" y="262" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="92" fill="#0F3D3E">R$</text>
</g>
<text x="170" y="600" font-family="Poppins" font-weight="700" font-size="34" fill="#F7F4EC">Lupa do <tspan fill="#E3A72F">Real</tspan></text>
<text x="{1080 if len(m["capa_selo"])<=3 else 1050}" y="640" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="{120 if len(m["capa_selo"])<=3 else 92}" fill="#E3A72F">{e(m["capa_selo"])}</text>
</svg>'''
slug = m["slug"]
os.makedirs(out, exist_ok=True)
p = os.path.join(out, slug)
open(p + ".svg", "w").write(svg)
subprocess.run(["rsvg-convert", "-w", "1200", "-h", "675", p + ".svg", "-o", p + ".png"], check=True)
subprocess.run(["convert", p + ".png", "-quality", "85", p + ".webp"], check=True)
print(p + ".png")
