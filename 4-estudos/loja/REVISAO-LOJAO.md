# Revisão do lojão · prévia de 20/12/2026

Revisor-chefe. Nada foi editado na loja. Versão revisada: `lojao/index.html` de 20/12 00:34 (gerado por `build.py` de 00:26, `produtos.json` de 00:32, `src/app.js` de 00:34, `src/style.css` de 00:32). Se algum desses arquivos mudou depois, os achados de seletor continuam valendo, mas confira as linhas.

Como foi revisado: navegador embutido em aba própria, em 390x844, 680x900, 1024x768 e 1440x900. Passei por `#inicio` inteira, pelos cantos `#canto-cocina`, `#canto-mascotas`, `#canto-bano`, pelas 11 páginas `#p-*` (primeira dobra de todas; `#p-tabla`, `#p-cubos`, `#p-soporte` e `#p-caneca` até o fim), pelo jogo dos cubos (arraste de mouse, toque e arraste por evento de toque), carrinho, busca, troca de marca, Notas, tour e `#marca`. Console: nenhum erro, nenhum aviso, em todas as rotas. Nenhuma imagem quebrada (298 imagens). Sem rolagem lateral em nenhuma das 21 rotas a 390 px.

Limite da revisão: o painel roda a aba em segundo plano e trava animação e rolagem suave. Por isso o movimento do anel do tour e a rolagem do tour não puderam ser julgados no tempo real; ver item A9.

---

## 1. Veredito

**Não vai para ele ainda.** A estrutura está certa e bem acabada (home no formato Mercado Livre, contêiner de 1200 px, carrinho por pacote, Notas, busca por problema, jogo alinhado, suporte sem demo). O que segura são quatro pontos que batem de frente com o que ele pediu por escrito:

1. a loja mostra, inclusive no primeiro banner da home, produto cujo modelo fotografado não existe na Drop Latam;
2. a página de escolha de marca (`#marca`) está com o logotipo da Sirve quebrado ("sir e") e o da Atino incompleto;
3. o "lojão cheio de opções" tem 11 produtos, 5 dos 8 cantos com um produto só e o canto Lavandería sumiu, enquanto o garimpo 3 (32 referências) já está pronto e não entrou;
4. 8 das 11 páginas de produto são o mesmo molde com foto de estúdio em fundo cinza, 3 delas com uma única foto, sem nenhuma cena própria.

Os itens 1 e 2 são consertos de minutos. Os itens 3 e 4 são uma rodada de conteúdo (produtos e imagens), sem mexer na estrutura. Com os quatro resolvidos e os "importantes" I1 a I5 aplicados, pode ir.

Contagem: **4 bloqueiam · 11 importantes · 12 ajustes.**

---

## 2. Conformidade

Legenda: ✔ cumpre · ◐ parcial · ✘ não cumpre.

### 2.1 Pedidos do Vinícius

