# Aplicação da síntese 4 no Lojão Todero (20/12/2026)

Fonte: `https://github.com/gasparellodev/todero-estudo/blob/main/3-pesquisa-adminer/garimpo-4/SINTESE.md` e as 22 fichas em `paginas/*/estrutura.md`. A mídia dos concorrentes serviu só de referência: nenhuma imagem, GIF, vídeo ou texto foi copiado. Tudo o que vem das fichas foi reescrito com palavras nossas.

Nada foi publicado: nem artefato, nem Shopify, nem gasplab-previews. Também não abri a Drop Latam nem o Adminer.

Cópias de antes da mudança ficam em `/private/tmp/claude-501/s/868846715284/scratchpad/`: `produtos.antes-sint4.json`, `build.antes-sint4.py`, `app.antes-sint4.js`, `style.antes-sint4.css` e `index.antes-sint4.html`.

As correções da revisão 3 continuam todas no lugar. Os scripts que fizeram as mudanças ficam em `/private/tmp/claude-501/s/868846715284/scratchpad/sint4/`:
- `ed_produtos.py`: produtos.json
- `ed_app.py`: app.js
- `novas_checagens.py`: checagens do build
- `mede.cjs`, `topo.cjs` e `form.cjs`: medição e teste

## O que mudou, item por item

### 1. Topo = produto no ambiente + oferta
- **Galeria.** Nos produtos do molde, a foto 1 agora é a cena de solução (o produto em uso no ambiente). Depois vêm o estúdio e o detalhe.
  - Motivo: 15 dos 22 concorrentes abrem com o produto no ambiente (aspersor, comedouro, cubos, estante, faixa, luzes, mop, pedal, portão, protetor, removedor, sapateira, suporte, papel e churrasqueira). Os 7 que abrem com estúdio ou kit são bolsa, fecha-vão, triângulos, potes, tampão, tábua e tapete.
  - As nossas 32 cenas `-solucion` mostram todas o produto em uso.
  - Tabla, cubos e soporte (os especiais) mantêm a galeria própria, que já abre no ambiente.
  - Card da home, carrinho e pedido continuam com a foto de estúdio.
- **Oferta no topo.** Novo bloco `oferta_topo`, logo abaixo da manchete do anúncio: a escada de ofertas em botões ("Un zapatero $139.900 / Dos zapateros $209.900") e a linha "Pagas al recibir · sin tarjeta, en efectivo en la puerta".
  - Medido a 390×844: em **35 de 35** produtos o bloco termina entre y=438 e y=497, dentro da 1ª tela.
  - Tocar num botão escolhe a oferta e desce até a caixa de compra.
  - No desktop (≥900 px) o bloco fica escondido, porque a caixa de compra já aparece ao lado da galeria.
- **Barra fixa.** Agora mostra "Un zapatero · Pagas al recibir" abaixo do preço.

### 2. Prova cedo
- Nova ordem da página: capa → problema → solução → passos com foto (ou o bloco especial) → «Míralo en acción» (só aparece com vídeo real) → faixa do kit → benefícios → números → detalhe → «¿Te sirve?» → objeções → oferta → «Así va tu pedido» → «Contra lo que haces hoy» → sí/no → fotos de clientes (só Notas) → FAQ → fecho → relacionados.
- **Altura.** Nenhuma página cresceu; as 35 ficaram mais curtas (tabela abaixo). Para isso:
  - a faixa da ñapa virou uma linha dentro do bloco de oferta;
  - a ficha técnica fica fechada no celular;
  - as objeções 2 a 4 abrem ao tocar (a 1ª, que responde a dúvida nº 1, fica aberta);
  - saíram subtítulos repetidos (por exemplo, "Sin tarjeta y sin pagar nada antes" aparecia duas vezes em «Así va tu pedido»).

