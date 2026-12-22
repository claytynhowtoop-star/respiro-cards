"""Rotina do Lupa do Real.
pautas [n]              próximas n pautas, livres restantes e avisos de tema repetido
preparar NN:ordem:slug  gera os textos do Redator e do Verificador (aceita vários)
checar NN...            confere limites, âncoras, links internos, fontes e capa
links NN...             lista os endereços externos sem repetição
partes NN...            divide o HTML em partes de até 3,7 KB e mostra o resumo para publicar
registrar DATA NN:ordem...  grava em publicados.csv e copia para artigos/
"""
import csv, datetime, glob, json, os, re, shutil, sys, unicodedata
from zoneinfo import ZoneInfo
P = os.path.dirname(os.path.abspath(__file__))
B = '/home/claude/blog'; A = B + '/artigos'
HOJE = datetime.datetime.now(ZoneInfo('America/Sao_Paulo'))
ler = lambda f: list(csv.DictReader(open(f'{P}/{f}', encoding='utf-8')))
pautas, pub = ler('pautas.csv'), ler('publicados.csv')
STOP = set('como para que com sem uma por dos das quem quanto qual fazer pedir valor prazo direito quando onde pode mais seu sua the 2026 2027 funciona passo'.split())

def palavras(t):
    t = unicodedata.normalize('NFD', t.lower()).encode('ascii', 'ignore').decode()
    return {w for w in re.findall(r'[a-z0-9]{3,}', t) if w not in STOP}

def cat(c): return 'Cartões e Pix' if c.startswith('Cartões') else c

def parecidos(p, n):
    a = palavras(p['titulo_provisorio'] + ' ' + p['palavra_chave'])
    r = [(len(a & palavras(x['titulo'] + ' ' + x['url'].split('/')[-1][:-5].replace('-', ' '))) +
          (0.5 if cat(x['categoria']) == cat(p['categoria']) else 0), x) for x in pub]
    return sorted(r, key=lambda t: -t[0])[:n]

def art(nn):
    f = [x for x in glob.glob(f'{A}/{nn}-*.html')]
    if len(f) != 1: sys.exit(f'{nn}: esperava 1 HTML, achei {len(f)}')
    return f[0], open(f[0], encoding='utf-8').read(), json.load(open(f[0][:-5] + '-meta.json', encoding='utf-8'))

def cmd_pautas(a):
    usadas = {r['ordem_pauta'] for r in pub}
    livres = [p for p in pautas if p['ordem'] not in usadas]
    print(f'{len(livres)} livres' + (' -> pedir 20 novas ao Pesquisador' if len(livres) < 10 else ''))
    for p in livres[:int(a[0]) if a else 10]:
        s, x = parecidos(p, 1)[0]
        print(f"{p['ordem']} | {cat(p['categoria'])} | sazonal: {p['sazonal']} | {p['titulo_provisorio']}")
        if s >= 3.5: print(f"    PARECIDO com: {x['titulo']}")

def cmd_preparar(a):
    for item in a:
        nn, ordem, slug = item.split(':')
        p = next(x for x in pautas if x['ordem'] == ordem)
        links = '\n'.join(f"  {x['url']} ({x['titulo']})" for _, x in parecidos(p, 12))
        bloco = (f"PAUTA (ordem {ordem}):\n- Artigo número {nn}; slug = {slug}\n- Título provisório: {p['titulo_provisorio']}\n"
                 f"- Palavra-chave: {p['palavra_chave']}\n- Marcador (use exatamente, sem vírgula): {cat(p['categoria'])}\n"
                 f"- Ângulo: {p['angulo']}\n- Fontes oficiais sugeridas: {p['fontes_oficiais']}")
        for nome in ('redator', 'verificador'):
            t = open(f'{P}/roteiros/{nome}.txt', encoding='utf-8').read()
            for k, v in (('{HOJE}', HOJE.strftime('%d/%m/%Y')), ('{LINKS}', links), ('{PAUTA}', bloco), ('{NN}', nn), ('{SLUG}', slug)):
                t = t.replace(k, v)
            out = f'{B}/{nome}-{nn}.txt'; open(out, 'w', encoding='utf-8').write(t); print(out)