| # | Pedido | | Evidência |
|---|---|---|---|
| P1 | Lojão, nada de loja de família, nada infantil, comunicação profissional | ✔ | Todas as rotas. Cabeçalho de varejo, voz adulta ("Pagas cuando llega", "Lo que sí / Lo que no"). O tom lúdico ficou só dentro de `#p-cubos`, que é o lugar dele. |
| P2 | Home no formato Mercado Livre com identidade própria | ✔ | `#inicio` 1440: aviso, cabeçalho com busca grande, carrossel de 6 banners, 4 cartões de confiança subindo no banner, atalhos redondos, faixas, "Cómo se paga", "Seguiste viendo", rodapé de 4 colunas. Cores e letras próprias, sem amarelo/azul do ML. |
| P3 | Páginas de produto modernas | ◐ | Molde bom (galeria 58/42, escada de oferta, barra de compra no celular). Falta compra fixa no desktop (I6) e as 8 genéricas são curtas e de estúdio (B4). |
| P4 | Cada página com ângulo e público próprios (tábua = fitness com gente em forma; jogo; viagem) | ◐ | ✔ nas três: `#p-tabla` carvão e laranja com atletas, `#p-cubos` azul-noite com jogo, `#p-soporte` azul-estrada com família no carro. ✘ nas outras 8: mesmo molde, só muda a cor da capa (B4). |
| P5 | Sem laterais desproporcionais; estrutura de e-commerce de verdade | ✔ | Medido em 1440: todos os blocos em x=120, largura 1200. Faixas de cor pintam a tela e o conteúdo fica no contêiner. Nada flutuando na lateral. 680 usa grade de tablet (2 colunas), não celular esticado. |
| P6 | Não amarrar a marca aos 3 produtos | ✔ | Banner 1 é Patio, 3 é Cocina, 4 é Mascotas, 6 é pagamento; só 2 de 6 são dos produtos de partida. Marca e slogans falam de "soluciones para la casa, el cuerpo y el camino". |
| P7 | Loja cheia de opções | ✘ | 11 produtos. Cantos com 1 produto: Patio, Baño, Herramientas, Entreno, Noche de juego. `#canto-cocina` a 1440 tem 1.775 px de altura contando o rodapé. "Para la casa" fecha com uma linha de 2 cartões e 3 vazios. Lavandería (existe em `produtos.json`) não aparece em lugar nenhum. Ver B3. |
| P8 | Só produtos que existem na Drop Latam | ◐ | Os 11 têm fornecedor nas Notas. Mas as próprias Notas dizem: Luces solares, "a lanterna losangulada do anúncio não existe na Drop Latam"; Comedero, "o modelo colorido com ventosa não apareceu na Drop Latam". As fotos da loja mostram exatamente esses modelos. Roscador: só 4 unidades. Ver B1. |
| P9 | Tirar a demo do suporte, só fotos ambientadas | ✔ | `#p-soporte`: sem `.demo-sec`; seção "Así se ve en el carro" com 5 fotos e legenda, selo "Foto de ambientación" nas 4 geradas. |
| P10 | Jogo dos cubos fica, alinhado | ✔ | `#p-cubos` 1440: faces da frente em 150x150 px, vão de 14 px, nas 4 posições exatas da grade. 390: 140x140, vão de 10 px. Gira por toque, por arraste e pelos botões 1 a 4. Dois defeitos de uso no arraste e no celular (I1, I3). |
| P11 | Organizar por cantos da casa e momentos | ◐ | 8 cantos na home, no megamenu, nos atalhos e no rodapé, cada um com página. Falta Lavandería y orden. Baño e Herramientas não têm cena (I5). |
| P12 | Estética viral "problema → solução" | ✔ | Bloco "¿Qué quieres resolver hoy?", página de canto ("El problema" → "La solución"), bloco problema/solução em toda página de produto, busca por problema ("fuga" → roscador, "tinto" → termo). |
| P13 | Página individual para todo produto | ✔ | 11 de 11 (`#p-tabla` … `#p-cinturon`), geradas de `produtos.json`. |
| P14 | Base pronta para escalar e testar rápido | ✔ | Produto novo = um objeto no JSON + imagens. Notas por produto com fornecedor, custo, margem conservadora, teto de mídia, criativos, fato/hipótese/falta. É o melhor ponto da entrega. |

### 2.2 Régua