### 3. «¿Te sirve?» antes da oferta
- Uma seção só junta:
  - «Mide antes de pedir», nos produtos de encaixe;
  - «Lo que recibes»;
  - a ficha técnica (material, superfície, montagem, limpeza);
  - a linha de envio: "Envío por transportadora. El plazo depende de tu ciudad: te lo confirmamos por WhatsApp antes de despachar."
- Ela entra antes das objeções e da oferta 1/2/3.
- As seções separadas «Mide antes de pedir» e «Lo que recibes» deixaram de existir.

### 4. Checagens novas no `build.py` (o build FALHA)
O build agora confere as 35 páginas e para no fim com a lista inteira de erros (`ERROS_BUILD`).

- **Preço e quantidade** (`confere_coerencia`):
  - Todo valor "$" visível na página (capa, oferta do topo, faixas, chamadas, oferta, botões, objeções) tem de estar na escada do produto: preço, preço por unidade ou economia.
  - Chamadas com promoção que a escada não tem quebram o build: "2x1", "lleva 2", "gratis", "% off".
  - O número no começo do rótulo tem de bater com a quantidade da oferta.
  - Contagens internas ("3 rodillos" → "6 rodillos") precisam crescer na mesma proporção.
- **Barra fixa, carrinho e formulário** (`confere_app_js`): o build também para se o `app.js` tiver preço escrito à mão ou envio fora do padrão. Esses três lugares leem os preços de `dados.produtos[].ofs` e o envio de `dados.envio`.
- **Outro produto ou categoria em FAQ ou objeção.** Cada produto tem termos próprios: zapatero, trapero, parrilla, panel solar, gamepad e assim por diante. Cada canto tem palavras próprias:
  - mascotas: perro, gato, mascota;
  - carro: carro, vehículo, conductor;
  - entreno: músculos, flexiones, bajar de peso.

  Se a pergunta ou a resposta usar um desses termos e ele não estiver no vocabulário do próprio produto, o build para.
- **Envio.** Toda menção visível a "envío" tem de começar com "Envío por transportadora" (constante `ENVIO_CLIENTE`). Também quebram o build:
  - "gratis", "express"/"prioritario", "N a N días", "días hábiles" e "24 horas";
  - proveedor, bodega, Nintendo, Switch e Joy-Con no texto do cliente.
- **Teste por mutação.** Coloquei de propósito "$199.900" nos potes, "¡2x1!" nas luzes, "Envío gratis en 2 a 5 días" no zapatero, "comida del perro" nos potes, "Tres juegos" no kit de 2 e "5 rodillos" no quitapelos. Cada um parou o build com a mensagem certa, e o arquivo foi restaurado em seguida.
- **O que a checagem já pegou.** Nas primeiras rodadas ela mesma barrou "lavaplatos" (era termo do filtro) na FAQ do pelador e "ventosa" na do comedouro. Os termos foram ajustados para não dar falso alarme. Depois barrou o meu subtítulo "Medidas, caja y envío", que foi reescrito.

### 5. Formulário de contra-entrega
- **Campo Departamento.** É uma lista com os 32 departamentos + Bogotá D.C. e entra entre o celular e a cidade. Ele passa pela mesma validação no pedido do produto e no pedido do carrinho, com a mensagem "Elige tu departamento."
- **Resumo do pedido do produto:**
  - Pides (o rótulo da oferta);
  - Cada uno e Ahorras, quando é kit;
  - a linha de envio;
  - "Pagas al recibir" com o total.
- **Carrinho.** Resumo por pacote, linha de envio e total.
- **Confirmação.** Lista o pedido, o total, o nome, o celular, a direção e "Ciudad y departamento".
- **Teste headless** (`form.cjs`):
  - sem departamento, nem o pedido do produto nem o do carrinho confirma, e o campo fica marcado;
  - com Antioquia ou Bogotá D.C., a confirmação mostra "Medellín, Antioquia".
  - o console não mostrou erro.

