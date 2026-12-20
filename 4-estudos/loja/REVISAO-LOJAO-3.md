# Revisão 3 do lojão · prévia de 20/12/2026 (35 produtos, molde dos concorrentes)

Revisor-chefe. Olhei no navegador embutido, em aba própria, em 390x844, 680x900 e 1440x900, com as Notas desligadas. Páginas lidas até o fim: `#p-gamepad`, `#p-sapatero`, `#p-reja-mascotas`, `#p-potes`, `#p-cubos`, `#p-tabla`, `#p-repisa-ducha` e `#p-tapete-bano`. As checagens de texto (CONFIRMAR, frase quebrada, marca, estrela, preço riscado) rodaram por script nas 35 páginas. Não editei a loja.

Régua: `ARQUITETURA-CONCORRENTES.md` (esqueleto, seções 4 e 5), `REVISAO-LOJAO-2.md`, regras de honestidade e a memória de acabamento.

## 1. Veredito

**Ainda não vai ao Vinícius. Falta uma rodada curta, de conteúdo do bloco de vídeo e de corte de repetição. A arquitetura está certa e a honestidade está limpa.**

O que ele pediu em estrutura está na página: manchete do anúncio no topo, primeira dobra com escada e os 3 passos do pagamento colados no botão, banner do problema, banner da solução, «Míralo en acción», passos com foto, «Mide antes de pedir», cartões de objeção, bloco de oferta, «Así va tu pedido», «Contra lo que haces hoy» por produto, sí/no, perguntas, fecho e 6 botões de pedir. O B1 da revisão 2 fechou: nenhuma página mostra `[CONFIRMAR]`, «por confirmar» ou frase quebrada.

O que segura é justamente a parte que ele pediu pelo nome: o vídeo. Não há nenhum `<video>` nas 35 páginas. O espaço de vídeo mostra três fotos que a página já usa, duas delas iguais, com botão de play. Para quem pediu "veja se tem vídeo demonstrando o produto e adiciona", isso se lê como "não tem vídeo e a página se repete" (B1 abaixo). Com o B1 e os importantes I1 a I4 aplicados, pode ir, com o aviso escrito de que vídeo real segue pendente.

Limite desta revisão: não medi tempo de animação quadro a quadro, não conferi as fotos do fornecedor (I6 da revisão 2) e não reavaliei a home.

## 2. Revisão 2: o que fechou

| Item | Estado | Observação |
|---|---|---|
| B1 texto quebrado e dado não confirmado | fechado | Script nas 35 páginas: zero `[CONF`, zero «por confirmar» visível, zero `: .` solto, zero número com unidade ao lado de selo escondido. |
| I1 «anunciante / anuncio / bodega» | parcial | «anunciante» e «anuncio» saíram. Sobra «bodega» em `termo` e `trapero` e entrou «El proveedor dice» no `gamepad`. Ver I3. |
| I2 mesma imagem repetida | piorou | A cena `-solucion` aparece em 11 a 12 `<img>` visíveis por página. Ver B1 e I1. |
| I3 Herramientas com 1 produto | fechado | O canto tem 3 produtos. |
| I4 carrinho em beco e formulário vazio | fechado | «Continuar» abre resumo por pacote, total e campos ativos; `required` nos 4 campos; celular com `3[0-9]{9}` e a mensagem «Escribe tu celular de 10 dígitos.»; confirmar em branco não passa. |
| I5 Notas com número velho | parcial | «Hasta $120.000» e o carrossel agora saem por conta. `build.py` linha 1635 ainda traz «envio grátis» no texto das Notas: conferir. |
| I6 21 produtos «parecido» | não reavaliado | Não é de código. |
| I7 nenhum vídeo | parcial | O espaço existe nos dois lugares; o arquivo não. Ver B1. |
| I8 «Pagas al recibir» duas vezes na faixa | fechado | Zero páginas com o item repetido. |

## 3. Problemas priorizados

Arquivos: `lojao/produtos.json`, `lojao/build.py`, `lojao/src/app.js`, `lojao/src/style.css`.