| # | Regra | | Evidência |
|---|---|---|---|
| R1 | Tipografia com personalidade, logotipo desenhado sob medida, nunca fonte padrão | ◐ | Três famílias por marca, todas do Google Fonts (Big Shoulders Display + Chivo; Unbounded + Hanken Grotesk; Anybody + Instrument Sans). Logotipo = o nome composto na fonte + um sinal (quadrados, alvo, visto). Não é logotipo desenhado. Ver I7. |
| R2 | Não mostrar a página com fonte de reserva | ✔ | `html.carregando` só sai depois de `document.fonts.load` de todas as famílias (limite de 3,5 s). |
| R3 | Interação de verdade, gesto real | ✔ | Arraste nos cubos e na tábua, carrossel e galeria por dedo, cronômetro da rotina. |
| R4 | Sem voz sintética, sem som por padrão, sem som a cada toque | ✔ | Sem `speechSynthesis`. Som do jogo começa "Sonido apagado". |
| R5 | Roteiro guiado de revisão | ✔ | "Ver o tour", 12 passos, em português, passando por home, canto, produto, jogo, carrinho e marca. Ver A9. |
| R6 | Movimento com direção, carrossel não anda sozinho | ✔ | Carrossel sem autoplay. Movimento só em resposta ao toque e na entrada das seções. `prefers-reduced-motion` tratado. |
| R7 | Responsivo em 390, 680 e 1440 (e a faixa 600 a 1023) | ✔ | Sem estouro em nenhuma rota. 680 com layout próprio. Um toque: setas do carrossel encostam no texto a 680 (A1). |
| R8 | Foto grande do produto manda | ◐ | Manda nas três páginas especiais. Nas 8 genéricas a foto grande é pacote de estúdio em cinza. |
| R9 | Objeto de produto real e 3D | ◐ | Cubos em 3D de CSS (aprovado por ele). Tábua é esquema em SVG com manequim desenhado; ele não reclamou, mas é o ponto mais perto do que já foi reprovado ("SVG feito à mão"). Não mexer agora; ficar atento ao retorno. |
| R10 | Nada "mínimo", sem conceito ou genérico; banners de página com foto | ◐ | Home tem banner com fotografia e conceito por canto. As duas primeiras faixas depois dos atalhos abrem com 4 a 5 fotos de estúdio cinza seguidas (I4). Páginas de canto com 1 produto parecem vazias (B3). |
| R11 | Padrão de anúncio: fotos ambientadas, alt, vídeo, hover, medidas | ◐ | Hover com segunda foto: 8 de 11 cartões. Fotos ambientadas próprias: 3 de 11. Alt: galeria com "Nome · foto N", banners e cenas com `alt=""`. Vídeo: nenhum. Medidas: todas "por confirmar". Pela regra, produto sem foto fica em rascunho (B4). |
| R12 | Avaliações nunca inventadas | ✔ | Nenhuma estrela, nota ou depoimento em toda a loja. |
| R13 | Sem preço riscado, "% OFF", "antes" | ✔ | Zero `<s>/<del>`, zero "%". Só a conta do próprio pedido ("2 por $116.900 · $58.450 c/u"). |
| R14 | Sem contador falso, "poco stock", prazo inventado | ✔ | Nada. Prazo: "te lo confirmamos por WhatsApp" + selo. |
| R15 | Especificação só a confirmada | ◐ | Honesto (132 selos "por confirmar"), mas a quantidade deixa fichas inteiras vazias e há nota interna vazando no texto do cliente (I2). "Envío gratis" aparece afirmado em 3 lugares e "por confirmar" em outros 3 (A2). |
| R16 | Cena de IA é ambientação | ✔ | Selo "Foto de ambientación" em 57 pontos; rodapé diz "Prévia de estudio". |
| R17 | Sem promessa terapêutica, de corpo ou de segurança | ✔ | "No promete un cuerpo…", "No es terapia ni diagnóstico", "No es un dispositivo de seguridad". |
| R18 | Voz da marca, espanhol colombiano | ◐ | "tinto", "caneca", "carro", "puesto de atrás", "reguero" corretos. Escapou "concurrente" (não é espanhol; e é nota nossa) em duas páginas (I2). |
| R19 | Carrinho que soma itens e empurra o gasto | ✔ | Gaveta com pacotes por bodega, troca para a oferta maior ("Con «Tres juegos» pagas…"), "Súmale algo" avisando "llega en otro paquete". |
| R20 | Anatomia: busca que funciona, estado vazio desenhado | ✔ | Sugestão com foto, preço e canto; sem resultado sugere palavras. |
| R21 | Anatomia: contraste AA, alvo de toque de 44 px | ◐ | Verde `--ok` #12A150 sobre branco = 3,37:1 em texto de 12,5 px (A3). Botões da gaveta com 32 a 40 px (A4). |

---

## 3. Problemas priorizados

Arquivos: `lojao/produtos.json`, `lojao/build.py`, `lojao/src/app.js`, `lojao/src/style.css`. Depois de qualquer mudança, rodar `build.py` e reabrir.

### Bloqueia