### 6. Dúvida nº 1 por produto
O 1º cartão de `objeciones` agora responde a dúvida principal da ficha correspondente. Quando a resposta depende de medir a amostra, o cliente lê "te confirmamos por WhatsApp antes de despachar", e o detalhe fica em [CONFIRMAR], que só aparece com Notas. Os cartões antigos que essa resposta absorveu saíram, e nenhum produto ficou com mais de 4.

- **Reja:** "¿Sirve para mi puerta y frena a mi perro?". Avisa que não serve para cão que pula ou empurra. O cartão "no, solo mascotas" da FAQ continua; nenhuma promessa para bebê.
- **Bandas:** "No es un aparato médico ni de terapia… consulta antes a un profesional". Nenhuma promessa clínica.
- **Luces solares:**
  - 1º cartão: "¿Necesitan sol directo y cuántas trae cada kit?";
  - a lista "lo que no" diz "Necesitan sol directo";
  - a escada é "Un kit / Dos kits" em todo lugar;
  - o número de luzes por kit vai por WhatsApp e fica [CONFIRMAR].
- **Outros ajustes:**
  - bandas: "¿Viene una o varias?" passou a dizer "una, dos o tres bandas", igual à escada;
  - rótulos genéricos "2 unidades" viraram "Dos bolsos", "Dos pedaleras" e "Dos protectores".

### 7. Jogos para presente (cubos, juego magnético, gamepad)
- **Rótulos.** O kit de 2 diz "uno para regalar": o juego magnético passou de "2 unidades" para "Dos juegos · uno para regalar"; cubos e gamepad já tinham esse rótulo.
- **Campo novo `regalo`.** Põe "Uno es para regalar." na faixa do kit, antes de "Ahorras…".
- **Cubos.** Ganhou o cartão "¿Sirve para regalar?", que fala da caixa metálica com tudo dentro e de "{c2} cada uno".
- **Embrulho.** Nenhum texto promete embrulho de presente. Embrulho ou cartão continua como pendência para o dono, só nas Notas.

### 8. Roteiro de prova (`guion_prueba`)
- Os 35 produtos têm `{estrutura, ideia, tomadas[3-4]}` em português. O campo está documentado em `_campos`.
- Ele aparece com Notas ligado em «Míralo en acción», no lugar do aviso "falta vídeo real", junto com o nome do arquivo esperado (`lojao/video/<id>-accion.mp4`).
- Estruturas usadas:
  - resultado → instalação → ajuste: suporte, repisa, reja;
  - dificuldade → encaixe → teste: tampão, potes, roscador, relleno, gamepad etc.;
  - resultado no ambiente → mecanismo → volta ao resultado: solar, sapatero, aspersor, protetor, tendedero.
- Cada roteiro tem uma ideia só e o 1º quadro já mostra o produto no contexto. Onde o teste depende da amostra, o roteiro avisa "gravar só se a amostra fizer". Para as luzes ele pede mesmas condições de luz, sem comparar dia nublado com dia de sol.

## O que NÃO apliquei e por quê
- **Enriquecer `medir`, `vs_hoy` e `pasos_fotos` com as fichas.** Fiz só nas objeções (item 6). Medidas, capacidades e faixas que as fichas citam vêm do anúncio do concorrente, não da nossa amostra: entraram apenas como [CONFIRMAR] nas Notas ("o anúncio diz 34 a 40 mm", "4,7 a 11 polegadas", "60 cm x 2 m", "balde + 3 refis"). Passos e tabelas novos sem a amostra seriam promessa sem medida.
- **Garantia, avaliações, contador de vendidos, preço riscado e contagem regressiva.** Muitas fichas mostram esses elementos, e nenhum entrou (regras de honestidade).
- **"Envío gratis" e prazo em dias.** Não entraram, porque não existe regra escrita da transportadora. Agora o build barra os dois.
- **Vídeo.** Não existe MP4 real em `lojao/video/`, então o bloco continua só nas Notas, com o roteiro.
- **Oferta do topo no desktop.** Não entrou, porque a caixa de compra já aparece na 1ª tela do desktop.
- **Gamepad, «Así va tu pedido» no desktop.** A 1280 px ele aparece abaixo da 1ª tela. Não mexi, porque o pedido era o celular.

