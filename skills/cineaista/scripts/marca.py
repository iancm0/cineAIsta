"""Traz o logo oficial (PDF, AI compativel com PDF ou SVG) para o video, sem redesenhar.
uso: python marca.py logo.pdf [--pagina 1] [--nome LOGO] [--saida saida]
Gera <nome>.js (contornos para Path2D, na ordem de pintura), <nome>.svg e <nome>.png para comparar com o original."""
import argparse, io, json, pathlib, re, sys
import pymupdf, svgelements as se
q = argparse.ArgumentParser(); q.add_argument('arquivo'); q.add_argument('--pagina', type=int, default=1); q.add_argument('--nome', default='LOGO'); q.add_argument('--saida', default='saida'); a = q.parse_args()
f = pathlib.Path(a.arquivo)
if not re.fullmatch(r'[A-Za-z_]\w*', a.nome): sys.exit('nome: so letras, numeros e _')
if f.suffix.lower() == '.svg': svg = f.read_text(encoding='utf8')
else:
    d = pymupdf.open(f)
    if not 1 <= a.pagina <= len(d): sys.exit(f'o arquivo tem {len(d)} pagina(s)')
    p = d[a.pagina-1]; svg = p.get_svg_image(text_as_path=True)
    if p.get_images(): print('AVISO: a pagina tem imagem embutida. O que for imagem nao vira contorno: peca o vetor daquela parte ou use o PNG oficial em alta.')
L = []; aviso = set()
for e in se.SVG.parse(io.StringIO(svg), reify=True).elements():
    if isinstance(e, se.Image): aviso.add('imagem embutida'); continue
    if not isinstance(e, se.Shape): continue
    P = abs(se.Path(e)); b = P.bbox()
    if not b or (b[2]-b[0] < 1e-3 and b[3]-b[1] < 1e-3): continue
    pre = e.fill.hex if e.fill is not None and e.fill.value is not None else None; tr = e.stroke.hex if e.stroke is not None and e.stroke.value is not None and (e.stroke_width or 0) > 0 else None
    if 'url(' in str(e.values.get('fill', '')): aviso.add('degrade'); pre = pre or '#000000'
    if not pre and not tr: continue
    L.append(dict(d=P.d(), cor=pre, traco=tr, largura=round(float(e.stroke_width or 0), 3) if tr else 0, regra='evenodd' if e.values.get('fill-rule') == 'evenodd' else 'nonzero', caixa=[round(v, 2) for v in b]))
if f.suffix.lower() != '.svg':  # tira o retangulo do tamanho da pagina
    simples = lambda d: not re.search('[CcQqAaSsTt]', d) and len(re.findall('[LlHhVv]', d)) <= 5  # so retangulo: logo que encosta na borda fica
    L = [x for x in L if not (simples(x['d']) and x['caixa'][2]-x['caixa'][0] >= p.rect.width*.995 and x['caixa'][3]-x['caixa'][1] >= p.rect.height*.995)]
if not L: sys.exit('nenhum contorno encontrado: o arquivo deve ser so imagem')
g = [x['largura']/2 for x in L]; X0, Y0 = (min(x['caixa'][i]-k for x, k in zip(L, g)) for i in (0, 1)); X1, Y1 = (max(x['caixa'][i]+k for x, k in zip(L, g)) for i in (2, 3)); W, H = X1-X0, Y1-Y0
S = pathlib.Path(a.saida); S.mkdir(parents=True, exist_ok=True)
(S/f'{a.nome}.js').write_text(f'// Contornos do arquivo oficial. Nao redesenhar. Uso: c.translate(-x,-y); formas.forEach(f=>{{c.fillStyle=f.cor;c.fill(new Path2D(f.d),f.regra)}})\nwindow.{a.nome}='+json.dumps(dict(x=round(X0, 3), y=round(Y0, 3), w=round(W, 3), h=round(H, 3), formas=L), ensure_ascii=False)+';\n', encoding='utf8')
s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{X0} {Y0} {W} {H}" width="{W}" height="{H}">'+''.join(f'<path d="{x["d"]}" fill="{x["cor"] or "none"}" fill-rule="{x["regra"]}"'+(f' stroke="{x["traco"]}" stroke-width="{x["largura"]}"' if x['traco'] else '')+'/>' for x in L)+'</svg>'
(S/f'{a.nome}.svg').write_text(s, encoding='utf8'); z = 1600/max(W, H); pymupdf.open(stream=s.encode(), filetype='svg')[0].get_pixmap(matrix=pymupdf.Matrix(z, z), alpha=True).save(S/f'{a.nome}.png')
print(f'{len(L)} formas, {W:.1f} x {H:.1f}, cores', sorted({x['cor'] or x['traco'] for x in L}), 'AVISO: '+', '.join(aviso) if aviso else ''); print('Compare', S/f'{a.nome}.png', 'com o original. Recorte (clip) e degrade nao sao trazidos.')
