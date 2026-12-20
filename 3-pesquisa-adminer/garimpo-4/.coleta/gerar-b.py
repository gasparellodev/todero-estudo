from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import urlsplit
import json
import re
import struct

root = Path(__file__).resolve().parents[1]
data = root / '.coleta'
targets = json.loads((data / 'alvos-B.json').read_text())
notes = {}
for line in (data / 'leitura-B.txt').read_text().splitlines():
    if not line:
        continue
    if '|' not in line:
        key = line
        notes[key] = defaultdict(list)
        continue
    kind, text = line.split('|', 1)
    notes[key][kind].append(text)

matches_file = data / 'tomadas-confirmadas.json'
matches = json.loads(matches_file.read_text()) if matches_file.exists() else {}

names = {
 'tabua-de-flexoes':'Tábua de flexões', 'cubos-das-emocoes':'Cubos das emoções',
 'suporte-tablet-carro':'Suporte de tablet para carro', 'sapateira':'Sapateira',
 'mop-360':'Mop 360', 'potes-hermeticos':'Potes herméticos',
 'papel-aluminio-adesivo':'Papel de alumínio adesivo', 'tampao-filtro-pia':'Tampão filtro de pia',
 'estante-com-ventosas':'Estante com ventosas', 'tapete-absorvente':'Tapete absorvente',
 'churrasqueira-portatil':'Churrasqueira portátil', 'aspersor-360':'Aspersor 360°',
 'portao-de-tela-pet':'Portão de tela para pets', 'removedor-de-pelos':'Removedor de pelos',
 'comedouro-elevado':'Comedouro elevado', 'fecha-vao-dos-bancos':'Kit fecha-vão dos bancos',
 'bolsa-viagem-expansivel':'Bolsa de viagem expansível', 'faixa-elastica':'Faixa elástica',
 'pedal-exercitador':'Pedal exercitador', 'jogo-triangulos':'Jogo de triângulos',
 'protetor-sofa':'Protetor de sofá', 'luzes-solares':'Luzes solares',
}

def link(label, path):
    path = str(path)
    return f'[{label}](<{path}>)' if ' ' in path else f'[{label}]({path})'

def png_size(path):
    with path.open('rb') as stream:
        header = stream.read(24)
    assert header[:8] == b'\x89PNG\r\n\x1a\n', path
    return struct.unpack('>II', header[16:24])

def heading(lines, title):
    lines += ['', '## ' + title, '']

def evidence(ad):
    obs = re.split(r'\*\*Hipótese(?: de adaptação)?\.\*\*',ad['obs'],maxsplit=1)[0]
    obs = re.sub(r'^\*\*(Evidência|Observação)\.\*\*\s*', '', obs)
    if ad['id'] in {'S1','S2','S3'}:
        obs = obs.split('..',1)[0].rstrip('.') + '.'
    return obs.strip()

def add_form(lines, raw, slug):
    heading(lines, 'Formulário e oferta de contraentrega')
    form = raw['form']
    fields = [f for f in form.get('fields', []) if f['type'] != 'search']
    app = form.get('app') or 'App não identificado'
    if not fields:
        lines += [f'**App detectado na página.** {app}. A interface pública consultada não confirmou os campos do formulário.']
        if form.get('status') and 'Abertura observada' in form['status']:
            lines += ['O controle reagiu na abertura e a coleta só identificou um campo de busca fora do pedido.']
        lines += ['A ficha considera os pacotes e a política de pagamento anunciados na própria página. O conteúdo do modal e um eventual upsell após confirmação ficaram sem verificação.']
        return False
    labels = {
      ('sofa',0):'primeiro seletor de variante', ('sofa',1):'segundo seletor de variante',
      ('bolsa-viagem-expansivel',0):'seletor de variante',
      ('comedouro-elevado',0):'seletor de variante',
    }
    normalized = {
      'Ej: Calle 10 # 54 - 23':'endereço', 'Ej: 3124009912':'celular',
      'Ej: Bogotá':'cidade', 'Ej: Calle 20 #7N-15':'endereço',
      'Ej: al lado de pastelpan':'referência do endereço',
      'Eje: Pedro Andres':'nome', 'Eje: Ortiz Vinegas':'sobrenome',
      'Eje: Calle 58 # 31-52':'endereço',
    }
    parsed = []
    for i,f in enumerate(fields):
        name = f.get('name','').strip()
        name = labels.get((slug.replace('protetor-sofa','sofa'),i),name) if name == 'SELECT' else normalized.get(name,name)
        parsed.append(name + (' *' if f.get('required') else ''))
    lines += [f'**App e campos visíveis.** {app}. {", ".join(parsed)}. O asterisco marca campo exibido como obrigatório.']
    offers = [x.replace('$', 'COP ') for x in form.get('offers', [])
              if x not in {'Subtotal','Envío','Total','TOTAL','Método de envío','método de envío 🇨🇴',
                           'Ingrese su dirección de envío','Información de Envío','2 - Escribe Tus Datos de Envío'
                          } and not x.startswith(('COMPLETA TU COMPRA','¡CONFIRMA TU PEDIDO','COMPLETAR COMPRA'))]
    if offers:
        lines += ['', '**Opções comerciais visíveis no formulário.** ' + ' · '.join(offers) + '.']
    lines += ['', 'Pacotes de quantidade e adicionais acima aparecem antes da confirmação. Não houve preenchimento nem envio dos formulários. Upsell após o pedido ficou sem verificação.']
    return True