## Mapa id ↔ ficha (garimpo 4)

| id | ficha | | id | ficha |
|---|---|---|---|---|
| tabla | tabua-de-flexoes | | aspersor | aspersor-360 |
| cubos | cubos-das-emocoes | | reja-mascotas | portao-de-tela-pet |
| soporte | suporte-tablet-carro | | quitapelos | removedor-de-pelos (concorrente é luva; o nosso é rolo) |
| sapatero | sapateira | | comedero | comedouro-elevado |
| trapero | mop-360 | | relleno-asiento | fecha-vao-dos-bancos |
| potes | potes-hermeticos | | bolsa-viaje | bolsa-viagem |
| papel-cocina | papel-aluminio | | bandas | faixa-elastica |
| filtro-lavaplatos | tampao-filtro-pia | | pedalera | pedal-exercitador |
| repisa-ducha | estante-com-ventosas | | juego-magnetico | jogo-triangulos (SKU diferente) |
| tapete-bano | tapete-absorvente | | protector-sofa | protetor-sofa |
| parrilla | churrasqueira | | solar | luzes-solares |
| gamepad | garimpo-4/Gamepad-X/ficha.md | | | |

Produtos sem ficha: termo, pelafacil, tapete (pet), roscador, caneca, cinturon, org-nevera, escobilla, panos, tendedero, pala e kit-viaje. Eles ganharam só o roteiro de prova e as mudanças de molde.

## Altura da página de produto a 390 px (seção da PDP, Chrome headless)

| id | antes | depois | dif. |
|---|---|---|---|
| tabla | 12340 | 12180 | -160 |
| cubos | 13029 | 12839 | -190 |
| soporte | 11657 | 11253 | -404 |
| termo | 8695 | 8538 | -157 |
| pelafacil | 8659 | 8502 | -157 |
| tapete | 9377 | 9210 | -167 |
| roscador | 10346 | 9881 | -465 |
| caneca | 8819 | 8746 | -73 |
| cinturon | 9757 | 9548 | -209 |
| org-nevera | 10024 | 9611 | -413 |
| papel-cocina | 9989 | 9650 | -339 |
| potes | 9426 | 9358 | -68 |
| filtro-lavaplatos | 10073 | 9868 | -205 |
| repisa-ducha | 9915 | 9491 | -424 |
| tapete-bano | 9619 | 9503 | -116 |
| escobilla | 8739 | 8666 | -73 |
| sapatero | 10065 | 9752 | -313 |
| trapero | 8739 | 8669 | -70 |
| panos | 8932 | 8755 | -177 |
| tendedero | 9824 | 9612 | -212 |
| parrilla | 8913 | 8844 | -69 |
| aspersor | 9395 | 9374 | -21 |
| pala | 8411 | 8321 | -90 |
| solar | 9221 | 9194 | -27 |
| reja-mascotas | 10173 | 9879 | -294 |
| quitapelos | 9460 | 9411 | -49 |
| comedero | 9565 | 9182 | -383 |
| bolsa-viaje | 8945 | 8876 | -69 |
| kit-viaje | 9445 | 9330 | -115 |
| relleno-asiento | 9473 | 9269 | -204 |
| bandas | 8825 | 8652 | -173 |
| pedalera | 8958 | 8784 | -174 |
| protector-sofa | 9656 | 9511 | -145 |
| juego-magnetico | 9120 | 9115 | -5 |
| gamepad | 10756 | 10373 | -383 |

O console ficou sem erro nem aviso nas 35 páginas a 390 px e em sapatero e gamepad a 1280 px. O `checa.py` não acha nada novo no texto do cliente: os 6 avisos que restam são os mesmos de antes e estão no texto de notas do início.

