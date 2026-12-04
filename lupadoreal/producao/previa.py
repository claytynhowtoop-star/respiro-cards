"""Gera prévia HTML no visual do tema. Uso: python3 previa.py NN-slug (dentro de artigos/)"""
import json, sys, re, os
base = sys.argv[1]
d = '/home/claude/blog/artigos/'
m = json.load(open(d + base + '-meta.json'))
body = open(d + base + '.html').read()
xml = open('/home/claude/blog/tema/lupa-do-real.xml').read()
css = re.search(r'<b:skin[^>]*><!\[CDATA\[(.*?)\]\]></b:skin>', xml, re.S).group(1)
fonts = re.findall(r'<link[^>]+fonts[^>]+/>', xml)
nome = f"Previa {m['titulo'].split(':')[0]}.html"
nome = re.sub(r'[^\w .\-]', '', nome)
html = f'''<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{m['titulo']}</title>{''.join(fonts)}<style>{css}</style></head><body>
<header class="topbar"><div class="wrap"><span class="brand-name">Lupa do <b>Real</b></span></div></header>
<div class="wrap layout" style="grid-template-columns:minmax(0,1fr)"><main><article class="article">
<div class="crumbs">Início › {m['marcador']}</div><h1>{m['titulo']}</h1>
<div class="meta"><span>Por <b>Clayton Medeiros</b></span><span>Prévia para aprovação</span></div>
<div class="post-body">{body}</div></article></main></div></body></html>'''
os.makedirs(d + 'previas', exist_ok=True)
open(d + 'previas/' + nome, 'w').write(html)
print(d + 'previas/' + nome)