stats = Counter()
rows = []
for target in targets:
    slug = target['slug']
    d = json.loads((data / f'b-{slug}.json').read_text())
    page, folder = d['page'], Path(d['folder'])
    admin, n = d['adminer'], notes[slug]
    host = urlsplit(d['url']).netloc
    lines = [f'# {names[slug]} · {host}', '',
        '**Coleta de 20/12/2026.** Leitura da vitrine pública para Colômbia e dos criativos arquivados. Preços em COP. Avaliações, desempenho do produto e contagens de loja são alegações exibidas nas fontes.',
        '', f'{link("Ficha na Adminer",target["admin"])} · {link("Vitrine observada",d["url"])}.']
    if d.get('alternate'):
        a = d['alternate']
        lines += ['', 'A página original da Tendoryx exigiu acesso por celular e bloqueou a visualização também no teste em viewport estreito. A análise abaixo é da Forja, um aspersor 360° comparável com ficha própria e 9 anúncios e 9 criativos no painel.',
            f'{link("Endereço bloqueado da Tendoryx",target["sales"])} · {link("Ficha Forja na Adminer",a["admin"])}.']
    if admin.get('ads'):
        lines += ['', f'**Adminer da referência original.** {admin["ads"]} anúncios e {admin["creatives"]} criativos. Variação exibida em 7 dias de {admin.get("seven") or "valor indisponível"}.']
    counts = Counter(x.get('advertiser','') for x in admin.get('grid',[]) if x.get('advertiser'))
    if counts:
        labels = ', '.join(f'{name} ({count})' for name,count in counts.most_common(4))
        lines += [f'**Grade observada.** {labels}. Contagem por anunciante entre os cartões lidos. O painel não confirmou gasto, vendas ou entrega diária de cada cartão.']
        card = next((x for x in admin['grid'] if x.get('u')),None)
        if card:
            lines += [link('Exemplo de cartão consultado',card['u'])+'.']
    else:
        lines += ['O painel não exibiu cartões individuais na grade consultada. A vitrine e o arquivo de criativos do garimpo anterior dão o vínculo documentado disponível.']

    heading(lines,'Capturas de topo a rodapé')
    for screen in d['screens']:
        shot = folder / Path(screen['name']).with_suffix('.png')
        w,h = png_size(shot)
        y = screen['y']
        offset = f'{y:,}'.replace(',','.')
        lines += [f'- {link(shot.name,shot)} · {w} × {h} px · seção capturada a partir de y≈{offset} px no navegador.']
        stats['png'] += 1
    lines += ['', 'Layout de celular com viewport CSS de 414 px. As medidas acima são dos PNGs gravados.']
    if slug=='estante-com-ventosas':
        lines += ['', 'O corpo móvel entrou após a rolagem. A captura complementar de computador do Garimpo 3 preserva o outro arranjo da mesma URL, incluindo pacotes ilustrados de 1 por COP 99.900, 2 por COP 169.900 e 3 por COP 209.900.',
                  link('Complemento de computador, captura do Garimpo 3',folder/'complemento-computador.png')+'.']

    heading(lines, 'Arquitetura em ordem')
    lines += [f'**Oferta observada.** {n["oferta"][0]}', '']
    lines += [f'{i}. {b}' for i,b in enumerate(n['bloco'],1)]
    lines += ['', f'**Gatilhos.** {n["gatilho"][0]}', '', f'**Objeções e limites.** {n["objecao"][0]}']
    if page['faq']:
        lines += ['', '**Perguntas explícitas.** ' + ' · '.join(page['faq'])]

    heading(lines,'Chamadas de compra')
    ctas = [x for x in page['ctas'] if not re.match(r'^Carrito(?:\s|$)',x['label'])
            and not (slug=='faixa-elastica' and x['label'] in {'CONTRAENTREGA','COMPRA SEGURA','Tu Pedido Colombia'})]
    stats['ctas'] += len(ctas)
    stats['pages_ctas'] += bool(ctas)
    if ctas:
        lines += [f'**{len(ctas)}** chamada(s) de pedido, compra ou adição ao carrinho identificada(s) como controle na versão móvel. Uma barra fixa conta uma vez.',
                  '']
        for x in sorted(ctas,key=lambda x:x['y']):
            pos=x['y']/max(1,page['h'])
            section='topo' if pos < .26 else 'corpo' if pos < .77 else 'fechamento'
            coords=f'y≈{x["y"]:,} px'.replace(',','.')
            lines += [f'- «{x["label"]}» · {section}, {coords}' + (' · barra fixa.' if x['fixed'] else '.')]
    else:
        lines += ['Nenhum controle acionável confirmado pela leitura estruturada da página.']
    if n['cta']:
        lines += ['', n['cta'][0]]
    if slug=='mop-360':
        lines += ['', 'A escada de pacotes também traz «Compra hoy y paga al recibir» dentro da imagem. Esse destaque está fora da contagem de controles identificados.']
    if slug=='comedouro-elevado':
        lines += ['', '«Comprar ahora – últimas unidades disponibles» reaparece como manchete junto ao GIF de fechamento. A contagem acima cobre o botão detectado.']
    if slug=='jogo-triangulos':
        lines += ['', '«Reta a tu familia hoy» é chamada editorial no corpo. O controle de pedido capturado próximo ao topo confirma a abertura do formulário.']
    stats['forms_full'] += add_form(lines,d,slug)
    stats['app_'+str(d['form'].get('app'))] += 1

    heading(lines,'GIFs e vídeos incorporados à vitrine')
    if not d['material']:
        lines += ['A visita não identificou vídeo acessível, GIF ou WebP animado na página renderizada.']
    else:
        lines += ['Posições aproximadas a partir do topo. GIFs e WebP animados são loops da página e mantêm o formato recebido.']
        for i,m in enumerate(d['material'],1):
            name = m.get('file')
            file = folder / name if name else None
            section = m.get('section') or 'Seção sem título textual'
            pos = m.get('y')
            source = m.get('source') or next(iter(m.get('sources',[])),None)
            style = 'registro em computador' if m.get('positionFromDesktop') else 'posição observada'
            position = f' · {style} y≈{int(pos):,} px'.replace(',','.') if pos is not None else ''
            if file:
                assert file.is_file(),file
                desc = link(file.name,file)
                if m.get('formatNote'):
                    desc += ' (' + m['formatNote'] + ')'
                stats['media_ready'] += 1
                stats['media_'+file.suffix] += 1
            else:
                desc = f'{str(m.get("type")).upper()} {i:02} · arquivo indisponível. {m.get("issue","A interface não exportou o arquivo.")}'
                stats['media_failed'] += 1
            lines += [f'- {desc} · «{section}»{position}.' + (' '+link('Origem incorporada',source)+'.' if source else '')]

    heading(lines,'Criativos de anúncio e continuidade')
    lines += [f'**Ponte anúncio → página.** {n["ponte"][0]}', '']
    stats['pages'] += 1
    if not target['ads']:
        lines += ['Não foi localizada peça publicitária previamente baixada para este SKU. Gancho de 0–3 segundos, edição e coincidência de tomadas ficaram sem verificação.']
        stats['pages_no_ads'] += 1
    else:
        for ad in target['ads']:
            assert Path(ad['file']).is_file(), ad['file']
            stats['ads'] += 1
            stats['ads_'+ad['kind']] += 1
            media_obs=matches.get(slug,{}).get(ad['id'])
            is_video=ad['kind']=='.mp4'
            if is_video:
                if not media_obs:
                    media_obs = ('A visita não identificou vídeo ou loop na vitrine atual.' if not d['material'] else
                                 'Mesmo arquivo ou sequência de tomadas na página não confirmado. A semelhança do uso é descrita acima.')
            else:
                media_obs='Peça estática. Os três primeiros segundos e uma sequência de vídeo não se aplicam.'
            label = 'Vídeo e gancho inicial' if is_video else 'Anúncio estático'
            obs = evidence(ad)
            if slug=='tapete-absorvente' and ad['id']=='C02':
                obs = 'A abertura visual acompanha a saída do banho de C03 no material cotejado. ' + obs
            lines += [f'- **{ad["id"]} · {label}.** {obs} **Na vitrine.** {media_obs} {link("Arquivo original",ad["file"])}' +
                      (' · '+link('Cartão na Adminer',ad['url']) if ad.get('url') else '')+'.']
        if target.get('origin'):
            lines += ['', f'{link("Garimpo anterior e referências da leitura direta das peças",target["origin"])}.']
        if any(ad['kind']=='.mp4' for ad in target['ads']):
            lines += ['As notas de abertura e edição usam o conteúdo visual dos arquivos já analisados, conforme a granularidade registrada. Áudio, vozes e música não foram reconfirmados nesta comparação de páginas.']
    (folder / 'estrutura.md').write_text('\n'.join(lines)+'\n')
    rows.append(dict(slug=slug, name=names[slug], host=host, path=str(folder/'estrutura.md'),
                     objection=n['objecao'][0], metric=admin.get('ads'), ctas=len(ctas),
                     motion=sum(bool(m.get('file')) for m in d['material'])))
(data/'indice-B.json').write_text(json.dumps({'stats':stats,'rows':rows},ensure_ascii=False,indent=2)+'\n')
print(dict(stats))