## Lista nova de [CONFIRMAR] (só nas Notas)
- **tabla:** conteúdo do lote (tábua, 2 mangos, 2 bandas, almofadas) e mapa de cores impresso.
- **cubos:** jogadores por jogo e idade indicada.
- **soporte:** faixa da garra e distância entre hastes (o anúncio fala de 4,7 a 11 pol.).
- **sapatero:** pares por nível e medidas montado.
- **trapero:** balde, espremedor e número de refis.
- **potes:** capacidades e vedação (teste com líquido, de cabeça para baixo).
- **papel-cocina:** medida do rolo, limite térmico e se sai sem resíduo.
- **filtro-lavaplatos:** diâmetro aceito, adaptador e espaço abaixo do ralo.
- **repisa-ducha:** superfícies testadas e peso máximo.
- **tapete-bano:** absorção (água e tempo medidos), secagem e base antiderrapante.
- **parrilla:** medidas, tempo de montagem e o que vem junto.
- **aspersor:** tipo de conexão, pressão mínima e alcance.
- **reja-mascotas:** largura 110 cm, altura 73 cm e porte máximo do cão.
- **quitapelos:** tecidos testados e formato (rolo ou luva).
- **comedero:** altura, capacidade por prato e pratos removíveis.
- **relleno-asiento:** medidas e teste com o banco corrido e o cinto.
- **bolsa-viaje:** medidas fechado e expandido.
- **bandas:** nível de resistência.
- **pedalera:** estabilidade, resistência, painel e se vem montada.
- **protector-sofa:** medidas em cm e o que vem em cada opção.
- **solar:** número de luzes por kit e horas de luz.
- **gamepad:** comprimento máximo do celular e jogos testados.
- **juego-magnetico:** número de peças e a regra do modelo real.
- **Presentes (cubos, juego, gamepad):** se existe embrulho ou cartão de presente.

## Decisões do dono
1. **Juego magnético.** O texto diz "Ajedrez magnético", mas a cena mostra um jogo de pedras magnéticas e a pesquisa ligou o produto a um jogo de triângulos. É preciso confirmar qual é o produto antes de ir ao ar. Até lá, as respostas ficaram neutras ("tablero y piezas magnéticas").
2. **Luces solares.** Falta saber quantas luzes vêm em cada kit.
3. **Gamepad.** O visual parecido com console de marca e a homologação continuam pendentes, como já estava na revisão 3.
4. **Embrulho de presente.** Oferecer ou não. Hoje nenhum texto promete.

## Correções da revisão 4 (20/12, `docs/REVISAO-LOJAO-4.md`)

Antes de mexer, salvei cópias em `/private/tmp/claude-501/s/868846715284/scratchpad/`: `produtos.antes-rev4.json`, `build.antes-rev4.py`, `app.antes-rev4.js`, `style.antes-rev4.css` e `index.antes-rev4.html`.

Os scripts das mudanças ficam em `/private/tmp/claude-501/s/868846715284/scratchpad/sint4/`:
- `ed_rev4.py`: produtos.json;
- `ed_build_rev4.py`: build.py;
- `ed_app_rev4.py`: app.js;
- `mut4/`: testes de mutação.

Nada foi publicado.

### Bloqueios

**B1 · Juego magnético.** Agora se chama «Juego de piedras magnéticas». Conferi a foto do fornecedor (`arte/lojao/ref-drop/2200604.jpg`) e as 5 cenas `n-juego-magnetico-*`: todas mostram o produto certo, nenhuma mostra xadrez.
- **Busca:** «ajedrez magnético» ficou só no `kw`.
- **Texto reescrito:** a página inteira descreve a mecânica real: cada jogador recebe as pedras, põe uma por turno; se grudam, quem jogou leva; ganha quem ficar sem pedras primeiro. Isso vale para nome, largo, solução, gancho, faixa, sí/no, ficha, FAQ, banner, benefícios, passos, detalhe, o que vem na caixa, objeções e comparativo (agora «vs. otra noche de pantallas»).
- **Saíram:** «Para viaje», «casilla», «no se mueven» e a ñapa de xadrez. A nova ñapa é «reglas del juego en 1 página».
- **Aviso visível:** «Trae piezas pequeñas e imanes: mantener fuera del alcance de niños pequeños.» Aparece em «Lo que no», na 2ª objeção e na FAQ.
- **Nas Notas ([CONFIRMAR]):** idade mínima, número de pedras, se a corda e a roleta vêm no kit, e o aviso de que a roleta do fornecedor tem textos em inglês.