### Bloqueia

**B1 · «Míralo en acción» não mostra ação: são três fotos já vistas, duas iguais, com botão de play.**
Onde: `section.accion` de todas as páginas (`accion()` em `build.py` linha 1198; campo `videos.accion.escenas` em `produtos.json`) e, logo abaixo, «En 3 pasos» (`pasos_fotos`).
O que acontece, medido nas 8 páginas:
- `videos.accion.escenas` é sempre `solucion, detalle, solucion`: a cena 1 e a cena 3 são a mesma foto com zoom diferente.
- `pasos_fotos` usa as mesmas três, na mesma ordem (`solucion, detalle, solucion`). O cliente vê a mesma sequência duas vezes seguidas, em 2.300 px de celular.
- No `gamepad`, as legendas 1 e 3 da lista são idênticas: «Tu celular, ahora consola de mano.» As outras páginas têm legenda diferente na 3, mas a foto é a mesma.
- O espaço tem botão de play, barras de progresso de story e o título «Míralo en acción». O `aria-label` diz com honestidade «Secuencia de fotos», mas a tela promete vídeo. Não parece quebrado; parece pobre, e promete o que não entrega.
- O mesmo componente abre a galeria. Contando os dois, a cena `-solucion` entra em 11 a 12 imagens visíveis por página (galeria, banner da solução, ação, passos, fecho).
Conserto, por ordem de preferência:
1. Vídeo de verdade onde der. O fornecedor não tem; então gerar um clipe 9:16 de 6 a 10 s por produto a partir das nossas cenas (image-to-video no Higgsfield) para os 6 que vão para anúncio primeiro, começando pelo gamepad, e gravar em `lojao/video/<id>-accion.mp4`. O `build.py` já troca sozinho o espaço pelo `<video muted playsinline loop poster>`. Marcar na tela «Video de ambientación», igual às fotos. Vídeo de concorrente continua fora.
2. Onde não houver arquivo, o bloco deixa de se vender como vídeo: tirar o botão de play e as barras, trocar o kicker «Míralo en acción» por «Así se ve» e mostrar as três cenas como tira de fotos que o cliente arrasta. Ou esconder o bloco inteiro (regra já escrita em 5.5 da arquitetura: "sem o arquivo, o bloco não aparece") e deixar só o da galeria.
3. Em qualquer caso, três cenas diferentes: `escenas` do bloco de ação nunca repete imagem; gerar uma cena `n-<slug>-uso` (mão usando, de perto) para a terceira. `pasos_fotos` não pode repetir as cenas do bloco de ação: usar recortes próprios ou tirar a foto dos passos enquanto não houver foto do passo.
4. `build.py`: no fim, falhar o build se `len(set(escenas)) < len(escenas)` ou se duas legendas de `ac-lin` forem iguais.
Aceite: nenhuma página com a mesma imagem duas vezes dentro do mesmo bloco; nenhum botão de play sem `<video>`; `gamepad` com três linhas diferentes.

### Importante

**I1 · A primeira imagem que o cliente vê na página é a cena do problema, sem o produto.**
Onde: `.gal-sl.gal-vid` (primeiro slide da galeria) em todas as páginas; `videos.galeria.escenas[0]` é sempre `-antes`.
O que acontece: no celular, ao abrir `#p-gamepad`, a tela mostra o rapaz irritado com o celular; o controle só aparece 2,5 s depois ou no segundo slide. A arquitetura (5.4) pede 1ª estúdio, 2ª cena, 3ª vídeo.
Conserto: em `build.py`, a ordem da galeria vira `estudio, sequência, solucion, detalle`; ou a sequência começa pela `solucion` e a cena `-antes` fica só no banner do problema. A miniatura da sequência mantém o ícone de play só quando houver vídeo.