**B1 · A loja vende, com destaque, modelo que não existe na Drop Latam.**
Onde: `produtos.json` → `solar` (foto `vit3-solar`, cena `banner-disp-hogar`) e `comedero` (foto `vit3-comedero`, cena `banner-disp-mascotas`). O `solar` é o **primeiro banner da home** ("Tu patio, prendido de noche.", `build.py` linha ~55), a capa do canto Patio e o primeiro cartão de três faixas. O comedero colorido está no banner 4 e na capa de Mascotas.
O que está errado: as Notas dos dois produtos dizem que o modelo da foto não existe na Drop Latam. É o contrário de "só o que está disponível, não vai de loucura" e fere a regra de honestidade. No `solar`, além disso, a oferta "Un pack de luces $99.900" não tem unidades definidas e as Notas avisam margem negativa se o pack for de 4. No `comedero`, o próprio texto ao cliente diz "El modelo disponible puede no ser el del anuncio".
Conserto:
1. Gerar de novo `vit3-solar.jpg`, `vit3-comedero.jpg`, `banner-disp-hogar.jpg` e `banner-disp-mascotas.jpg` usando como referência a foto do item real da Drop Latam (solar: 2357245 ou 1454943; comedero: 2280706 ou 2355172). Mesmo nome de arquivo, nada muda no código.
2. Enquanto a imagem nova não existir: em `build.py`, lista de banners, mover o banner de Patio para o fim e abrir o carrossel com "La cocina, sin perder tiempo." ou com o banner 6 ("Pagas cuando llega."); e tirar `solar` e `comedero` de `ORDEM_MISTA`.
3. Em `produtos.json` → `comedero.no`, apagar a linha "El modelo disponible puede no ser el del anuncio del concurrente."
4. Em `solar.ofertas[0].rotulo`, só voltar a publicar quando o número de faróis do pack estiver fechado.

**B2 · Logotipos quebrados na página de escolha de marca.**
Onde: `#marca`, qualquer largura. Sirve aparece "sir e" nas três versões (clara, verde, escura); Atino aparece sem o rastro e com o alvo na posição de reserva.
O que está errado: `desenhaLogos()` (`app.js` linha ~40) roda uma vez, em `revela()`, quando a rota `marca` está oculta. `getComputedTextLength()` devolve 0, a função sai em `if (!L1) return` e o caminho `.visto` fica em `d="M0 0"` (conferido no DOM: `viewBox 0 0 190 56`, `t2 x=120`, contra `0 0 180.2 56` no cabeçalho, que está certo).
Conserto: em `rota()` (`app.js` linha ~255), depois de `$$('section[data-rota]').forEach(...)`, chamar `desenhaLogos();` (a função é idempotente). Conferir em `#marca` que os 3 Sirve mostram o visto e os 3 Atino mostram o rastro.

**B3 · O lojão não parece cheio: 11 produtos, 5 cantos com 1 produto, Lavandería ausente.**
Onde: `#inicio` (bloco "Por rincón de la casa": Patio, Baño, Herramientas, Entreno e Noche de juego mostram um produto só; "Para la casa" termina com 2 cartões e 3 buracos), todas as `#canto-*` (Baño, Patio, Herramientas, Entreno, Sala = capa + uma linha), megamenu e rodapé (8 cantos; `lavanderia` existe em `cantos` e não é desenhado por não ter produto).
O que está errado: o pedido mais recente é "bastante produto que se relacionam", "todas as páginas individuais", "tudo isso já deve estar direcionado nesse artefato". O garimpo 3 está fechado em `https://github.com/gasparellodev/todero-estudo/blob/main/3-pesquisa-adminer/garimpo-3/SINTESE.md` (32 referências, 4 por canto) e nenhuma entrou.
Conserto:
1. Para cada referência do garimpo 3, conferir fornecedor e custo na Drop Latam. Só entra o que existir lá.
2. Acrescentar em `produtos.json` um objeto por produto aprovado (campos do `_campos`; `especial: null`; preço = referência do concorrente; `notas` com fornecedor, custo, frete, fato, hipótese, falta). Meta mínima para mostrar: **3 produtos por canto** e Lavandería y orden de volta.
3. Canto que não chegar a 2 produtos disponíveis não ganha bloco próprio na home nem atalho: em `build.py`, onde monta `CANTOS` para a home, filtrar por `len(itens) >= 2`; a página `#canto-<id>` continua existindo.
4. Em toda `#canto-*`, depois da lista do canto, acrescentar uma faixa "También resuelve" com `passarela` de 5 produtos de outros cantos, para a página nunca acabar em uma linha.
5. Se o custo da Drop Latam não sair a tempo, não mandar em silêncio: o coordenador avisa o Vinícius que a prévia vai com 11 e que os 32 esperam custo. A decisão é dele.