**B2 · Alegações sem medida.** Saíram do texto do cliente:
- **Tapete-baño:** «absorbe», «antideslizante» e «pisa seco». O nome virou «Tapete para la salida de la ducha».
- **Pedalera:** «base antideslizante».
- **Kit de viaje:** «sin derrames».
- **Potes:** a faixa e o passo de etiquetas.
- **Tabla:** «2 bandas» e «almohadillas» saíram do `largo`, da FAQ e da lista de peças. Também saiu «cabe detrás de la puerta».
- **Reja:** «110 cm» na FAQ.
- **Cubos:** «docentes, psicólogos y terapeutas lo usan» virou «En el aula o en consulta, puede servir para…».
- **Menores:**
  - cinturón: «que pite en el aeropuerto»;
  - filtro e papel: «se limpia/vacía en segundos»;
  - filtro: «¿Se oxida?» agora responde a pergunta.

**B3 · «garantía».** O rodapé, a nota de «Cómo se paga» e o título da home passaram a dizer «Cambios», sem prazo. «garantía» entrou na lista de palavras proibidas do build.

### Importantes

**I1 · «¿Te sirve?» nunca some.**
- Com 0 ou 1 item confirmado, «Lo que recibes» vira uma linha só. Se não há item confirmado, a linha usa o que o rótulo da oferta 1 já diz.
- A frase de envio sempre aparece.
- A «Ficha técnica» com menos de 3 linhas visíveis vai para as Notas.

**I2 · Respostas que só adiavam.** Agora respondem com o que a foto mostra:
- **Trapero:** vem com balde e escorredor giratório. A foto do fornecedor 2231110 mostra; a quantidade de mopas fica em [CONFIRMAR].
- **Potes:** tampa de alavanca, para secos, sem prometer vedação.
- **Parrilla:** «Con carbón. No es de gas.»
- **Comedero:** pratos de aço que saem da base.
- **Pedalera:** botão de resistência e tela pequena, com [CONFIRMAR] de que o lote é o da foto.

Regra nova no build: um cartão ou pergunta cuja resposta visível é só «Te confirmamos…/Te decimos…/Depende…» (menos de 90 caracteres) vai para as Notas. Também sumiu todo «con la muestra» do texto do cliente; o build agora barra essa expressão.

**I3 · «¿Cuándo pago y cuánto demora?»** As 33 respostas viraram «Pagas cuando lo recibes, en la puerta. El plazo depende de tu ciudad: te lo confirmamos por WhatsApp antes de despachar.» A pendência do prazo foi para as notas de cada produto. A seção «Preguntas» com menos de 2 perguntas visíveis vai para as Notas.

**I4 · Regras novas do build** (`confere_proibidas`, `valores_pesos`, `confere_rota`, `confere_app_js`):
- **Palavras e promessas proibidas.** Uma lista única vale para as 35 páginas, a home, os 9 cantos e o texto do `app.js`:
  - garantía, prazo em dias ou horas, «llega mañana», «sin costo», grátis;
  - estrelas, reseñas, vendidos, «quedan N», «termina hoy»;
  - «antes $», %, NxN, descuento, embrulho;
  - proveedor, bodega, Nintendo, Switch;
  - «la muestra», [CONFIRMAR] ou «por confirmar» visível;
  - número de desempenho («absorbe 2 litros», «hasta 12 horas»);
  - bebê e promessa terapêutica fora de frase negativa.
