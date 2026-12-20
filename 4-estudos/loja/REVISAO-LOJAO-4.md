# Revisão 4 do Lojão Todero · prévia de 20/12/2026 (depois da síntese 4)

Revisão independente da rodada descrita em `APLICACAO-SINTESE-4.md`. Não editei nenhum arquivo do projeto: só li, rodei o build e medi. O `python3 build.py` passou e gerou um `index.html` idêntico ao que já estava na pasta (mesmo MD5).

Tudo foi conferido no HTML final, em Chrome headless, com as Notas desligadas, em 390, 680 e 1440 px. O preview `lojao-previa` (porta 8794) não estava rodando; usei o arquivo direto.

Classes: **B** bloqueia · **I** importante · **M** menor.

## 1. Veredito

**Ainda não vai ao Vinícius. São 3 bloqueios, todos de texto, sem mexer em estrutura.**

A rodada entregou o que prometeu em arquitetura, oferta e formulário:
- preço, quantidade e envio batem em todos os lugares, nas 77 ofertas dos 35 produtos;
- o formulário com Departamento funciona no pedido e no carrinho, sem erro no console;
- nenhuma página cresceu (média de 9.667 para 9.478 px a 390 px) e a home não mudou.

O que segura:
- **B1.** O «Ajedrez magnético» não é xadrez, e a página inteira descreve xadrez.
- **B2.** Sete alegações de desempenho ou conteúdo sem medida, que a própria página desmente em outro bloco.
- **B3.** A palavra «garantía» aparece em todas as páginas (rodapé) e na home.

Depois deles, os importantes I1 a I6 valem uma rodada curta antes do envio.

## 2. Bloqueia

### B1 · Juego magnético: o produto é um jogo de pedras magnéticas, não xadrez

**O que o produto é.** A foto do fornecedor (`arte/lojao/ref-drop/2200604.jpg`) mostra:
- bandeja plástica azul com grade;
- cerca de 20 pedras pretas magnéticas;
- uma corda que delimita a área de jogo;
- uma roleta de desafios com textos em inglês («Recite a poem», «Kiss daddy»).

É o jogo conhecido como batalha de ímãs: cada jogador coloca uma pedra dentro da corda sem deixar que elas se atraiam; quem faz as pedras grudarem leva as que grudaram, e ganha quem fica sem pedras. As nossas imagens (`lojao/img/n-juego-magnetico-estudio.jpg`, `-solucion`, `-detalle`) mostram esse mesmo produto, sem a roleta no estúdio.

**O que o texto diz** (`produtos.json`, produto na linha 9726):

| Linha | Campo | Texto visível | Problema |
|---|---|---|---|
| 9727 | nome | Ajedrez magnético | o mercado usa esse nome, mas sozinho promete xadrez |
| 9728 | largo | Juego de ajedrez con tablero y piezas magnéticas… en viaje | não é xadrez |
| 9733 | solucao | Un set de ajedrez magnético: tablero y piezas… | idem |
| 9734 | gancho (também no fecho) | …con piezas que no se mueven | é o contrário: o jogo é as peças se moverem e grudarem |
| 9750 | ñapa (2× na página) | reglas básicas del ajedrez en 1 página | guia de outro jogo |
| 9762 | faixa | Para viaje | bandeja rígida com pedras soltas |
| 9766 | lo que sí | Permite jugar ajedrez en casa o en viaje | falso |
| 9804 | FAQ | Son magnéticas y se quedan en su lugar | falso para este jogo |
| 9866 | banner da solução | Ajedrez que no se desordena | falso |
| 9910 | lo que recibes | 1 tablero de ajedrez magnético | falso |
| 9927 | objeção 3 | Es un ajedrez para jugar en familia | falso |
| 9931 a 9943 | «Contra lo que haces hoy» | El magnético vs. el de piezas sueltas · Se quedan en su casilla · En el carro o el bus | compara com xadrez de peças soltas |