def cmd_checar(a):
    ruim = 0
    urls = {x['url'] for x in pub}
    for nn in a:
        f, h, m = art(nn); e = []
        if len(m['titulo']) > 60: e.append(f"título com {len(m['titulo'])} caracteres (máx. 60)")
        if len(m['meta_description']) > 150: e.append(f"descrição com {len(m['meta_description'])} (máx. 150)")
        if ',' in m['marcador']: e.append('marcador com vírgula')
        if os.path.basename(f) != f"{nn}-{m['slug']}.html": e.append('slug diferente do nome do arquivo')
        ids = re.findall(r'\bid="([^"]+)"', h)
        if len(ids) != len(set(ids)): e.append('id repetido')
        e += [f'âncora sem destino: #{x}' for x in set(re.findall(r'href="#([^"]+)"', h)) - set(ids)]
        e += [f'falta seção id="{x}"' for x in ('neste-artigo', 'perguntas', 'fontes') if x not in ids]
        i = re.findall(r'href="(https://lupadoreal\.blogspot\.com/[^"]+)"', h)
        if not 1 <= len(set(i)) <= 3: e.append(f'{len(set(i))} links internos (esperado 1 a 3)')
        e += [f'link interno inexistente: {x}' for x in set(i) - urls]
        for t in ('ul', 'ol', 'table', 'tr', 'td', 'th', 'p', 'h2', 'h3', 'li', 'a', 'strong', 'em'):
            if len(re.findall(rf'<{t}[ >]', h)) != h.count(f'</{t}>'): e.append(f'tag <{t}> desbalanceada')
        if '<h1' in h: e.append('tem <h1>')
        if f"capas/{m['slug']}.png" not in h: e.append('capa não aponta para o slug')
        if 'Conteúdo informativo' not in h: e.append('falta aviso informativo')
        if m['slug'] in {u.split('/')[-1][:-5] for u in urls}: e.append('AVISO: slug já publicado')
        n = len(re.sub(r'<[^>]+>', ' ', h).split())
        if n < 1200: e.append(f'só {n} palavras')
        ruim += bool(e); print(f"{nn} {'PROBLEMAS: ' + '; '.join(e) if e else 'OK'} ({n} palavras)")
    sys.exit(1 if ruim else 0)

def cmd_links(a):
    for nn in a:
        for u, t in sorted(dict(re.findall(r'<a href="(https?://[^"]+)"[^>]*>(.*?)</a>', art(nn)[1])).items()):
            if 'lupadoreal' not in u: print(nn, u.replace('&amp;', '&'), '|', re.sub('<[^>]+>', '', t))

def cmd_partes(a):
    os.makedirs(f'{B}/fila-chunks', exist_ok=True)
    for nn in a:
        _, h, m = art(nn); h = h.rstrip('\n'); ps, cur = [], ''
        for l in h.splitlines(True):
            if cur and len((cur + l).encode()) > 3700: ps.append(cur); cur = ''
            cur += l
        ps.append(cur); assert ''.join(ps) == h
        for x in glob.glob(f'{B}/fila-chunks/{nn}-*.txt'): os.remove(x)
        for i, x in enumerate(ps, 1): open(f'{B}/fila-chunks/{nn}-{i}.txt', 'w', encoding='utf-8').write(x)
        print(f"{nn}: {len(ps)} partes, linha final {h.count(chr(10)) + 1}\n  {m['titulo']}\n  {m['marcador']}\n  {m['slug']}\n  {m['meta_description']}")

def cmd_registrar(a):
    data, itens = a[0], [x.split(':') for x in a[1:]]
    datetime.date.fromisoformat(data)
    tem = {x['url'] for x in pub}
    base = f"https://lupadoreal.blogspot.com/{data[:4]}/{data[5:7]}/"
    with open(f'{P}/publicados.csv', 'a', newline='', encoding='utf-8') as g:
        w = csv.writer(g, lineterminator='\n')
        for nn, ordem in itens:
            f, _, m = art(nn); url = base + m['slug'] + '.html'
            if url in tem: print(nn, 'já registrado'); continue
            w.writerow([data, ordem, m['titulo'], url, m['marcador']])
            for x in (f, f[:-5] + '-meta.json'):
                shutil.copy(x, f'{P}/artigos/')
                q = f'{P}/fila/' + os.path.basename(x)
                if os.path.exists(q): os.remove(q)
            print(nn, url)

c = globals().get('cmd_' + sys.argv[1]) if len(sys.argv) > 1 else None
c(sys.argv[2:]) if c else print(__doc__)