- **Preço.** Aceita «$», «COP», «pesos» e «mil», e tudo tem de estar na escada. «ahorras $X» tem de usar uma economia. «$X c/u» e «Dos sets por $X» têm de usar o valor daquela oferta.
- **Escada.** Cada degrau custa mais no total, menos por pacote e soma um pacote.
- **Rótulos e contagens.** Rótulo de 2+ tem de dizer quantos. Uma contagem do rótulo («7 recipientes») vale para a página toda.
- **Tempo de execução.** Vem de `lojao/confere_runtime.cjs`, adaptado do `coer.cjs` da revisão. Confere barra fixa, caixa, botões, carrinho com o «+», os dois formulários e o console, nos 35 produtos e 77 ofertas. Roda com `python3 build.py --completo` e leva uns 3 min; `IDS=potes,solar` limita os produtos. O build simples continua rápido.
- **Mutações.** Testei numa cópia, em `scratchpad/sint4/mut4/`: as 50 mutações da revisão mais 8 novas. Todas param o build; as 3 de `app.js` (barra com rótulo fixo, total do formulário preso à oferta 1, «+» cobrando 2× a oferta de 1) param no `--completo`. O controle sem mutação passa.

**I5 · Carrinho.**
- O «+» sobe um degrau da escada: «Un set» + 1 vira «Dos sets» por $220.900, não $293.800. Depois do último degrau, soma outra oferta igual.
- O «−» desce um degrau.
- A sugestão do degrau seguinte não some mais.
- Adicionar de novo o mesmo produto também sobe o degrau.

**I6 · Solar.** «haste» virou «varilla delgada» e «cabeza en forma de globo», nos 4 lugares.

**I7 · Trapero.** Ganhou 3 passos visíveis com foto: moja, escurre na canasta, trapea.

### Menores
- **M1:** «c/u» no lugar de «cada uno». No formulário ficou «Precio c/u».
- **M2:** «Una unidad» saiu. No lugar aparece o conteúdo do pacote, por exemplo «7 recipientes». No quitapelos, «Un par» agora vale 2 unidades, como em termo, pelador e cinturón.
- **M3:** o rótulo da oferta do topo quebra linha em vez de cortar.
- **M4:** no celular, a barra fixa aparece sempre, menos quando o botão da caixa de compra está na tela. A conta é feita na hora, então a barra não depende mais da página anterior.
- **M5:** o formulário ganhou:
  - campos com fonte de 16 px;
  - mínimo de 3 letras na cidade;
  - `autocomplete` de nome, telefone, departamento, cidade e endereço;
  - `role="dialog"` e `aria-modal` nas duas gavetas.

  A confirmação do carrinho mostra o valor de cada linha e de cada pacote, e o carrinho esvazia depois de confirmar.
- **M6:**
  - faixa de ícones com 1 item vai para as Notas;
  - «Lo que no» com 1 item vira uma linha;
  - «Lo que recibes» com 1 item vira uma linha.
- **M7:** a 1440×900, o botão «Pedir y pagar al recibir» cabe na 1ª tela nos 35 produtos, mesmo com a barra de estudo da prévia. Para isso, no desktop:
  - o nome e a manchete ficaram menores;
  - os cartões da escada ficaram mais baixos;
  - o gancho da caixa de compra some (ele repete a manchete).
- **M8:**
  - «Vista previa de estudio»;
  - desechables;
  - «Fríe sin afán»;
  - fogones;
  - «Protege el sofá de manchas»;
  - clóset;
  - champú em todo o kit de viaje;
  - «Sí, se lavan…»;
  - «¿Se oxida?» respondida;
  - FAQ do soporte sem «Revisa la ficha»;
  - «×2» no filtro;
  - «pequeño» no lugar de «chico».