**I2 · Página comprida demais no celular e «pagas al recibir» dito oito vezes.**
Onde: todas. Altura em 390 px: `gamepad` 15.421, `sapatero` 13.893, `reja-mascotas` 13.892, `potes` 13.977, `repisa-ducha` 14.477, `tapete-bano` 14.198, `tabla` 16.044, `cubos` 16.808 (16 a 20 telas). Em 1440 px o gamepad tem 9.928.
O que pesa: `accion` 1.091, passos 1.199, `vs-sec` 1.272, `cod-pdp` 949, relacionados 1.082. O pagamento contra entrega aparece na faixa da galeria, nos 3 passos sob o botão, na faixa de ícones, no bloco de ação, no bloco de oferta, em «Así va tu pedido», em «Y comprarlo en Todero», na faixa `confia`, na pergunta «¿Cuándo pago?» e no fecho.
Conserto:
- `cod-pdp`: no celular, os três cartões «¿Y si…?» viram acordeão fechado (hoje abertos, ~450 px). Os 3 passos sob o botão da primeira dobra ficam; a pergunta «¿Y si no estoy?» de lá sai, porque já está aqui.
- `vs-sec`: tirar a caixa «Y comprarlo en Todero» (repete `confia` e `cod-pdp`) e deixar só a tabela do produto. No celular, cada linha em duas colunas lado a lado em vez de empilhada.
- `confia`: sai da página de produto ou vira uma linha de ícones dentro do `cod-pdp`.
- Passos no celular: fileira que rola para o lado, não três cartões empilhados com foto cheia.
- Relacionados: 4 cartões em vez de 5 no celular.
Meta: até 11.000 px em 390 para as páginas do molde.

**I3 · Texto do cliente cita o fornecedor e a bodega.**
Onde, em `produtos.json`:
- `gamepad.objeciones[2]` «El proveedor dice que es para Android y iPhone; lo probamos con la muestra antes de afirmarlo.» e `gamepad.faq[1].a` «El proveedor dice que es para Android y iPhone. Mide el largo…».
- `termo`: «Te decimos los colores que hay en bodega antes de despachar.»
- `trapero`: «Te decimos cómo escurre el modelo de la bodega antes de despachar.»
Conserto: `gamepad.objeciones[2]` → «Se conecta por Bluetooth. Dinos tu modelo de celular por WhatsApp y te confirmamos si te sirve antes de despachar.»; `faq[1].a` → começar em «Mide el largo de tu celular con el forro puesto…». `termo` → «Te decimos los colores disponibles antes de despachar.» `trapero` → «Te decimos cómo escurre este modelo antes de despachar.» A origem do dado fica em `notas`.

**I4 · Gamepad: o texto não cita Nintendo nem Switch, mas a imagem e o apelo lembram o console.**
Onde: `img/n-gamepad-estudio.jpg`, `-solucion`, `-detalle` (controle azul-claro e vermelho, com quatro botões coloridos) e a promessa «Tu celular, ahora consola de mano», repetida 9 vezes na página.
Conferido: zero ocorrência de `nintendo`, `switch`, `joy-con` ou `wii` no `index.html` e no `produtos.json` (texto, alt, palavras de busca). A regra do texto está cumprida.
Risco: a nota do próprio produto diz "não citar a marca no texto ou no visual". As cores são as do produto do fornecedor (status «igual»), então não é erro; mas a imagem é gerada e eu não vi a foto da Drop Latam. E o gamepad carrega um risco que as Notas já apontam: homologação de aparelho Bluetooth para venda na Colômbia.
Conserto: (a) conferir as três imagens contra a foto do fornecedor (id 2377313) antes de mandar; se o modelo real tiver botões de outra cor ou formato, regerar; (b) variar a promessa: manter «consola de mano» no banner da solução e trocar no fecho e na cena de ação por algo de uso («Juega con joysticks, con la pantalla libre.»); (c) levar ao Vinícius, por escrito, a pendência da homologação.

**I5 · O espaço de vídeo roda em laço infinito em dois lugares por página.**
Onde: `style.css` linhas 1250 a 1264 (`vsOp`, `vsCam`, `vsBar`, 7,5 s, `infinite`), na galeria e no bloco de ação.
O que acontece: zoom e troca de foto sem parar enquanto o bloco está na tela, mais a lista ao lado acendendo junto. A revisão 2 (A5) pediu para não acrescentar laços; a memória de acabamento pede movimento com propósito, e a prévia do MStock foi reprovada por excesso de animação.
Conserto: tocar uma vez ao entrar na tela e parar na última cena com o botão «Ver de nuevo»; ou, com o conserto 2 do B1 (tira de fotos), tirar a animação. `prefers-reduced-motion` já está tratado (linha 1445).