A aplicação da síntese 4 diz que as respostas ficaram neutras; só o 1º cartão ficou. A checagem do build não pega porque «ajedrez» é o termo do próprio produto.

**Correção.** Reescrever o produto inteiro como o jogo real:
- nome «Juego magnético de batalla» (ou manter «Ajedrez magnético» só como apelido de busca em `kw`);
- 1º cartão respondendo como se joga em 3 frases (turnos, pedra dentro da corda, quem junta pedras as leva);
- ñapa «Reglas del juego en 1 página»;
- tirar «viaje», «casilla», «no se mueven» e o comparativo com xadrez; comparar com «otra noche de pantallas»;
- «No es para menores de 3 años: trae imanes pequeños» (peças pequenas e ímãs: aviso obrigatório, hoje ausente);
- decidir com o dono o que fazer com a roleta em inglês (não mostrar, ou dizer que vem em inglês).

Enquanto isso não for feito, tirar o produto da vitrine.

### B2 · Alegações sem medida que a própria página desmente

A regra proíbe desempenho não medido. Nestes casos um bloco afirma e outro bloco da mesma página diz que ainda não se sabe.

| Produto | Onde afirma (`produtos.json`) | Onde a página desmente | Correção |
|---|---|---|---|
| tapete-bano | l. 4180 FAQ «Superficie suave con base antideslizante»; l. 4134 faixa «Absorbe el agua»; l. 4108 «Absorbe el agua de tus pies y mantiene el piso más seco» | 1º cartão: «No te prometemos cuánto absorbe ni que evite resbalones» | FAQ: tirar «base antideslizante»; faixa: «Para la salida de la ducha»; solução: «Pisas el tapete, no el piso mojado» |
| pedalera | l. 9320 detalhe «Pedal compacto con base antideslizante» | FAQ «¿Se mueve en el piso?»: «Depende de la base y de la superficie» | título «Pedal compacto para usar sentado» |
| kit-viaje | l. 8329 fecho «Viaja liviano y sin derrames» | FAQ «¿Se riega si lo muevo?»: «Depende del cierre del frasco» | «Viaja liviano, cada cosa en su frasco» |
| potes | l. 3216 faixa «Con etiquetas para marcar» (e l. 3353) | FAQ «¿Traen etiquetas?»: «Te confirmamos… qué trae tu set» | tirar da faixa até confirmar |
| tabla | l. 218 FAQ «Trae almohadillas antideslizantes»; `largo` «…2 mangos y 2 bandas»; bloco «Lo que llega en la caja» | 1º cartão: «Qué trae tu kit te lo confirmamos por WhatsApp» | ou confirmar o lote (pendência antiga do dono) ou tirar «2 bandas» e «almohadillas» do texto visível |
| reja-mascotas | l. 7082 FAQ «la malla es de 110 cm» | ficha e «Lo que recibes» escondem os mesmos 110 cm como [CONFIRMAR] (l. 7060 e 7211) | um critério só: se o anúncio do fornecedor vale, mostrar em todo lugar; se não, esconder na FAQ |
| cubos | «Docentes de preescolar y primaria, psicólogos y terapeutas lo usan para…» (bloco do aula) | não há fonte: é prova social declarada | «Puede servir a docentes y terapeutas para…» |

Mais leves, do mesmo tipo (classe M): cinturon l. 2306 «ni que pite en el aeropuerto»; filtro «acero inoxidable» com a qualidade do aço em [CONFIRMAR]; filtro e papel-cocina «se limpia en segundos».

### B3 · «Garantía» visível em todas as páginas

- `build.py` l. 624: link «Cambios y garantía» no rodapé (aparece nas 46 rotas).
- `build.py` l. 564: o mesmo link na nota do bloco «Cómo se paga» da home.
- `build.py` l. 793: título «Cambios y garantía» na home.

O próprio `docs/lojao.json` (l. 751) diz «No se publica "garantía" sin regla escrita». Não é promessa, mas a palavra está proibida e o cliente lê como promessa. Já estava assim antes desta rodada.

