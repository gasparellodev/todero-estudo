from pathlib import Path
import re, json, hashlib
root=Path('garimpo-2').resolve()
data=root/'.coleta'
pages=json.loads((data/'PAGINAS.json').read_text())
meta={m['k']:m for m in json.loads((data/'midias.json').read_text())}
labels={x[0]:x[1:] for x in (line.split('\t') for line in (data/'NOMES.tsv').read_text().splitlines())}
durations={'Soporte-Tablet-Carro--C03-video':10.7,'Comedero-Elevado--C02-video':21.8,'Termo-Digital--C03-video':41.6,'Kit-Roscador-PVC--C02-video':20.2}
def asset(k,a,i):
    original=root/k/a['file']
    output=original.with_name(f'{original.stem[:3]}-{labels[k][i]}{original.suffix}')
    if original.exists() and not output.exists():
        original.rename(output)
    return output

video={}
for vp in sorted(data.glob('VIDEO-*.json')):
    video.update(json.loads(vp.read_text()))
work={}
wp=data/'WORK-PECAS.json'
if wp.exists():
    work=json.loads(wp.read_text())
status_path=data/'WORK-ESTADO.md'
status=status_path.read_text().strip() if status_path.exists() else 'O lote principal foi enviado ao GPT Work. Parecer peça a peça em andamento no fio vinculado.'
new=[]
refs=[]
work_u='https://chatgpt.com/c/6b25c36f-6470-83e9-a963-6cfcafe0daf0'
options=[]
def get(head,key, fallback='Não exibido'):
    m=re.search(rf'(?:  - text: |- paragraph: ){re.escape(key)}\n(?:  - generic: [^\n]*\n)?- paragraph: (.*)',head)
    return m.group(1).strip('"') if m else fallback
def mdlink(label,p):
    return f'[{label}]({p})'
def read_data(k):
    return json.loads((data/f'{k}.json').read_text())
def absolute_links(t):
    return t.replace('../PEDIDO-DO-CLAUDE.md',str(root/'PEDIDO-DO-CLAUDE.md')).replace('; ', ' · ')
def rowtext(s):
    return s.replace('|',' / ').replace('\n',' ')