**B4 · Oito páginas de produto são o mesmo molde com foto de estúdio; três têm uma foto só.**
Onde: `#p-termo`, `#p-pelafacil`, `#p-tapete`, `#p-comedero`, `#p-solar` (2 imagens: estúdio + a cena do canto, repetida entre produtos do mesmo canto) e `#p-roscador`, `#p-caneca`, `#p-cinturon` (1 imagem, `cena: null`; o bloco "El problema / La solución" repete a foto de estúdio). Seções: capa, problema/solução, sí/no, ficha, cuántos, cómo pedir, preguntas, fecho. Nenhuma tem cena de uso própria, passo a passo ou "o que vem".
O que está errado: fere "cada página com ângulo e público próprios", a regra "nenhum produto sem fotos ambientadas" (faltou foto, fica em rascunho) e a régua de não parecer template. O termo e o pelador dividem a mesma cena (uma mulher pelando manga), então o hover do termo mostra um pelador.
Conserto, por produto que ficar na vitrine:
1. Gerar 3 imagens com a foto real do item como referência: `<id>-1` cena do problema resolvido com pessoa adulta no ambiente (termo: escritório e carro; pelador: mão pelando manga em tira; tapete: balcão de apartamento com cachorro; roscador: mão com taladro e tubo; caneca: banheiro pequeno ao lado do sanitário; cinturón: homem de camisa ajustando o cinto), `<id>-2` detalhe em uso, `<id>-3` o que chega.
2. Em `produtos.json`: `imagens: ["<id>-1", "vit3-<id>", "<id>-2", "<id>-3"]` (a cena primeiro, o estúdio em segundo) e `cena: "<id>-1"`.
3. Em `build.py`, no molde genérico, acrescentar entre problema/solução e "Lo que sí / Lo que no" a seção editorial que o suporte já usa (`<div class="editorial n3">` com `figure.ed-f` + `figcaption`), alimentada por um campo novo `usos: [[chave_img, legenda], …]` no JSON. É o mesmo componente de `esp_soporte`, que ele aprovou.
4. Produto que não tiver as imagens sai de `ORDEM_MISTA`, do bloco "¿Qué quieres resolver hoy?" e da faixa "Llevando dos"; continua acessível pelo canto.

### Importante

**I1 · Arraste dos cubos dispara quando o cubo está de lado.**
Onde: `app.js` linha ~773, `pointerdown` do cubo: `w: el.getBoundingClientRect().width || 100`.
Errado: o elemento `.cubo` está girado em 3D; com ângulo de 90° ou 270° a caixa projetada tem 9,8 px de largura (medido), e `dx * (90 / w)` vira 10x. Arrastar 80 px girou −935° (medido), o cubo rodopia e cai numa face imprevisível. Com 0° e 180° funciona.
Conserto: trocar por `w: el.offsetWidth || 100` (largura de layout, não muda com a rotação).

**I2 · Nota interna e palavra que não é espanhol no texto do cliente; fichas inteiras "por confirmar".**
Onde e conserto de texto em `produtos.json`:
- `caneca.no[0]`: "El cepillo escondido del anuncio del concurrente: [CONFIRMAR …]" → "Cepillo para el sanitario: [CONFIRMAR si viene en el modelo de la bodega]". A foto `vit3-caneca` mostra a escova; se a bodega não mandar, refazer a foto sem ela.
- `comedero.no[2]`: apagar (ver B1).
- `pelafacil.ficha[0]`: "2 peladores [CONFIRMAR: el concurrente vende 4 por 119.900]" → "2 peladores [CONFIRMAR con la bodega]" (o resto vai para `notas.falta`). Atenção à oferta: a loja pede $119.900 por 2 e a referência é 4 por $119.900; fechar o pack antes de mostrar preço.
- `cinturon.si[2]`: "Sin metal grande que pite." é promessa sem dado → "Sin hebilla metálica."
Errado na estrutura: 132 selos "por confirmar" visíveis na loja. Caneca: 3 de 3 linhas da ficha; tábua: 4 de 6; rodapé: 6. A página parece inacabada para quem olha como cliente.
Conserto: (a) `style.css`: `.conf{display:none}` e `body.notas-on .conf{display:inline-flex}`; em `app.js`, no clique de `[data-notas]`, `document.body.classList.toggle('notas-on', aberto)`. (b) `build.py`, função da ficha: linha cujo valor, tirando `[CONFIRMAR…]`, fica vazio ganha `class="so-notas"`; `style.css`: `.so-notas{display:none}` e `body.notas-on .so-notas{display:table-row}`. Mesma regra para item de `si`, `no` e resposta de `faq` que seja só `[CONFIRMAR…]`. (c) Manter visíveis sem Notas apenas os três selos que protegem promessa: prazo, cobertura do envio e cambios/garantía.