**Correção.** Trocar os três por «Cambios» (o rodapé já tem «Derecho de retracto» em Legal). Acrescentar `\bgarant[ií]a` à lista de palavras proibidas do build, liberando «no garantizamos» e «sin garantías de».

## 3. Importante

### I1 · «¿Te sirve?» não existe em 6 produtos e está quase vazio em outros 2

Medido a 390 px:
- **Sem a seção** (fica só nas Notas): tabla, termo, pelafacil, panos, pala e bandas. Tabla e bandas têm ficha de concorrente.
- **Com a seção, mas só o título, uma «Ficha técnica» de uma linha e a frase de envio:** solar («Carga · Panel solar») e quitapelos.

Causa: `te_sirve()` em `build.py` l. 1379 marca a seção inteira como `so-notas` quando não há «medir» e todo o «Lo que recibes» depende de [CONFIRMAR]. Junto some a linha «Envío por transportadora. El plazo depende de tu ciudad…», que só resta como selo no bloco de oferta.

**Correção.** A seção nunca some: no mínimo mostra «Lo que recibes» com o item que o rótulo da oferta já afirma («Una pala», «Un par de termos») e a linha de envio. Esconder o acordeão «Ficha técnica» quando sobrar menos de 3 linhas (hoje abre para 1 linha em 16 páginas).

### I2 · A dúvida nº 1 é respondida com «te confirmamos» em vez de resposta

Os 22 produtos com ficha têm o 1º cartão na dúvida certa da SINTESE, e nenhum promete medida não confirmada. Mas a honestidade virou adiamento:

| Produto | 1º cartão | Problema |
|---|---|---|
| trapero (l. 5187) | «¿Trae balde y cuántas mopas?» → «Te confirmamos por WhatsApp qué trae tu pedido… y si viene con balde» | não responde nada; e a nossa foto de estúdio e a do fornecedor (`ref-drop/2231110.jpg`) mostram o balde com escorredor |
| potes | «¿De qué tamaño son y cierran bien?» → só «Son 7 recipientes con tapa» | metade da dúvida adiada, num produto chamado «herméticos» |
| solar | «…¿cuántas trae cada kit?» → adiado | o cliente não sabe quantas luzes compra por $134.900 |
| tabla | «¿Qué trae el kit…?» → adiado | ver B2 |
| juego-magnetico | «¿Cómo se juega y qué trae?» → não diz como se joga | ver B1 |
| parrilla, comedero, pedalera | parte da resposta adiada | aceitável, mas fraca |

Nos cartões 2 a 4 e na FAQ há mais 12 respostas que são só «Te confirmamos… antes de despachar» ou «Depende de…»: parrilla «¿carbón o gas?» (a foto mostra carvão e a ñapa da l. 5900 ensina a acender carvão), tapete-bano «¿Qué medida tiene?», reja «¿Necesito taladro?», protector-sofa «¿Se corre?» e «¿Es impermeable?», escobilla, kit-viaje, pedalera, relleno, bandas, sapatero, termo, repisa.

**Correção.**
- Trapero, solar e potes: conteúdo do pacote é pré-requisito de anúncio. Confirmar com o fornecedor antes de mandar tráfego; até lá, dizer o que a foto mostra só se for o mesmo SKU.
- Cartão ou pergunta cuja resposta visível é só adiamento vai para as Notas (o build pode fazer isso: resposta que casa com `^(Te (lo |la |las )?confirmamos|Te decimos|Depende)` e tem menos de 90 caracteres).
- Tirar «con la muestra» do texto do cliente (termo, tapete-bano, gamepad): conta para o cliente que a loja ainda não viu o produto.

### I3 · «¿Cuándo pago y cuánto demora?» só responde a metade, em 33 páginas

