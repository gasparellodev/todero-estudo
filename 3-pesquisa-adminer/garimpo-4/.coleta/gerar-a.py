from pathlib import Path
import json,re,subprocess,shutil
r=Path('garimpo-4').resolve()
c=r/'.coleta'
aids=['6a5e0052654efd0001f1b12a','6b067c5c7cbb2e00019b6d69','6a4fe7748914e000010caca2']
records=[json.loads((c/(i+'.json')).read_text()) for i in aids]
notes=json.loads((c/'a-notas.json').read_text()) if (c/'a-notas.json').exists() else {}
g,m,giro=records
def l(label,path):
    return f'[{label}]({path})'
def jpg_png(src,dest):
    if not dest.exists():
        subprocess.run(['sips','-s','format','png',str(src),'--out',str(dest)],capture_output=True,check=True)
def render_shot(d,folder):
    folder=Path(folder)
    name=d['s']['rawPrint']
    final=folder/(Path(name).stem+'.png')
    origin=Path(d['folder'])/name
    if final.exists():return final
    if d==g:
        segments=json.loads((c/'a-pagina-Gamepad.json').read_text())['parts']
        args=[]
        for f in segments:args+=['-i',str(folder/f)]
        subprocess.run(['ffmpeg','-v','error','-y',*args,'-filter_complex',f'vstack=inputs={len(segments)}','-frames:v','1',str(final)],check=True)
    else:jpg_png(origin,final)
    return final
def metrics(d):
    x=d
    ns=', '.join(x.get('names',[])) or 'sem anunciantes legíveis'
    return f'{l("Ficha Adminer",x["url"])} · **ativos** {x["ads"]} · **criativos ativos** {x["creatives"]} · **7 dias** {x["seven"]} · **30 dias** não exibidos · **publicado em** {x["published"]} · **pico do painel** {x["peak"]} · **preço da ficha** {x["price"]} · **anunciantes nos cartões** {ns} ({len(x["names"])} na amostra). Primeira aparição fora do painel sem confirmação.'
def entries(d,code,folder,prefix=''):
    out=[]
    for a in d['final']:
        file=a["file"]
        source=Path(d['folder'])/file
        asset=folder/(prefix+file)
        if asset!=source and not asset.exists():shutil.copy2(source,asset)
        key=code+'--'+file.split('-')[0]
        out += [f'### {prefix+file.split("-")[0]} · {a.get("title") or "criativo"}',
            f'{l("Arquivo original",asset)} · {l("Cartão ads_premium",a["url"])} · **reuso** {a.get("reuse") or "em aberto"} · **dias ativos** {a.get("days") or "em aberto"} · **CTA do cartão** {a.get("cta") or "em aberto"}.',
            '**Copy visível truncada.**' if a.get('truncated') else '**Copy visível do cartão.**',
            '\n'.join('> '+ln for ln in (a.get('copy') or 'Campo vazio').splitlines()),
            '**Leitura direta da mídia pelo GPT Work.** '+notes[key] if key in notes else '**Leitura direta do vídeo.** Arquivo encaminhado ao GPT Work.']
    return out
def output(folder,blocks):
    (folder/'ficha.md').write_text('\n\n'.join(blocks)+'\n')