**I3 · No celular, a carta-alvo e a campainha ficam longe dos cubos.**
Onde: `#p-cubos` a 390. A mesa (`.jg-mesa`, 404 px) vem primeiro; "La carta" fica abaixo e "Tocar la campana" some atrás da barra de compra fixa.
Conserto em `style.css`, dentro de `@media (max-width:1023px)` onde está `.jogo{grid-template-columns:1fr}` (linha ~788): fazer o painel da carta subir (`order:-1` no bloco irmão de `.jg-mesa`) e, dentro dele, esconder o texto de instrução; mover o botão `[data-jg-campana]` para logo abaixo de `.jg-teclas` no celular (ou `position:sticky;bottom:88px` dentro da seção). Aceite: a 390x844, com o topo da seção no topo da tela, aparecem juntos carta, 4 cubos e campainha.

**I4 · As primeiras faixas da home abrem com fileira de fotos de estúdio em cinza.**
Onde: `#inicio`, blocos "¿Qué quieres resolver hoy?" e "Elegidos de la semana". A 1440, os 4 a 5 primeiros de cada um são termo, tapete, luces, caneca e roscador em fundo cinza; as cenas com gente (soporte, tabla, cubos) estão escondidas à direita. É a segunda tela do site.
Errado: `docs/LOJAO.md` 2.2 item 6 pede "cada ficha é uma foto ambientada com a frase por cima". Frase branca sobre produto em cinza lê como catálogo de fornecedor.
Conserto em `build.py`: (a) a lista `resol` (linha ~500) passa a usar `p["cena"]` como imagem e só inclui produto com cena; ordem: `soporte, tabla, cubos`, depois os demais com cena. (b) `ORDEM_MISTA` intercala: `tabla, termo, soporte, tapete, cubos, …`, nunca dois de estúdio seguidos no começo. Com o B4 feito, todos entram com cena.

**I5 · Cantos sem cena repetem a foto do produto duas vezes.**
Onde: `#inicio` bloco "Por rincón de la casa" → Baño e Herramientas (painel de cor com a caneca/roscador à esquerda e o mesmo produto à direita); `#canto-bano` e `#canto-herramientas` (capa com a foto de estúdio numa caixa e a mesma foto logo abaixo).
Conserto: gerar `banner-disp-bano.jpg` e `banner-disp-herramientas.jpg` (1600x688, pessoa adulta no ambiente, espaço livre à esquerda) e preencher `cantos[].cena` em `produtos.json` para `bano` e `herramientas`. Em `build.py` linha ~299, se `not c["tem_cena"]`, não desenhar imagem no painel do canto (só cor, ícone e frase) em vez de cair em `itens[0]["img"]`.

**I6 · No desktop a compra some depois da primeira dobra.**
Onde: todas as `#p-*` a ≥900 px. `.compra` é `position:sticky;top:120px` (`style.css` linha 396), mas o pai `.pdp` tem 664 px e a caixa 716 px: não há curso para grudar. `.barra-compra` é `display:none!important` acima de 900 px (linha 693). `#p-tabla` tem 7.020 px sem nenhum botão de pedir entre a capa e o fecho.
Conserto: trocar a linha 693 por `@media (min-width:900px){.barra-compra{top:var(--cab-h,110px);bottom:auto;left:0;right:0;border-radius:0;box-shadow:0 2px 10px rgba(0,0,0,.12)}.barra-compra>*{max-width:1200px;margin-inline:auto}}`, de modo que a mesma barra (nome, preço, "Pedir · pago al recibir") apareça colada embaixo do cabeçalho quando a caixa de compra sai da tela. A lógica `atualizaBarra()` já existe e não muda.