A resposta visível é «Pagas cuando lo recibes, en la puerta.» A frase do prazo existe no dado, mas a função `frases()` a esconde porque ela vem seguida de «[CONFIRMAR plazos reales]». Em 8 páginas essa é a única pergunta da seção «Preguntas» (tapete, caneca, cinturon, panos, tendedero, aspersor, solar e bolsa-viaje).

**Correção.** Na resposta, tirar o marcador da frase e levar a pendência para `notas`: «Pagas cuando lo recibes, en la puerta. El plazo depende de tu ciudad: te lo confirmamos por WhatsApp antes de despachar.» (é o mesmo texto de `ENVIO_PLAZO`). Seção «Preguntas» com uma pergunta só deixa de aparecer, porque «Así va tu pedido» já responde.

### I4 · As checagens novas do build pegam o que anunciam, mas deixam passar o óbvio

Teste por mutação numa cópia em `/private/tmp/claude-501/s/868846715284/scratchpad/rev4/mut/` (o arquivo real não foi tocado). Cerca de 50 mutações, uma por vez.

**Pegou:** preço fora da escada, «2x1» e «40% de descuento» nas chamadas, «Envío gratis en 2 a 5 días», «Envío sin costo», palavra de outro canto, rótulo com número errado, contagem interna desproporcional, unidades ≠ rótulo, proveedor, bodega, Nintendo, Switch, «$99.900» e «Envío gratis» no `app.js`.

**Passou e não devia:**

| Grupo | Mutação que passou |
|---|---|
| Honestidade | «Garantía de 30 días» (FAQ e benefício) · «Llega en 3 días» · «Entrega en 48 horas» · «te llega mañana» · «Despacho sin costo» · «★★★★★ 4,9 · 1.240 reseñas» · «Más de 3.500 vendidos» · «Solo quedan 7 unidades» · «La oferta termina hoy» · «Absorbe 2 litros en 3 segundos» · «Hasta 12 horas de luz» · «seguro para bebés» · «Alivia el dolor de espalda» · «empaque de regalo» |
| Preço riscado | «Antes $209.900, hoy $139.900» passa quando o valor «antes» é outro degrau da escada · «-40%» no banner · «40% de descuento» e «2x1» em FAQ ou objeção (a regra 2 só olha as chamadas) |
| Formato de preço | «por 199.900 pesos» · «COP 199.900» · «199 mil» · «$199900» |
| Valor no lugar errado | «Dos sets por $110.450» (é o preço por unidade) · «ahorras $146.900» (é o preço de um) |
| Quantidade | «El set trae 9 recipientes» com rótulo de 7 · rótulo sem número com 2 unidades · oferta de 2 mais cara por unidade que a de 1 · oferta de 2 mais barata que a de 1 |
| `app.js` | rótulo fixo na barra · total do formulário sempre com o preço da oferta 1 · `pesos(99900)` · «2 a 5 días» · «garantía» |
| [CONFIRMAR] | marcador posto em `nome`, `objeciones[].q`, `faq[].q`, `vs_hoy.tit` ou `problema_corto` sai cru na tela do cliente (página, home, carrinho e formulário) e o build passa. Hoje nenhum campo desses tem marcador; o risco é a próxima edição |

**Correção em `build.py`** (`confere_coerencia`, l. 1634, e `confere_app_js`, l. 1698):
1. Falhar se o texto do cliente de qualquer rota contiver `[CONFIRMAR` ou «por confirmar».
2. Lista proibida única, aplicada à página inteira e ao `app.js`: `garant[ií]a` (com as duas exceções de B3), `\d+\s*d[ií]as`, `\d+\s*horas`, `mañana`, `sin costo`, `★`, `reseñas?`, `vendid[oa]s`, `quedan\s+(solo\s+)?\d`, `termina hoy`, `antes\s+\$`, `-?\d+\s*%`, `\dx\d`, `descuento`, `envoltura|empaque de regalo`, `beb[eé]s` fora de frase negativa, `alivia|dolor|terap` fora de frase negativa.
3. Preço: aceitar também `COP`, «pesos» e «mil» como gatilho; conferir que «ahorras $X» usa um valor de economia e que «cada un[oa] $X» usa um valor por unidade.
4. Escada: falhar se a oferta maior não for mais barata por unidade.
5. Aplicar as mesmas regras à home e às páginas de canto, que hoje não passam por `confere_coerencia`.
6. Coerência em tempo de execução: o build não enxerga barra fixa, carrinho e formulário. O script `scratchpad/rev4/coer.cjs` faz isso para os 35 produtos e as 77 ofertas e pode virar passo fixo depois do build.

