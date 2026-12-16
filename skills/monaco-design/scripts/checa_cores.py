"""checa_cores.py: confere as cores de uma tela da Mônaco.

  python3 checa_cores.py tokens assets/tokens.css          contraste dos pares de texto/fundo
  python3 checa_cores.py tela print.png --tipo sistema     quanto vermelho e amarelo fortes há na tela
  python3 checa_cores.py codigo src/                       cores soltas fora do arquivo de tokens

--tipo: sistema (tela de uso diário), entrada (login), site (página pública).
'tela' precisa do Pillow (pip install pillow). Sai com código 1 se algo reprovar."""
import sys, re, math, pathlib, argparse


def linear(c):
    c /= 255
    return c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4


def rgb(h):
    h = h.lstrip('#')
    h = ''.join(c * 2 for c in h) if len(h) == 3 else h
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def contraste(a, b):
    la, lb = (sum(p * linear(c) for p, c in zip((.2126, .7152, .0722), rgb(x))) for x in (a, b))
    return (max(la, lb) + .05) / (min(la, lb) + .05)


def oklch(r, g, b):
    r, g, b = linear(r), linear(g), linear(b)
    l = (.4122214708 * r + .5363325363 * g + .0514459929 * b) ** (1 / 3)
    m = (.2119034982 * r + .6806995451 * g + .1073969566 * b) ** (1 / 3)
    s = (.0883024619 * r + .2817188376 * g + .6299787005 * b) ** (1 / 3)
    L = .2104542553 * l + .7936177850 * m - .0040720468 * s
    A = 1.9779984951 * l - 2.4285922050 * m + .4505937099 * s
    B = .0259040371 * l + .7827717662 * m - .8086757660 * s
    return L, math.hypot(A, B), math.degrees(math.atan2(B, A)) % 360


# (texto ou traço, fundo, mínimo)
PARES = [
    ('texto', 'fundo', 4.5), ('texto', 'superficie', 4.5), ('texto', 'superficie-2', 4.5),
    ('texto-suave', 'fundo', 4.5), ('texto-suave', 'superficie', 4.5), ('texto-suave', 'superficie-2', 4.5),
    ('sobre-acao', 'acao', 4.5), ('sobre-acao', 'acao-hover', 4.5),
    ('selecao-texto', 'selecao-fundo', 4.5), ('link', 'superficie', 4.5), ('link', 'fundo', 4.5),
    ('menu-texto', 'menu-fundo', 4.5), ('menu-ativo-texto', 'menu-ativo', 4.5), ('menu-filete', 'menu-ativo', 3),
    ('concluido-texto', 'concluido-fundo', 4.5), ('concluido-icone', 'concluido-fundo', 3),
    ('pendente-texto', 'pendente-fundo', 4.5), ('andamento-texto', 'andamento-fundo', 4.5),
    ('problema-texto', 'problema-fundo', 4.5), ('problema-texto', 'superficie', 4.5), ('problema-borda', 'superficie', 3),
    ('parado-texto', 'parado-fundo', 4.5), ('destaque-texto', 'destaque-fundo', 4.5),
    ('borda-campo', 'superficie', 3), ('foco', 'superficie', 3), ('foco', 'fundo', 3),
]


def tokens(arq):
    css = re.sub(r'/\*.*?\*/', '', pathlib.Path(arq).read_text(encoding='utf-8'), flags=re.S)
    v = {n: val.strip() for n, val in re.findall(r'--([\w-]+)\s*:\s*([^;]+);', css)}

    def resolve(n, passos=0):
        val = v.get(n, '')
        m = re.fullmatch(r'var\(--([\w-]+)\)', val)
        if m and passos < 10:
            return resolve(m.group(1), passos + 1)
        return val if re.fullmatch(r'#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{6})', val) else None

    ruim = 0
    for a, b, minimo in PARES:
        ca, cb = resolve(a), resolve(b)
        if not ca or not cb:
            print(f'FALTA    --{a} ou --{b} (defina em hexadecimal)')
            ruim += 1
            continue
        r = contraste(ca, cb)
        ok = r >= minimo
        ruim += not ok
        print(f"{'ok' if ok else 'REPROVA':<8} {r:5.2f} (mín. {minimo})  --{a} sobre --{b}")
    return ruim


# teto, em % da área da tela, de cor FORTE (tons claros não contam)
TETOS = {'sistema': (6, 1), 'entrada': (50, 2), 'site': (40, 5)}


def tela(arq, tipo):
    from PIL import Image
    im = Image.open(arq).convert('RGB')
    im = im.resize((320, max(1, round(im.height * 320 / im.width))), Image.NEAREST)
    cores = im.getcolors(im.width * im.height)
    total = im.width * im.height
    verm = amar = 0
    for n, c in cores:
        L, C, h = oklch(*c)
        if C > .11 and L > .35 and (h <= 45 or h >= 350):
            verm += n
        elif C > .105 and 45 < h < 110:
            amar += n
    ruim = 0
    for nome, area, teto in zip(('vermelho', 'amarelo/laranja'), (verm, amar), TETOS[tipo]):
        p = 100 * area / total
        ok = p <= teto
        ruim += not ok
        print(f"{'ok' if ok else 'REPROVA':<8} {nome} forte: {p:.1f}% da tela (teto {teto}% para {tipo})")
    return ruim


def codigo(pasta):
    raiz, achou = pathlib.Path(pasta), 0
    if not raiz.exists():
        print(f'não achei {pasta}')
        return 1
    ext = {'.css', '.scss', '.less', '.html', '.cshtml', '.razor', '.jsx', '.tsx', '.vue', '.svelte'}
    pular = {'node_modules', 'dist', 'build', 'bin', 'obj', '.git', '.next', 'lib', 'vendor'}
    for f in ([raiz] if raiz.is_file() else sorted(raiz.rglob('*'))):
        rel = f.parts if raiz.is_file() else f.relative_to(raiz).parts
        if f.suffix not in ext or 'token' in f.name or '.min.' in f.name or pular & set(rel[:-1]):
            continue
        for i, l in enumerate(f.read_text(encoding='utf-8', errors='ignore').splitlines(), 1):
            solta = re.findall(r'(?<!&)(?<!href=")#(?:[0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b(?=[\s;,)"\'!\]}]|$)|\brgba?\([^)]*\)', l)
            solta += re.findall(r'\b(?:bg|text|border|from|via|to)-(?:red|yellow|amber|orange)-\d{2,3}\b', l)
            if solta:
                achou += 1
                print(f'{f}:{i}  {", ".join(solta)}')
    print(f'{achou} linha(s) com cor solta' if achou else 'ok: nenhuma cor solta')
    return achou


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('modo', choices=['tokens', 'tela', 'codigo'])
    p.add_argument('alvo')
    p.add_argument('--tipo', choices=TETOS, default='sistema')
    a = p.parse_args()
    r = tokens(a.alvo) if a.modo == 'tokens' else tela(a.alvo, a.tipo) if a.modo == 'tela' else codigo(a.alvo)
    sys.exit(1 if r else 0)