- **M9:** a ñapa da reja ficou «paso a paso», sem «5 días».
- **M10:**
  - **Escobilla:** a foto do fornecedor não mostra base. «Con base» saiu do texto do cliente e foi para [CONFIRMAR].
  - **Org-nevera:** o fornecedor mostra UMA caixa e a oferta diz «Un set». Ficou como pendência para o dono.
  - **Quitapelos:** a foto do fornecedor e a nossa cena mostram um removedor em forma de bola, mas o rótulo diz «2 rodillos». Pendência para o dono.
- **M11:** o slide do pátio passou a dizer «Luces solares que cargan con el sol».

### Alturas a 390 px (depois da síntese 4 → depois da revisão 4)

| id | síntese 4 | revisão 4 |
|---|---|---|
| sapatero | 9752 | 9604 |
| gamepad | 10373 | 10271 |
| potes | 9358 | 9184 |
| solar | 9194 | 9152 |
| tapete-bano | 9503 | 9383 |
| juego-magnetico | 9115 | 9019 |

Mais conferências:
- **1ª tela a 390×844:** a escada e «Pagas al recibir» aparecem nos 35 produtos.
- **Formulário:** sem departamento não confirma, nem no produto nem no carrinho.
- **Console:** sem erro a 390 e a 1440.
- **`build.py --completo`:** «problemas: nenhum».

### Pendências novas para o dono
1. **Juego:** número de pedras, idade mínima e se a corda e a roleta vêm no kit. A roleta tem textos em inglês: não mostrar, ou avisar.
2. **Trapero:** quantas mopas vêm e se o lote é o da foto 2231110.
3. **Solar:** quantas luzes por kit. É pré-requisito para mandar tráfego.
4. **Org-nevera:** quantas caixas vêm (o fornecedor mostra uma).
5. **Escobilla:** se vem base (o fornecedor não mostra).
6. **Quitapelos:** a foto é de uma bola, o rótulo fala de «2 rodillos».
7. **Tabla:** se o lote traz as bandas e as almofadas.
8. **Prazo de entrega por cidade e política de «Cambios»:** precisam de regra escrita antes de publicar.

## Dados da Drop Latam (20/12)

Backup antes: scratchpad `*.antes-drop.*`. Script: `scratchpad/sint4/ed_drop.py`.

- **juego-magnetico**: sem mudança para o cliente; Notas registram que a ficha confirma a regra e não traz nº de pedras, idade, corda e roleta.
- **solar**: 1 oferta = 1 estaca com 6 luzes, ~70 cm, painel próprio, branco quente. Escada «Una estaca · 6 luces» 134.900 / «Dos estacas · 12 luces» 202.900. Horas de carga e de luz, IP65 e acendimento automático ficam só nas Notas, como alegação do fornecedor.
- **trapero**: balde de 10 L com centrífuga, cabo metálico em 3 partes, 1 cabeça de microfibra, verde. Saíram as mopas e os repuestos extras do texto do cliente.
- **org-nevera**: é 1 caixa de 32 × 15 × 10 cm. Escada 1/2/3 organizadores: 111.900 / 167.900 / 223.900. Margem conservadora: 20.400 / 40.860 / 61.320. Com 4 unidades, o build quebraria a regra de subir um degrau por vez.
- **quitapelos**: bola com núcleo adesivo lavável. Rótulos «2/4/6 bolas»; preços mantidos.
- **tabla**: inclui 1 tábua e 2 asas antideslizantes; 59,5 × 18,3 × 2 cm, 1,1 kg, ABS. Saíram as bandas e as almofadas das peças, da rotina («Con pausa») e do FAQ. A bolsa vai como [CONFIRMAR] nas Notas.
- **Cambios** (home): regra de 10 dias do fornecedor. O build ganhou uma exceção única à regra de prazo em dias: «10 días siguientes a recibirlo».
- **Build**: `--completo`: problemas: nenhum, console limpo. Topo a 390 px: 0 fora do 1º viewport.