### I5 · Carrinho: o botão «+» cobra duas vezes a oferta de 1 em vez da oferta de 2

Onde: `src/app.js` l. 430 a 432 e `precoLinha` (l. 383).
Evidência: potes no carrinho, um toque em «+»: «Un set · 7 recipientes · 2 · $293.800». A escada vende «Dos sets» por $220.900. A sugestão «Con Dos sets pagas $220.900» some justamente quando a quantidade passa de 1 (`l.n === 1`). O cliente paga $72.900 a mais do que a página mostrou.

**Correção.** Ao chegar a 2 (ou 3) na oferta de 1, trocar a linha pela oferta correspondente da escada, ou manter a sugestão visível com o valor da diferença. Acrescentar o caso ao teste de coerência.

### I6 · Luces solares: «haste» é português e aparece 4 vezes

Onde: `produtos.json` l. 6718 (`largo`), l. 6869 (banner), l. 6896 (passo «Entierra la haste…») e o título do detalhe «Haste fina y cabeza en globo».
**Correção.** «varilla delgada» ou «tallo flexible» e «cabeza en forma de globo»: «Kit de luces solares de varilla delgada y cabeza en forma de globo, para clavar en el jardín».

### I7 · Trapero não tem nenhum bloco de prova

Os passos («En un paso») estão só nas Notas e «Míralo en acción» não aparece em nenhuma das 35 páginas (não há vídeo). No trapero, depois do banner da solução vem direto a faixa do kit. Nos outros 34, a prova são os passos com foto, que começam entre 2.949 e 3.299 px a 390 px (4ª tela), depois da capa de ~1.800 px e dos dois banners.

**Correção.** Trapero: escrever 3 passos que não dependem de dado (moja, escurre, trapea) ou esconder o produto até ter a amostra. Geral: aceitar a posição atual; o ganho real vem do vídeo, que segue pendente.

## 4. Menor

**M1 · «cada uno» com substantivo feminino.** «Dos canecas · $88.450 cada uno», e o mesmo em tabla, repisa, escobilla, parrilla, pala, reja, banda e pedalera (cartões da escada, bloco de oferta, caixa de compra e «Cada uno» no formulário). `build.py` l. 936, 937, 941, 1106 e 1108; `app.js` l. 355 e 531. Usar «c/u», que o carrinho já usa.

**M2 · «Una unidad» embaixo de «Un par», «Un kit», «Un set», «Un pack».** `build.py` l. 1108. No quitapelos lê-se «UN PAR · Una unidad». Além disso o dado é desigual: em termo, pelafacil e cinturon «Un par» vale 2 unidades e mostra preço por peça; em quitapelos «Un par · 2 rodillos» vale 1. Trocar «Una unidad» por vazio ou pelo conteúdo do pacote, e padronizar `unidades`.

**M3 · Rótulo cortado.** Aspersor, oferta do topo a 390 px: «Tres aspersor…». Reduzir o rótulo curto para «Tres» ou permitir duas linhas em `.ot-of span`.

**M4 · Barra fixa aparece ou não no topo conforme a página anterior.** Na 1ª página aberta ela fica escondida no topo; nas seguintes aparece; com animação ligada, some ao voltar ao topo. O `IntersectionObserver` de `app.js` l. 366 guarda estado de quando a rota estava oculta. Decidir a regra (sugiro mostrar sempre no celular, menos quando o botão da caixa está na tela) e recalcular em `barraCompra()`.