### Ajuste

**A1 · 680 px: «Desde $159.900» quebra ao lado do botão** em `section.accion` («Desde» numa linha, o preço na outra). Dar `white-space:nowrap` ao texto ou jogá-lo para baixo do botão nessa faixa.

**A2 · `build.py` linha 1635** ainda tem «envio grátis» no texto das Notas (I5 da revisão 2). Conferir e tirar.

**A3 · «Mide antes de pedir» do sapatero mostra a linha «Niveles · 5» solta** sob as três medidas, sem relação com medir. Tirar a linha ou trocar pelo que o cliente precisa comparar quando a medida do fornecedor chegar.

**A4 · Primeira dobra no celular: o botão «Pedir y pagar al recibir» só aparece na segunda tela** (galeria 9:16 mais manchete ocupam a primeira). A barra fixa cobre; se quiser ganhar a dobra, limitar a galeria a 4:5 no celular.

**A5 · A gaveta de pedido leva a escolha de quantidade de volta para a página.** Troquei para «Dos controles» na gaveta, fechei, e «Agregar al carrito» pôs dois no carrinho. É coerente, mas o cliente não vê isso. Aceitável; só conferir se é o desejado.

**A6 · Carrinho do navegador tinha 3 itens que não eram meus** (`soporte`, `solar`, `comedero`). Deixei como estavam. Tirei só o gamepad que pus no teste. Quem montar o artefato deve limpar `lojao-carro` antes de gravar tela.

## 4. O que está bom e não deve ser mexido

- **Honestidade.** Zero preço riscado, estrela, depoimento, contador, «quedan» ou número de vendidos nas 35 páginas. «Ahorras $X» é conta real entre as ofertas. A seção de clientes fica só nas Notas.
- **Notas desligadas.** Nada de `[CONFIRMAR]` nem frase amputada. O item some inteiro quando depende de dado.
- **Cartões de objeção.** Quatro por produto, com a pergunta que o cliente faz e resposta que não promete: «No te lo prometemos: sirve con los juegos que aceptan control», «No. No es un equipo de seguridad para niños ni bebés», «No te prometemos que evite resbalones». É o melhor bloco novo.
- **«Contra lo que haces hoy».** Agora é por produto e compara o uso («La tabla vs. el gimnasio», «¿Malla o cerrar la puerta?», «El juego vs. otra tarde de pantallas»), com a nota «Solo cómo se usa, sin números inventados».
- **«Mide antes de pedir».** Desenho próprio por produto (controle com cotas A e B, cubo com alto, ancho e fondo, parede lisa e junta), ação clara e saída por WhatsApp «Si no te sirve, cancelas sin pagar nada». Só aparece nos 17 produtos de encaixe.
- **Pagamento perto do botão.** Hoy / Antes de despachar / Cuando llega, colado sob o botão, e «Así va tu pedido» com «¿Y si no estoy?», «¿Y si me arrepiento?» e «¿Y si pido varias cosas?».
- **Gaveta de pedido.** Abre inteira no celular, resumo, escada, campos com validação em espanhol, aviso «Vista previa: no se envía ningún dato», total «Pagas al recibir» e o caso de vários pacotes explicado.
- **Espanhol colombiano.** «forro», «plata», «arriendo», «ñapa», «sanitario», «enchape», tuteo constante. Nenhuma palavra em português no texto do cliente.
- **Técnica.** Console sem erro nem aviso. Sem rolagem lateral em 390, 680 e 1440. Barra fixa nos três tamanhos. Gamepad presente na home e no canto Noche de juego.
- **Só a home tem cara de Mercado Livre**; as páginas de produto seguem o molde dos concorrentes, com tema por canto.