**I7 · A marca recomendada não tem logotipo desenhado.**
Onde: cabeçalho, rodapé e `#marca`. `todero.` é Big Shoulders Display com um quadrado de 4 partes; as três famílias são do Google Fonts.
Errado: é exatamente o ponto 1 da régua ("logotipo desenhado sob medida… em vez de só compor o nome numa fonte"; "tá utilizando fontes padrões"). Num estudo com 3 opções passa; na recomendada, não.
Conserto: gerar o logotipo da Todero como desenho (Codex, fundo transparente, letras próprias com o quadrado-ferramenta dentro da palavra), em três versões (claro, sobre vermelho, escuro), salvar em `img/logo-todero-*.png|svg` e trocar o conteúdo de `.logo-todero` em `build.py` (linha ~934 do HTML gerado) por `<img>`. Atino e Sirve ficam como estão, marcadas no `#marca` como "esboço tipográfico".

**I8 · Cronômetro do jogo nunca para.**
Onde: `app.js` linhas 685 e 710. Toquei um cubo, saí da página, voltei minutos depois: "290.3 s" e contando.
Conserto: em `rota()`, ao sair de `p-cubos`, e num `document.addEventListener('visibilitychange', …)`, pausar (`relogio(false)` guardando o tempo decorrido) e retomar ao voltar; e pausar com `IntersectionObserver` quando `.jogo` sai da tela. Mais simples e aceitável: ao sair da rota, chamar `inicia()` (zera a rodada).

**I9 · Nenhum vídeo em nenhuma página.**
Onde: todas as `#p-*`. O padrão de anúncio e o molde (`LOJAO-ANATOMIA.md` c) pedem vídeo de uso na galeria; as Notas listam C01 a C03 por produto, só como texto.
Conserto para a prévia: no molde, segunda miniatura da galeria vira um quadro "Video de uso" com o ícone de play e o título do criativo C01 (do campo `notas.criativos[0]`), marcado como "por grabar" e visível só com Notas ligado. Não usar vídeo de concorrente.

**I10 · "Envío gratis" afirmado e "por confirmar" ao mesmo tempo.**
Onde: afirmado no banner 6 ("…pagas al recibir. Envío gratis."), no cartão de confiança e na caixa de compra; com selo "cobertura por confirmar" na barra de aviso, no carrinho e no mesmo cartão.
Conserto: uma frase só, em todos: "Envío gratis a ciudades principales [CONFIRMAR cobertura]". Banner 6 (`build.py` lista de banners): tirar "Envío gratis." do parágrafo até fechar a cobertura.

**I11 · O cinto não pertence a "Carro y viaje" e fecha a conta só com 2 pares.**
Onde: `produtos.json` → `cinturon.canto: "carro"`. Aparece ao lado do Soporte Ruta e na busca "viaje".
Conserto: quando Lavandería y orden voltar (B3), não é lá. Criar o canto certo só se houver mais produto de vestir; até lá, tirar o cinto da vitrine (`ORDEM_MISTA`, "Hasta $100.000") e deixar a página acessível pela busca.

### Ajuste

**A1 · Setas do carrossel encostam no texto a 680 px.** `.car-seta` só some em ≤679 (`style.css` linha 815). Mudar o corte para `max-width:899px`, ou dar `padding-left:64px` ao texto do banner entre 680 e 899.

**A2 · Link "Ayuda por WhatsApp" aponta para `https://wa.me/` sem número.** `build.py`, `.cab-ayuda`: trocar por `href="#inicio" data-ir="pago"` até existir número real.

**A3 · Verde do "Pagas al recibir" com contraste 3,37:1.** `style.css` linha 2: `--ok:#12A150` → `#0B7A3B` (≥ 5:1 sobre branco) nas três marcas (Atino `#13A35B`, Sirve `#0E9F5A` idem). Conferir que o verde sobre fundo escuro (`#p-tabla`) continua claro: lá usar `--ok-claro`.

**A4 · Alvos de toque pequenos na gaveta.** "Quitar" 32 px, "Cambiar" 36 px, +/− 40 px. `min-height:44px` em `.gaveta button`.

**A5 · Kicker laranja da tábua sobre o cartão cinza-escuro com 2,08:1 calculado.** `#r-p-tabla .kicker` dentro de cartão com fundo `rgba(255,255,255,.055)`: na prática está sobre preto e lê bem; só conferir no bloco "El problema".