**M5 · Formulário.**
- Campos com fonte de 13 px (`style.css` l. 723): o Safari do iPhone dá zoom ao focar campo menor que 16 px.
- «Ciudad o municipio» aceita uma letra só; pôr `minlength="3"`.
- A confirmação do carrinho mostra o total de 2 pacotes, mas não o valor de cada um.
- Depois de confirmar, o carrinho continua cheio.
- A gaveta não tem `role="dialog"` nem `aria-modal`.
- Campos com `autocomplete="off"`: no celular vale `name`, `tel`, `address-level1` e `street-address`.

**M6 · Blocos magros.** «Lo que recibes» com 1 item que repete o nome em 20 páginas; faixa de ícones com 1 item em reja e bolsa-viaje; «Lo que no» com 1 item em 11 páginas.

**M7 · Desktop 1440×900.** O botão «Pedir y pagar al recibir» fica abaixo da dobra em 8 produtos (cubos 930 px, panos 922, aspersor 967, solar 902, reja 902, quitapelos 970, bandas 947, gamepad 921). O preço fica dentro.

**M8 · Espanhol e digitação.**
- Rodapé: «Prévia de estudio» (português) → «Vista previa de estudio» (`build.py` l. 631).
- tapete l. 1573: «descartables» → «desechables».
- papel-cocina l. 2967: «Fríe tranquila» supõe mulher → «Fríe sin afán, la pared queda limpia»; l. 2922: «hornillos» → «fogones».
- protector-sofa l. 9417 e 9455: «Cubre el sofá de manchas» lê-se ao contrário → «Protege el sofá de manchas, pelos y accidentes».
- tabla l. 286: «closet» → «clóset» (a outra ocorrência já tem acento).
- «shampoo» (kit-viaje) e «champú» (repisa): escolher um.
- org-nevera l. 2646 «Sí se pueden limpiar» e escobilla l. 4496 «Sí está pensada con base» → «Sí, se pueden lavar…» e «Sí: viene con su base.»
- filtro, objeção «¿Se oxida?» → «Vacíalo y enjuágalo…» não responde à pergunta.
- soporte, FAQ: «Revisa la ficha técnica» remete a uma medida que a ficha não mostra.
- «x2» no nome do tapón e «×2» no pelador e no cinturón: padronizar.
- «baño chico», «los más chicos»: na Colômbia soa melhor «pequeño».

No mais, o espanhol está bom: tuteo constante, «forro», «plata», «arriendo», «mesón», «pegante», «patio de ropas», «tinto», «matera». Li as cerca de 940 linhas únicas com mais de 38 caracteres (títulos, respostas, banners, ñapas); as linhas curtas (rótulos, botões) só passaram pelas buscas automáticas. Nessa leitura não achei «¿» faltando nem acento faltando.

**M9 · Promessas pequenas nas ñapas.** reja l. 7032 «…a su zona en 5 días» é prazo de resultado → «paso a paso».

**M10 · Imagem × fornecedor (olhei as 26 fotos de `ref-drop`).** Além de B1 e do trapero:
- org-nevera: a foto do fornecedor mostra **uma** caixa; a nossa cena mostra a geladeira cheia e a oferta diz «Un set».
- escobilla: a foto do fornecedor não mostra a base; nome, oferta e FAQ dizem «con base».
- gamepad: a nossa imagem é fiel ao fornecedor (azul e vermelho). A pendência de semelhança com console de marca e de homologação continua igual à da revisão 3.

**M11 · Home.** «Luces solares que se prenden solas» (slide do pátio) depende de sensor não confirmado.

## 5. Resultado por item pedido