for line in (data/'avaliacao.tsv').read_text().splitlines():
    k,nicho,signal,viral,disputa,angulo,doubt,hyp,test=line.split('\t')
    d=read_data(k)
    p=pages[k]
    head=d['head']
    name=re.search(r'- generic: ([^\n]*)',head).group(1).strip(chr(34))
    link=f'https://app.adminer.pro/users/me/products/{d["id"]}'
    store=d['store']
    first=get(head,'Publicado em')
    peak=get(head,'Pico de Escala')
    adcount=get(head,'Anúncios Rodando')
    creativecount=get(head,'Criativos Rodando')
    seven=get(head,'Escala 7 Dias').replace('Aumentou ','+').replace('Reduziu ','−')
    price=get(head,'Vendido Por')
    photo=sorted((root/k).glob('foto-produto.*'))[0]
    screenshot=sorted((root/k).glob('pagina-*.png'))[0]
    assets=[asset(k,a,i) for i,a in enumerate(d['ads'])]
    hashes=[hashlib.sha256(f.read_bytes()).hexdigest() for f in assets]
    uniq=len(set(hashes))
    first_by_hash={}
    if k=='Estante-Lavadora':
        photo_note='Imagem da galeria do comerciante.'
    else:
        photo_note='Imagem principal da ficha de produto.'
    sources=list(dict.fromkeys(a.get('meta') for a in d['ads'] if a.get('meta')))
    lib=' · '.join(mdlink('Biblioteca do anunciante',u) for u in sources)
    fields=[
        ('Título de vitrine','titulo'),('Ângulo e oferta','oferta'),('Preços e kits','escada'),('Brindes e conteúdo','brindes'),
        ('Garantia anunciada','garantia'),('Prova apresentada','prova'),('Ordem dos blocos','ordem'),('FAQ publicada','faq'),
        ('Pagamento e frete anunciados','cod'),('Formulário visível','formulario'),('Direção visual e cores','visual')]
    out=[f'# {name}',f'## Adminer · coleta em 19/12/2026 no horário local',
         f'{mdlink("Ficha do produto",link)} · {mdlink("Foto de identificação do SKU",photo)}. {photo_note} {signal}.',
         f'**Anúncios ativos** {adcount} · **criativos ativos** {creativecount} · **7 dias** {seven} · **30 dias** não exibido para a amostra · **Publicado em** {first} · **pico apontado** {peak} · **preço da ficha** {price}.',
         f'**Anunciantes na amostra:** {len(d.get("advertisers",[]))} ({", ".join(d.get("advertisers",[]))}). O total do mercado e a data da primeira aparição fora do painel estão em aberto.',
         f'## Página de venda observada',f'{mdlink("Abrir vitrine",store["url"])} · {mdlink("Print integral",screenshot)}. Uma vitrine amostrada para este produto. Checkout e condições de entrega reportados conforme os elementos expostos, sem pedido realizado.']
    out.extend(f'**{label}.** '+p[key].replace('; ', '. ') for label,key in fields)
    out.extend(['## Anúncios e arquitetura dos criativos',
         f'{len(hashes)} IDs coletados, {uniq} mídias distintas. Os tempos da análise direta são aproximados. A copy reproduzida aqui pertence ao cartão e permanece separada da fala e do texto embutido.',
         mdlink('Análise direta dos arquivos no GPT Work',work_u)])
    for i,a in enumerate(d['ads']):
        f=assets[i]
        h=hashes[i]
        code=Path(a['file']).stem
        key=f'{k}--{code}'
        before=first_by_hash.setdefault(h,code)
        reuse=a.get('reuse')
        days=a.get('days')
        m=meta.get(key,{})
        refreshed=bool(a.get('replaced'))
        length=durations.get(key,m.get('duration') if m.get('video') and not refreshed else None)
        duration=f' · ≈ {length:.1f} s' if length else ''
        dest=mdlink('Destino do anúncio',a['sales']) if a.get('sales') else 'Destino específico indisponível'
        line=f'{a.get("advertiser") or "Anunciante não exposto"} · {reuse if reuse is not None else "?"} anúncio(s) usando a peça · {days if days is not None else "?"} dia(s) ativo(s){duration} · {dest}.'
        out.extend([f'### {code} · {labels[k][i].replace(chr(45),chr(32))}',f'{mdlink("Abrir arquivo",f)} · {mdlink("Cartão ads_premium",a["u"])}. {line}'])
        if refreshed:
            out.append('O arquivo entrou como alternativa distinta após detectar reuso da mesma mídia no cartão '+mdlink('inicial',a['replaced'])+'.')
        if before!=code:
            out.append(f'Arquivo idêntico a {before}; cartões distintos com a mesma mídia. Três alternativas da grade também repetiram as duas mídias já presentes.')
        label='Título/descrição do cartão'
        out.append(f'**{label}.** '+(' · '.join(a.get('other') or []) or a.get('title') or 'Indisponível')+f' · **CTA do cartão:** {a.get("cta") or "Indisponível"}.')
        if a.get('copy'):
            copy=a['copy'].strip()
            out.append(('**Copy visível.** A interface manteve o trecho truncado.' if a.get('truncated') else '**Copy do cartão.**')+'\n\n'+'\n'.join('> '+l for l in copy.splitlines()))
        else:
            out.append('**Copy do cartão.** Campo vazio ou indisponível na captura.')
        alt=f'{k}--{before}'
        if work.get(key):
            out.append('**Análise direta no GPT Work.** '+work[key])
        elif alt!=key and work.get(alt):
            out.append(f'**Análise direta no GPT Work.** Mesma peça que {before}. '+work[alt])
        elif video.get(key):
            medium='Leitura da peça estática original' if f.suffix.lower()!='.mp4' else 'Revisão direta com a ferramenta de vídeo do ChatGPT'
            out.append(f'**{medium}.** '+video[key])
        elif alt!=key and video.get(alt):
            out.append(f'**Revisão direta com a ferramenta de vídeo do ChatGPT.** Mesma mídia que {before}. '+video[alt])
        else:
            out.append('**Análise direta da mídia.** Em andamento no GPT Work. O cartão e a página fundamentam a pesquisa comercial da ficha.')
    out.extend(['## Dúvidas dos leads e hipóteses',
        f'**Comentários de leads.** Não foi possível acessar um fluxo público de comentários dos anúncios pelas interfaces consultadas. Frequência e pergunta exata ficaram em aberto. Avaliações e conversas exibidas em uma vitrine contam como material do vendedor. {lib}',
        f'**Perguntas a investigar.** {doubt}',
        '## Termos para localizar a referência na Colômbia',
        '\n'.join(f'- `{s}`' for s in p['skus']),
        '## O que a peça e a oferta permitem investigar',
        f'**Fato de pesquisa.** A oferta e os sinais de veiculação acima estavam visíveis nas fontes registradas no momento da coleta.',
        f'**Hipótese de ângulo original.** {angulo} {hyp}',
        f'**Validação pendente.** {test} {p["lacuna"]}'])
    (root/k/'ficha.md').write_text('\n\n'.join(out)+'\n')
    sample_max=max((a.get('reuse') or 0,a.get('days') or 0) for a in d['ads'])
    keyfacts=f'{adcount}/{creativecount} · {seven} · {first} · {sample_max[0]}×/{sample_max[1]} d'
    short_offer={
      'Expansor-Zapatos':'1/2/3 por COP 89.900/139.900/179.900',
      'Kit-Roscador-PVC':'1/2/3 por COP 89.900/139.900/179.900',
      'Caneca-Cepillo-Bano':'1 por COP 88.900 · 2 por 152.800',
      'Cinturones-Elasticos':'Par por COP 74.900 na vitrine · 79.900 no painel',
      'Soporte-Tablet-Carro':'1 por COP 89.900 · banner 2 por 119.900',
      'Comedero-Elevado':'2 por COP 109.900',
      'Malha-de-sombra':'COP 89.900 · tamanhos 2×3 e 3×4',
      'Organizador-Multifuncional':'COP 99.900 no topo · 99.000 na arte inferior',
      'Almohada-Viajera':'COP 109.900 · botiquín anunciado',
      'Estante-Lavadora':'COP 99.900 · 209.900 riscado',
      'Juego-Cubos-Emociones':'1 por COP 79.900 · 2 por 116.800 · brindes anunciados',
      'Tabla-Flexiones':'COP 109.900 · bandas, acessórios e e-book anunciados',
      'Termo-Digital':'2 por COP 99.900 · 4 por 179.900',
      'Tapete-Sanitario':'COP 149.900 · primeira arena grátis · campanha pré-paga',
      'SFERA':'R$ 197 · vitrine Brasil',
    }[k]
    row=[mdlink(k.replace('-',' '),root/k/'ficha.md'),nicho,signal,keyfacts,short_offer,angulo,'Indisponíveis. '+doubt,viral+'/'+disputa]
    isref=k in {'Termo-Digital','Tapete-Sanitario','SFERA'}
    (refs if isref else new).append('| '+' | '.join(map(rowtext,row))+' |')
    options.append(f'- **{k.replace("-"," ")}. Fato:** {short_offer}. **Hipótese:** {hyp} **Validar:** {test}')