**A6 · "Para la casa" termina com linha de 2 cartões.** Some com o B3. Até lá, limitar a aba "Todo" a múltiplos de 5 no desktop.

**A7 · Menu da linha 2 deixa de fora "Entreno en casa" e "Noche de juego".** A 1440 cabem. `build.py`, linha 2 do cabeçalho: listar os 8 cantos e mover "Llevando dos" e "Cómo se paga" para a direita.

**A8 · "Continuar · pago al recibir" abre só um texto.** Para a prévia serve. Melhor: desenhar ali o formulário curto (nombre, celular, ciudad, dirección, referencia) desabilitado, com a frase "Vista previa: aquí no se envía ningún dato".

**A9 · Tour: conferir em primeiro plano; o cartão cobre o que destaca.** No painel em segundo plano o anel ficou um passo atrasado e a página não rolou (limite do painel, não confirmado como defeito). Conferir com a aba na frente os passos 5, 8, 9 e 11. No passo 6 o cartão (canto inferior direito) cobre o botão "Agregar" da linha destacada: em `posiciona()`, se o anel cruzar o retângulo do cartão, mover o cartão para `left:20px`.

**A10 · Imagens sem `width`/`height` e alt genérico.** 298 de 298 sem dimensões (pulo de layout ao carregar). `build.py`: escrever `width` e `height` reais em todo `<img>`. Alt da galeria: usar a legenda da cena em vez de "Nome · foto N"; banners com `alt` descritivo.

**A11 · Título da aba fixo ("Lojão · prévia").** Em `rota()`: `document.title = (nome do produto ou canto) + ' · ' + marca`.

**A12 · Título de "Resultados para «…»" escuro sobre o degradê vermelho.** `#inicio` com busca sem resultado: `.resultados h2{color:#fff}` enquanto estiver sobre `.topo-grad`.

---

## 4. O que está bom e não deve ser mexido

- **Proporção e grade.** Contêiner de 1200 px, tudo alinhado nas mesmas duas bordas, fundo neutro nas laterais, faixas de cor de tela inteira com conteúdo dentro do contêiner. Resolve a queixa das "laterais esquisitas". Não tocar em `--gut`, `.cont` nem nas grades de cartão.
- **Cabeçalho.** Busca grande, megamenu por canto, carrinho com contador; no celular encolhe para só a busca ao rolar.
- **Carrossel sem autoplay com os 4 cartões de confiança subindo sobre o banner.** É o gesto do Mercado Livre com a nossa cor.
- **Busca por problema.** "fuga", "tinto", "perro", "regalo", "viaje con niños" acham o produto certo; vazio bem escrito.
- **Carrinho por pacote.** "Paquete 1 · Un solo envío", "llega en otro paquete", troca de oferta dentro da gaveta, total "Pagas en la puerta". É a melhor explicação do contra-entrega que já fizemos.
- **Escada de oferta honesta.** Conta por unidade à vista, selo "La cuenta baja", brinde em PDF dito sem exagero. Nenhum preço riscado.
- **Notas.** Fornecedor, custo, margem conservadora, teto de mídia, criativos, fato / hipótese / falta por produto. É a "base para testar rápido" que ele pediu. Manter em português e fora da visão do cliente.
- **`produtos.json` como fonte única** e o gerador: produto novo aparece sozinho na home, no canto, na busca e ganha página.
- **`#p-tabla`, `#p-cubos` e `#p-soporte`.** Paleta, fotografia e seções próprias; a galeria editorial do suporte no lugar da demo; "Lo que sí / Lo que no"; fecho com foto e frase.
- **Jogo dos cubos.** Grade 2x2 exata nas quatro larguras, toque e botões 1 a 4, modo "Reta a alguien", som desligado de início. Só os consertos I1, I3 e I8.
- **Página de canto "El problema → La solución".** Manter o desenho; falta só produto (B3).
- **Troca de marca ao vivo** (nome, logo, cores e fontes na loja inteira) e o **tour de 12 passos**.
- **Carregamento.** Página só aparece com as fontes prontas; console limpo; sem rolagem lateral.
- **Texto.** Espanhol colombiano adulto e direto, sem promessa de corpo, de terapia ou de segurança.