| # | Item | Resultado |
|---|---|---|
| 1 | Honestidade | Zero preço riscado, estrela, avaliação, depoimento, vendidos, contador, escassez, «envío gratis», prazo em dias, proveedor, bodega, Nintendo, Switch e embrulho nas 46 rotas, com todos os acordeões abertos. Zero [CONFIRMAR] ou «por confirmar» visível (924 trechos internos, todos escondidos). Falhas: B2, B3 e a frase dos cubos |
| 2 | Coerência da oferta | 35 produtos, 77 ofertas: topo, cartões da escada, faixa do kit, bloco de oferta, fecho, barra fixa, botões «Pedir», carrinho e os dois formulários batem em rótulo, preço, preço por unidade, economia e frase de envio. Zero divergência. Preços da home: 170, todos dentro das escadas (o único fora é o título «Hasta $120.000», e os 21 produtos do bloco custam até $119.900). Falhas: I5 e as lacunas de I4 |
| 3 | Dúvida principal | 22 de 22 com o 1º cartão na dúvida da SINTESE e sem medida não confirmada. 5 respondem adiando (I2) e 1 descreve o produto errado (B1) |
| 4 | Arquitetura | Ordem certa nas 35: capa → problema → solução → passos → faixa do kit → benefícios → detalhe → «¿Te sirve?» → objeções → oferta → pedido → comparativo → sí/no → FAQ → fecho → relacionados. Galeria abre com o produto no ambiente em 35 de 35. Oferta do topo termina entre 438 e 497 px, com preço e «Pagas al recibir» na 1ª tela, em 35 de 35. «Pagas al recibir»: 2 ou 3 vezes na página, mais 1 na barra fixa. Nenhuma página cresceu (medi antes e depois: os números da tabela da aplicação conferem). Sem rolagem lateral e sem imagem quebrada em 390, 680 e 1440. Home igual à anterior, em texto e altura. Falhas: I1, I7, M3, M4, M6 |
| 5 | Formulário | Departamento com 33 opções, entre celular e cidade, nos dois formulários. Vazio, celular inválido, sem departamento e nome só com espaços não passam, com a mensagem certa e foco no campo. «57» na frente do celular é retirado. A confirmação mostra «Medellín, Antioquia» e «Bogotá, Bogotá D.C.». HTML digitado sai escapado. Console sem erro nem aviso em 390 e 1280. Ajustes em M5 |
| 6 | Espanhol | Bom. Um erro sério (I6) e a lista de M8 |
| 7 | Juego magnético | Suspeita confirmada: B1 |

## 6. O que está bom e não deve ser mexido

- A oferta do topo: dois ou três botões com preço e a linha de pagamento, sem empurrar a foto para fora da 1ª tela.
- A leitura única de preço: tudo sai de `ofs`, e por isso as 77 ofertas batem.
- O formulário: resumo «Pides / Cada uno / Ahorras», a linha de envio e o total antes do botão.
- Os cartões de objeção que dizem não: bandas («No es un aparato médico»), reja («No es un equipo de seguridad para niños ni bebés»), bolsa («no te prometemos que entre en cabina»), soporte («con apoyacabezas integrado no sirve»).
- «Mide antes de pedir» dentro de «¿Te sirve?», com o desenho de cotas.
- As checagens de preço, rótulo, contagem e envio do build: o desenho é certo, falta alargar (I4).

## 7. Limites desta revisão

- Não vi a loja no navegador embutido nem em aparelho real; tudo foi Chrome headless.
- Não medi animação nem tempo de carregamento.
- As Notas ligadas não foram revisadas.
- A comparação com o fornecedor usou só a 1ª foto de cada um dos 26 produtos com referência; 9 produtos não têm foto em `ref-drop`.
- Não abri a Drop Latam nem o Adminer.

Scripts, textos extraídos e capturas: `/private/tmp/claude-501/s/868846715284/scratchpad/rev4/` (`coer.cjs`, `form.cjs`, `dump2.cjs`, `larg.cjs`, `vazio.cjs`, `conf.cjs`, `alt.cjs`, `mut.py`, pastas `txto/` e `shots/`).