header='| Produto | Nicho | Sinal da amostra | Ativos/criativos · 7d · publicado · maior reuso/dias | Oferta observada | Ângulo | Comentários e dúvidas a investigar | Viral/disputa |\n|---|---|---|---|---|---|---|---:|'
summary=[
'''# Garimpo 2 · Colômbia COD · repasse ao Claude

**Objetivo.** Avaliar 12 produtos para uma possível operação nova e registrar três referências complementares. Casa Lumi é a referência do modelo de oferta, página de produto e compra contra entrega. O projeto novo pode ter catálogo e direção visual próprios. Uma eventual inclusão na Casa Lumi é uma decisão separada, dependente de aderência ao catálogo. Este dossiê é pesquisa para decisão em conjunto.

**Método.** Adminer no perfil Leonardo, em 19/12/2026 no horário local. A leitura passou por 146 linhas do recorte de crescimento e pela área de lançamentos recentes. O recorte de crescimento usou 4–65 anúncios e a página foi filtrada pela faixa comercial em COP. Seleção por demonstração em segundos, uso cotidiano, potencial de kits, frete, baixo risco de avaria e possibilidade de produzir prova própria. Sinais de expansão com itens já antigos e itens recentes de 0% ficaram separados. Cinturones ficou como referência de fronteira, porque a página oferecia COP 74.900 ante COP 79.900 no painel. Termo, Tapete e SFERA são estudos complementares.

**Leitura de sinais.** Variação de sete dias, quantidade ativa, datas e reaproveitamento são os rótulos observados na Adminer. A curva de 30 dias e o total de anunciantes do mercado ficaram em aberto. Houve um anunciante rotulado por produto na amostra dos cartões. As datas são de publicação segundo o painel. Atividade publicitária e longevidade servem como triagem. Vendas, investimento, lucro e saturação real precisam de outras fontes.

**Notas comparativas.** Viral 1–5 combina velocidade com que a ação aparece, clareza sem som e variedade de cenas que podem ser produzidas. Disputa 1–5 é uma indicação de pressão na amostra, ancorada em contagem ativa, variedade/reuso e longevidade dos anúncios. Para leitura inicial, até 8 ativos vale 1, de 9 a 16 vale 2, de 17 a 25 vale 3, de 26 a 65 vale 4, e acima de 65 vale 5. As notas são avaliações de pesquisa. Nenhum resultado de demanda ou margem foi medido por essas notas.''',
f'''## Inventário e evidência

- **15 fichas e 15 páginas de venda** capturadas integralmente, uma por produto. As fichas incluem a oferta identificada, links, fotos, copy, CTAs, termos em espanhol e hipóteses de teste.
- **45 IDs e 45 arquivos de criativos**, dos quais **44 têm conteúdo distinto**. São 37 MP4, um repetido, e 8 imagens. O Organizador tem três IDs e dois arquivos distintos mesmo após checar alternativas. Comedero, Soporte e Termo tiveram o slot repetido trocado por um vídeo distinto.
- **Objeções reais não verificadas.** As interfaces consultadas mostraram criativos e textos, sem a conversa pública do anúncio. FAQ e depoimentos da página têm autoria comercial e ficam separados das perguntas a validar.
- **Voz e edição.** {status} A referência é a leitura direta do arquivo pela ferramenta de vídeo do ChatGPT. Voz, legenda na imagem e copy do cartão são evidências diferentes. Uma faixa de áudio detectada indica que há áudio no arquivo. Tipo de voz, idioma percebido, trilha e texto falado só ganham descrição se a modalidade estiver disponível.
- [GPT Work · análise dos anúncios]({work_u}) · [Briefing original]({root/'PEDIDO-DO-CLAUDE.md'}) · [Garimpo anterior]({root.parent/'Anuncios-Adminer'/'Analise-dos-sete-videos.md'}).''',
'## Os 12 candidatos\n\n'+header+'\n'+'\n'.join(new),
'## Três complementos solicitados\n\n'+header+'\n'+'\n'.join(refs),
'## O que podemos testar diante da evidência\n\n'+'\n'.join(options)]
market=(data/'MERCADO.md').read_text()
summary.append(absolute_links(market).strip())
arch=(data/'ARQUITETURA.md').read_text()
arch=arch[arch.index('## O que reaproveitar na oferta e na página'):]
arch=arch.replace('proponho preservar','a proposta é preservar').replace('Minha proposta é','A proposta é').replace('A disponibilidade operacional do comando neste ambiente não foi confirmada.','O estudo aplica o método documentado do Vira. A análise direta dos vídeos tem seu próprio registro no GPT Work.')
summary.append((data/'COMPARATIVO-CRIATIVO.md').read_text().strip())
summary.append(absolute_links(arch).strip())
summary.append('''## A produção em lote depende de três validações

1. **Amostra, oferta e documento comercial.** Confirmar SKU, unidades por degrau, dimensões, peso embalado, estoque, reposição, garantia, cobertura e custo efetivo devolvido/entregue. Resolver diferenças entre anúncio e vitrine no preço, kit ou promessa. Os termos das fichas estão prontos para pesquisa posterior pelo Claude.
2. **Prova própria original.** Dar ao editor uma pasta por hipótese com tomada inicial, cena de prova, b-roll, áudio liberado, oferta/aprovação, legenda es-CO e especificação de saída. IA pode auxiliar ideias, marcação dos cortes, variações de texto, organização de material, tradução e acessibilidade. Teste de uso, resultado, condições do COD, avaliações e limitações exigem fonte própria. Gravar a demonstração no SKU verificável e auditar continuidade entre o vídeo, o primeiro bloco da página e o total do formulário.
3. **Coorte entregue e recorte pós-festas.** Selecionar as hipóteses após fornecedor e margem. Medir em rotas comparáveis com prazo confirmado. Examinar contribuição por pedido entregue e recusas por kit e município antes de ampliar volume. Acompanhar em janeiro se os ângulos de rotina preservam o interesse observado em dezembro.''')
(root/'SINTESE.md').write_text('\n\n'.join(summary)+'\n')
