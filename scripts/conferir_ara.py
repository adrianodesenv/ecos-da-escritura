#!/usr/bin/env python3
"""Confere o texto bíblico do site contra a Almeida Revista e Atualizada (ARA).

Uso: python3 scripts/conferir_ara.py

Baixa da Bíblia Online (https://www.bibliaonline.com.br/ara/...) cada capítulo citado, guarda em
.ara-cache/ (fora do git) e verifica, para cada texto do site, se cada pedaço entre " … " aparece
palavra por palavra nos versículos da referência. Também confere o versículo de cada explicação.
Sai com código 1 se houver diferença.
"""
import re, json, sys, os, html, urllib.request, urllib.parse, time
CACHE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '.ara-cache')
SLUG = {"Gênesis":"gn","Êxodo":"ex","Levítico":"lv","Números":"nm","Deuteronômio":"dt","Juízes":"jz","2 Samuel":"2sm","1 Reis":"1rs","2 Reis":"2rs","2 Crônicas":"2cr","Jó":"jó","Salmo":"sl","Salmos":"sl","Provérbios":"pv","Isaías":"is","Jeremias":"jr","Ezequiel":"ez","Oseias":"os","Amós":"am","Jonas":"jn","Miqueias":"mq","Zacarias":"zc","Malaquias":"ml","Mateus":"mt","Marcos":"mc","Lucas":"lc","João":"jo","Atos":"at","Romanos":"rm","1 Coríntios":"1co","Gálatas":"gl","Hebreus":"hb","1 Pedro":"1pe"}
def parse(ref):
    m = re.match(r'^((?:[1-3] )?[^\d]+?) (\d.*)$', ref.strip())
    book, rest = m.group(1), m.group(2)
    out = []; ch = None
    for part in re.split(r'[;,]\s*', rest):
        if ':' in part: c, vs = part.split(':'); ch = int(c)
        else: vs = part
        if '-' in vs: a, b = vs.split('-'); out += [(ch, v) for v in range(int(a), int(b)+1)]
        elif vs.strip(): out.append((ch, int(vs)))
        else: out.append((ch, None))
    return book, out
def chapter(book, ch, cache=CACHE):
    os.makedirs(cache, exist_ok=True)
    slug = SLUG[book]; fn = f'{cache}/{slug}-{ch}.html'
    if not os.path.exists(fn):
        url = f'https://www.bibliaonline.com.br/ara/{urllib.parse.quote(slug)}/{ch}'
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        open(fn, 'wb').write(urllib.request.urlopen(req, timeout=30).read()); time.sleep(0.4)
    s = open(fn, encoding='utf-8').read()
    from html.parser import HTMLParser
    class P(HTMLParser):
        def __init__(self):
            super().__init__(convert_charrefs=True); self.stack = []; self.parts = []
        def handle_starttag(self, tag, attrs):
            a = dict(attrs)
            if tag in ('br', 'img', 'input', 'meta', 'link', 'hr', 'source'):
                if tag == 'br' and self.parts: self.parts.append((self.parts[-1][0], ' ', -1))
                return
            v = None
            mv = re.match(r'\.(\d+)\.', a.get('data-v') or '')
            if a.get('role') == 'text' and mv: v = int(mv.group(1))
            skip = 'data-vn' in a or 'data-section' in a or tag in ('sup', 'script', 'style', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6')
            self.stack.append((tag, v, skip))
        def handle_endtag(self, tag):
            while self.stack:
                t = self.stack.pop()
                if t[0] == tag: break
        def handle_data(self, d):
            if any(x[2] for x in self.stack): return
            vs = [x[1] for x in self.stack if x[1] is not None]
            if vs: self.parts.append((vs[-1], d, id(self.stack[-1]) if self.stack else 0))
    p = P(); p.feed(s)
    verses = {}; last = {}
    for v, d, blk in p.parts:
        prev = verses.get(v, '')
        if prev and d and not prev[-1].isspace() and not d[0].isspace() and (prev[-1].isalnum() or prev[-1] in ',.;:!?') and d[0].isalnum() and last.get(v) != blk:
            prev += ' '
        verses[v] = prev + d; last[v] = blk
    return {k: re.sub(r'\s+', ' ', v).strip() for k, v in verses.items()}
import urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

def load_site():
    import subprocess
    js = r"""
const h=require('fs').readFileSync(process.argv[1],'utf8');const s=h.split('<script>')[1].split('</script>')[0];
const m={};new Function('module',s.slice(0,s.indexOf('const START'))+';module.P=P;module.EP=EP')(m);
console.log(JSON.stringify({P:m.P,EP:m.EP.map(e=>({key:e.key,verse:e.verse||null}))}));"""
    out = subprocess.run(['node', '-e', js, os.path.join(ROOT, 'index.html')], capture_output=True, text=True, check=True).stdout
    return json.loads(out)

LINK = re.compile(r'\[([^\]|]+)\|[a-z0-9]+\]')
def norm(t):
    # Ignora só diferenças de tipografia: colchetes da ARA (palavra acrescentada ou versículo duvidoso),
    # espaço antes de pontuação e espaço faltando antes de "(" na fonte.
    t = t.replace('\u00a0', ' ').replace('[', '').replace(']', '')
    t = re.sub(r'(\w)\(', r'\1 (', t)
    t = re.sub(r'\s+([),.;:!?])', r'\1', t)
    return re.sub(r'\s+', ' ', t).strip()
def pieces(text):
    plain = LINK.sub(r'\1', text)
    plain = norm(plain)
    return [norm(p).strip(' ,;:') for p in re.split(r'…', plain) if norm(p).strip(' ,;:.')]

def ara_of(ref):
    book, vv = parse(ref)
    if ref.strip() == "Êxodo 12": vv = [(12, v) for v in (3, 5, 13, 22, 46)]
    out = []
    for ch, v in vv:
        if v is None: continue
        out.append(chapter(book, ch).get(v, ''))
    return out

def check(label, ref, text):
    verses = ara_of(ref)
    joined = norm(' '.join(verses))
    bad = [p for p in pieces(text) if p not in joined and p.rstrip('.!?') not in joined]
    return bad, verses

if __name__ == '__main__':
    site = load_site(); problems = 0
    for id_, n in site['P'].items():
        bad, verses = check(id_, n['ref'], n['text'])
        if bad:
            problems += 1
            print(f"\n[{id_}] {n['ref']}")
            for b in bad: print('  site:', b)
            print('  ARA :', ' | '.join(verses))
    for e in site['EP']:
        if not e['verse']: continue
        bad, verses = check(e['key'], e['verse']['ref'], e['verse']['text'])
        if bad:
            problems += 1
            print(f"\n[explicação {e['key']}] {e['verse']['ref']}")
            for b in bad: print('  site:', b)
            print('  ARA :', ' | '.join(verses))
    print(f"\n{problems} trecho(s) com diferença da ARA." if problems else "\nTodos os trechos batem com a ARA.")
    sys.exit(1 if problems else 0)