gp=r/'Gamepad-X'
mp=r/'Soporte-Magnetico-360'
png_g=render_shot(g,gp)
png_m=render_shot(m,mp)
png_giro=render_shot(giro,mp)
output(gp,[
'# Gamepad X · controle telescópico para celular',
'**Identificação.** Candidato pelo formato de acessório de videogame. A foto da capa mostra dois módulos vermelhos e ciano, com encaixe central para o telefone. O formato lembra um Switch. A pista de um suporte branco arredondado segue sem confirmação.',
'**O que faz.** Prende um celular compatível entre dois controles para jogar com botões físicos.',
metrics(g),
l('Foto do produto',gp/'foto-produto.jpg'),
'## Oferta Marcret Online',
l('Página pública',g['s']['url'])+' · '+l('Captura integral',png_g),
'**Hero e sequência.** A vitrine abre em artes de jogo e conforto com a chamada “Más comodidad = más precisión”. Seguem condições comerciais, comparação/aplicações gráficas, seletor 1/2/3 e perguntas frequentes. A página é majoritariamente gráfica na parte anterior à oferta.',
'**Oferta.** Uma unidade a COP 109.900, duas a COP 189.900 (COP 94.950 cada) e três a COP 269.900 (aprox. COP 89.967 cada). COP 189.900 e COP 329.700 aparecem como referências de componentes específicos da escada, junto a descontos declarados. Frete grátis, pagamento ao receber e garantia anunciada de 30 dias. Checkout e condição geográfica sem pedido de teste.',
'**Prova e gatilhos.** +3.700 pedidos no último mês é alegação da página. As razões de compra dos kits são compra individual, jogar com um amigo e família/presente. “Más vendido” indica destaque editorial da loja.',
'**FAQ.** Compatibilidade iOS/Android, conexão, jogos suportados, latência, prazo, COD e garantia. Não foi confirmada compatibilidade por modelo nem a marca dos controles.',
'**Formulário.** EasySell identificado pelos controles públicos da vitrine.',
'## Criativos',
*entries(g,'Gamepad-X',gp),
'## Comentários e busca de SKU',
'**Comentários de leads.** A biblioteca da Meta mostrou Marcret Online, sem conversa pública do anúncio na amostra consultada. '+l('Biblioteca do anunciante',g['final'][0]['meta']),
'**Perguntas a investigar.** '+g['doubts'],
'**Três buscas em espanhol**',
'\n'.join('- `'+s+'`' for s in g['terms']),
'**Falta validar.** Dimensão útil da garra, protocolo de conexão, jogos compatíveis, bateria, fornecedor e conformidade aplicável. O celular da demonstração não deve ser tratado como item do kit.'
])
output(mp,[
'# Soporte Magnético 360° · suporte de celular com ventosa',
'**Identificação.** Candidato pela função de suporte e desenho compacto arredondado. A peça Kronica fotografada é escura. A vitrine comparável GiroMax lista Blanco e Negro, sem disponibilidade de variante verificada. Não foi possível vincular a lembrança de Vinícius a qualquer uma das duas referências.',
'**O que faz.** Fixa o celular por ímã em suporte articulado com ventosa de rosca para superfícies lisas.',
metrics(m),l('Foto de identificação do Kronica',mp/'foto-produto.jpg'),
'## Oferta Kronica Shop',
l('Página pública',m['s']['url'])+' · '+l('Captura integral',png_m),
'**Preço e condições.** COP 79.900 frente a COP 114.900. A vitrine oferece frete grátis anunciado para a Colômbia, pagamento em dinheiro ao receber e garantia de 10 dias por defeito ou erro. Nenhuma escada de preço adicional ficou confirmada na página pública.',
'**Página.** Hero com “Tu espejo se vuelve tu trípode” e CTA. Depois comparação antes/depois, sequência em três movimentos, problema de se gravar, depoimentos, comparação com apoios improvisados, explicação de ventosa com rosca e ímã, FAQ, passo a passo, usos secundários e ficha/fechamento.',
'**Objeções.** Compatibilidade, aparelho pesado, tipos de superfície, risco de soltar, caixa e garantia. Os depoimentos sobre uso em veículo pertencem ao vendedor.',
'## Oferta comparável GiroMax Pro · Economix',
metrics(giro),l('Página pública',giro['s']['url'])+' · '+l('Captura integral',png_giro),
'**Oferta observada.** COP 59.900 e COP 89.900 aparecem juntos. O painel registra COP 59.900. O estado do seletor registrava variante indisponível na captura, portanto o total não ficou confirmado. A página expõe Blanco e Negro, COD e frete grátis, e componentes Releasit.',
'**Página.** Gatilhos de stock e visualizações, demonstração de ajuste e sucção, avaliação declarada, comparações de uso, variantes e oferta, ficha, percentuais promocionais, depoimentos em formato de Facebook e FAQ. Dúvidas sobre superfície, ângulo, sucção, ímã, cartões e devolução. Provas de desempenho rodoviário e percentuais permanecem alegações.',
'**Continuidade.** Mesmo mecanismo geral de ventosa e aro magnético. As duas vitrines focam situações diferentes, espelho para gravar e carro para navegação. Dimensão, acabamento e equivalência de SKU não foram confirmados. A variante blanca é a melhor pista de cor encontrada na família.',
'## Criativos Kronica e GiroMax',
'Quatro cartões baixados, três edições distintas. GiroMax C01/C02 têm o mesmo conteúdo visual na comparação normalizada a 2 quadros por segundo. A peça C03 recuperada traz outro gancho e montagem.',
*entries(m,'Soporte-Magnetico-360',mp),
*entries(giro,'GiroMax',mp,'GiroMax-'),
'## Comentários e busca de SKU',
'**Comentários de leads.** Sem conversa pública verificável nos cartões da amostra. A vitrine de GiroMax mostra testemunhos diagramados como Facebook, sem fonte pública vinculada a um anúncio específico.',
'**Perguntas a investigar.** '+m['doubts'],
'**Três buscas em espanhol**',
'\n'.join('- `'+s+'`' for s in m['terms']),
'**Falta validar.** Modelo exato, cor disponível, peso máximo, superfícies permitidas, conteúdo do kit, anel para celulares sem suporte magnético, adesão em tempo e estabilidade. Para qualquer demonstração automotiva, gravar com o veículo parado.'
])
ix=[
'# Parte A · identificação do suporte',
'O BladeStand não corresponde à descrição. A Adminer o identifica como placa universal de corte e a oferta explica instalação de serra/fresadora compacta. '+l('Adminer · BladeStand','https://app.adminer.pro/users/me/products/68e946dcd8f5be0001848c70')+' · '+l('Oferta Sharkoon','https://sharkoon.shop/products/bladestand')+'.',
'Foram triadas 38 combinações de busca por termos e moeda e encontrados 290 links distintos. A consulta começou na Colômbia e foi ampliada a México, Chile, Peru e Brasil. A busca literal Wii não retornou produtos no recorte. Fotos e vitrines foram usadas para eliminar correspondências apenas de nome.',
f'- {l("Gamepad X",gp/"ficha.md")} · encaixa o celular entre dois controles, lembrando um Switch. Três criativos da Marcret.',
f'- {l("Soporte Magnético 360° / GiroMax",mp/"ficha.md")} · ventosa e aro magnético arredondados. Três edições distintas em duas vitrines comparáveis. Um quarto cartão repete visualmente uma edição. GiroMax lista a cor branca.',
'**Veredito.** Identidade exata do suporte lembrado ainda não confirmada. A comparação distingue a pista de forma de console, mais forte no Gamepad X, e as pistas de suporte arredondado e disponibilidade anunciada de branco, mais fortes em GiroMax. A foto principal do Gamepad não corresponde à cor descrita.'
]
(r/'PARTE-A.md').write_text('\n\n'.join(ix)+'\n')
