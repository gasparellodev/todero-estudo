# Lojão de soluções · marca, home no formato Mercado Livre e ângulo de cada produto

_2026-12-19 · Proposta para validar. Nada foi criado, publicado ou alterado em Shopify nem na Drop Latam. Substitui a direção de «loja de família» de `POSICIONAMENTOS.md`, que fica como histórico._

Textos da loja em espanhol colombiano; o resto em português. Os mesmos dados estão em `lojao.json`.

## Resumo

| | Marca | Slogan | Ideia em uma linha |
|---|---|---|---|
| 1 | **Todero** | «Para todo hay un Todero.» | Na Colômbia, o todero é quem resolve o que aparecer em casa. |
| 2 | **Atino** | «Le atinaste.» | Atinar é acertar em cheio: a loja promete que o que você escolhe é exatamente o que precisava. |
| 3 | **Sirve** | «Si no sirve, no está aquí.» | A pergunta de quem compra no contra-entrega é sempre «¿y eso sí sirve?». |

**Recomendação: Todero.** Todero é a única das três em que o nome já é a ideia do lojão: na Colômbia, todero é quem resolve de tudo, então qualquer categoria cabe sem explicação (fitness, jogos, carro, cozinha, mascotas) e o slogan «Para todo hay un Todero» serve de campanha. É curta, fala-se de primeira, não apareceu como marca de varejo e o .co parece livre. O símbolo das gavetas vira sistema: categorias são gavetas, o carrinho é gaveta, o pacote chega com o selo. Entre as três é a mais memorável e a mais colombiana. Ponto de atenção: fugir de cara de ferretería com fotos de gente e os três ângulos de produto bem à vista.

Segunda opção: Atino, se ele quiser a cara mais «plataforma grande» e menos popular. Sirve fica como a mais direta, com o pior caminho de registro e de domínio.

O que muda em relação à rodada anterior: a marca deixa de ser «de família» e passa a ser uma empresa que vende soluções em várias categorias; a home segue o esqueleto do Mercado Livre com identidade própria; cada página de produto tem público, paleta de acento e direção de foto próprios, dentro do mesmo sistema. Da rodada anterior ficam as regras de oferta, a conta de margem, o carrinho por pacote, o brinde digital (ñapa) e o bloco «Lo que sí / Lo que no».

## 1. Marca do lojão: 3 opções

### 1.1 Todero

- **Slogan:** «Para todo hay un Todero.»
- **Frase de apoio:** «Soluciones para la casa, el cuerpo y el camino. Pagas cuando llega.»
- **Ideia:** Na Colômbia, o todero é quem resolve o que aparecer em casa. A loja assume esse papel: um lojão em que cada produto entra porque resolve um problema concreto, de qualquer categoria, e se paga quando chega.
- **Tipografia (Google Fonts):** títulos em Big Shoulders Display (800 e 900): letra de placa industrial, estreita e alta, aguenta título enorme em pouco espaço. Texto em Chivo (400, 500, 700): grotesca da Omnibus-Type, fundição argentina, desenhada para espanhol; números firmes para preço.
- **Logotipo:** Símbolo: quadrado de cantos arredondados (raio 22%) em Rojo Caja, dividido em 4 gavetas (2×2) por frestas de 6% em Papel; a gaveta de cima à direita está puxada 8% para fora e tem um puxador (traço curto Amarillo Cinta); as frestas formam um T no espaço negativo. Palavra: «todero» em caixa baixa, Big Shoulders Display 900, Grafito, espaçamento −1%, com ponto final Amarillo Cinta. Versão reduzida: só o símbolo (favicon, selo do pacote). SVG: 4 <rect>, 1 <line>, 1 <text> convertido em curvas.
- **Efeito assinatura da home:** «La gaveta». A home se comporta como um móvel de gavetas: (1) ao carregar, as 4 gavetas do símbolo abrem em sequência (600 ms, uma vez por sessão); (2) tocar em uma categoria puxa a gaveta: o bloco desliza 12 px para fora com sombra e os produtos aparecem de dentro (clip-path), sem trocar de página no celular; (3) cada faixa de produtos entra uma única vez no scroll como gaveta que abre; (4) ao pedir, o cartão do produto encolhe e «se guarda» na gaveta do carrinho no cabeçalho, que pisca Verde Llegó. Nada anda sozinho.
- **Checagem do nome:** Busca na web em 19/12/2026: nenhuma loja ou marca de varejo «Todero» apareceu na Colômbia; a palavra é substantivo comum (quem faz serviços gerais). Domínios: todero.co sem registro de DNS (provavelmente livre), todero.com.co já registrado (conteúdo não abriu), todero.com estacionado. A verificar: SIC (classe 35), RUES, Instagram e TikTok.
- **Risco próprio:** A palavra puxa para ferragem e serviço de reparo; o visual precisa mostrar cedo fitness, jogos e viagem para ninguém ler como ferretería. Soa popular: bom para contra-entrega, exige acabamento alto para não parecer barato.

| Cor | Hex | Papel |
|---|---|---|
| Rojo Caja | `#E4312B` | marca: cabeçalho, logotipo, selos de categoria |
| Amarillo Cinta | `#FFD21F` | ação/compra: botão «Pedir y pagar al recibir», sempre com texto Grafito |
| Grafito | `#17181C` | preço e texto; rodapé |
| Azul Plano | `#1F4FD8` | faixas de serviço (contra-entrega, envio), links e foco da busca |
| Verde Llegó | `#12A150` | confirmações: «Pagas al recibir», item no carrinho, passo concluído |
| Papel | `#F4F1EA` | fundo da página (as laterais são só este tom, sem enfeite) |
| Blanco | `#FFFFFF` | cartões de produto e caixa de compra |

### 1.2 Atino

- **Slogan:** «Le atinaste.»
- **Frase de apoio:** «Lo que estabas buscando, sin dar vueltas. Pagas al recibir.»
- **Ideia:** Atinar é acertar em cheio: a loja promete que o que você escolhe é exatamente o que precisava. Nome curto, com cara de plataforma, em que cada produto é «un acierto» para um problema.
- **Tipografia (Google Fonts):** títulos em Unbounded (700 a 900): larga, redonda, geométrica; dá cara de plataforma grande e combina com o aro do logotipo. Texto em Hanken Grotesk (400, 500, 700): neutra com caráter, ótima em tamanhos pequenos e em preço.
- **Logotipo:** Palavra: «atino» em caixa baixa, Unbounded 800, Índigo. O ponto do «i» não está sobre a haste: está em Coral, dentro do «o» final, que é um aro perfeito (um único anel, não alvo de vários círculos). Entre o «i» e o «o», um rastro curvo fino pontilhado mostra o caminho do ponto. Símbolo: o aro Índigo com o ponto Coral levemente fora do centro e um rastro curto. SVG: <text> em curvas, 1 <circle> aro, 1 <circle> ponto, 1 <path> pontilhado.
- **Efeito assinatura da home:** «El punto». Um único ponto Coral atravessa a home: sai do logotipo ao carregar e pousa no campo de busca; marca a categoria ativa nos atalhos; ao pedir, sai do botão em arco e cai no carrinho, que pulsa uma vez. Na busca, cada sugestão «acerta» com o ponto ao ser escolhida. É um gesto só, repetido com sentido.
- **Checagem do nome:** Busca na web em 19/12/2026: não apareceu loja de varejo «Atino» na Colômbia. Existe «Comunidad Atino» em atino.com.co (comunidade para negócios de comida), setor diferente, mas é coexistência a avaliar. atino.co sem registro de DNS (provavelmente livre); atino.com à venda. A verificar: SIC (classe 35), RUES, redes.
- **Risco próprio:** É a mais «empresa de tecnologia» e a menos colombiana; depende do gesto do ponto e da tipografia para não virar genérica. Proximidade visual com alvo de várias marcas: manter um anel só e a cor índigo.

| Cor | Hex | Papel |
|---|---|---|
| Índigo Atino | `#3B24D6` | marca: cabeçalho, logotipo |
| Coral Punto | `#FF4B33` | ação/compra: botão de pedir e o ponto do logotipo |
| Tinta | `#14112B` | preço e texto |
| Lila | `#ECE9FF` | faixas e fundo dos blocos alternados |
| Amarillo Diana | `#FFD43A` | selos («Llevando dos»), destaque de oferta por quantidade |
| Niebla | `#F7F6FB` | fundo da página |
| Blanco | `#FFFFFF` | cartões |

### 1.3 Sirve

- **Slogan:** «Si no sirve, no está aquí.»
- **Frase de apoio:** «Cosas que sí sirven, para problemas de verdad. Pagas al recibir.»
- **Ideia:** A pergunta de quem compra no contra-entrega é sempre «¿y eso sí sirve?». A loja se chama a resposta: só entra o que resolve, e cada ficha diz para que serve e para que não serve.
- **Tipografia (Google Fonts):** títulos em Anybody (largura 125 a 150, peso 800): variável que estica; o título pode «afirmar» ficando mais largo. Texto em Instrument Sans (400, 500, 700): limpa, levemente condensável, boa para fichas técnicas.
- **Logotipo:** Palavra: «sirve» em caixa baixa, Anybody 800 largo, Tinta Bosque; o «v» é um visto (check) em Verde Sí cuja perna direita sobe acima da altura das letras. Símbolo: o visto branco dentro de um quadrado arredondado Verde Sí. Assinatura em duas batidas: «¿sirve?» (cinza) → «sirve.» (verde, com o visto desenhando). SVG: <text> em curvas + 1 <path> do visto com stroke-linecap redondo.
- **Efeito assinatura da home:** «El visto». Tudo que se confirma desenha o visto à mão (stroke-dashoffset, 400 ms): o título da capa alterna «¿Sirve?» → «Sirve.» a cada banner trocado pelo visitante; todo cartão tem a linha «Sirve para: …»; ao pedir, o visto se desenha no cartão e no carrinho; os 3 passos do pagamento se marcam ao rolar.
- **Checagem do nome:** Busca na web em 19/12/2026: nenhuma loja ou marca «Sirve» apareceu na Colômbia. sirve.co e sirve.com já registrados (sem site visível); sirve.shop e tiendasirve.co sem DNS. A verificar: SIC (palavra descritiva, registro de marca pode ser difícil), RUES, redes.
- **Risco próprio:** Nome é verbo comum: difícil de registrar, de achar no Google e de ter o domínio limpo. A promessa «sí sirve» cobra amostra testada de cada produto antes de publicar.

| Cor | Hex | Papel |
|---|---|---|
| Verde Sí | `#0E9F5A` | marca: cabeçalho, logotipo, o visto |
| Naranja Pedido | `#FF6A13` | ação/compra |
| Tinta Bosque | `#0F1F17` | preço e texto |
| Menta | `#E3F6EA` | faixas e blocos «Sirve para» |
| Amarillo Aviso | `#FFE14D` | bloco «No sirve para» e avisos honestos |
| Hueso | `#F5F6F1` | fundo da página |
| Blanco | `#FFFFFF` | cartões |

### Comparativo

| Critério | Todero | Atino | Sirve |
|---|---|---|---|
| Cara de empresa grande | Alta, com acabamento industrial | A mais alta: nome de plataforma | Média: soa campanha |
| Colombiana e memorável | A mais forte | Fraca | Média |
| Cabe qualquer categoria | Sim, é o sentido da palavra | Sim | Sim |
| Registro e domínio | .co parece livre; palavra comum, mas não usada em varejo | .co parece livre; existe Comunidad Atino em outro setor | Pior: verbo comum, .co e .com tomados |
| Gesto visual | Gavetas (vira sistema de categorias e carrinho) | Ponto que acerta | Visto que se desenha |
| Risco | Ler como ferretería | Ficar genérica | Não se achar no Google |

## 2. Sistema da home no formato Mercado Livre (vale para as três marcas)

### 2.1 Regras de proporção (resposta às laterais estranhas)

- Contêiner central de 1200 px no desktop (como o ML, que usa cerca de 1184), com respiro lateral de 32 px em 1440, 24 px em 680 e 16 px em 390. Tudo o que não é fundo alinha nas mesmas duas bordas: logotipo, busca, banner, atalhos, faixas e rodapé.
- As laterais são só o fundo neutro da marca. Nada de coluna lateral, barra flutuante, enfeite ou cartão que estoure o contêiner. Foi isso que deixou a prévia anterior desproporcional.
- Grade de cartões: 5 por linha em 1440 px (224 px cada, 20 px de espaço), 3 em 680 px, 2 em 390 px; as passarelas rolam com o dedo mostrando meia peça a mais.
- Blocos de cor de largura total (confiança, «Cómo se paga», rodapé) pintam a tela inteira, mas o conteúdo continua dentro do contêiner.
- Página de produto: capa de largura total com a paleta de acento; abaixo, grade 7/5 (galeria à esquerda, caixa de compra à direita, fixa ao rolar); no celular, barra de compra fixa embaixo com preço e botão.
- Cabeçalho, botão de compra, preço, selos de contra-entrega e rodapé são sempre os da marca, em qualquer página. O acento da página pinta capa, fundos de seção e detalhes. É isso que mantém a congruência.

### 2.2 Blocos, na ordem

1. **Barra de aviso.** Faixa fina na cor de serviço, fixa no topo: «Pagas cuando recibes · Envío gratis · Atención por WhatsApp». Sem contador, sem «últimas unidades».
2. **Cabeçalho com busca grande.** Linha 1: logotipo · busca ocupando o centro (altura 48 px, botão de lupa na cor de ação) com o texto «Busca lo que quieres resolver: tabla de flexiones, juego de mesa, soporte para tablet…» · «Ayuda por WhatsApp» · carrinho com contador. Linha 2: «Categorías» (abre o menu) · «Llevando dos» · «Menos de $80.000» · «Cómo se paga» · «Rastrea tu pedido» [só quando houver rastreio real]. A busca sugere produtos e também problemas («viaje con niños» → Soporte Ruta). No celular: logotipo + carrinho em cima, busca em linha própria logo abaixo, sempre visível.
3. **Carrossel de banners.** 4 banners (lista abaixo), proporção 21:9 no desktop e 4:5 recortado no celular, dentro do contêiner de 1200 px com cantos de 16 px. Troca só pelo dedo, setas ou pontos; não anda sozinho. Atrás do banner, o fundo da página faz um degradê da cor da marca para o fundo neutro (o gesto do Mercado Livre, com a nossa cor).
4. **Faixa de confiança do contra-entrega.** 4 cartões brancos que sobem 32 px por cima da base do banner (como os cartões de pagamento do ML): «Pagas al recibir» · «Envío gratis» · «Te confirmamos por WhatsApp» · «Sabes qué llega». Cada um com ícone desenhado da marca e uma linha. Os outros dois itens (cambios, empresa) ficam no bloco «Cómo se paga» e no rodapé.
5. **Atalhos de categoria.** 9 atalhos em linha (círculo de 88 px com foto do produto-símbolo da categoria em fundo claro + nome): Fitness · Juegos · Viaje y carro · Hogar y organización · Cocina · Baño y limpieza · Descanso · Mascotas · Aire libre. No celular, linha que rola com o dedo, 4,5 visíveis para indicar que há mais.
6. **«¿Qué quieres resolver hoy?».** O bloco que o Mercado Livre não tem e que dá a identidade de lojão de soluções. 6 fichas de problema, cada uma leva a um produto ou categoria: «Entrenar sin pagar gimnasio» → Tabla Empuje · «Una noche sin pantallas» → Campanazo · «Viaje largo con niños» → Soporte Ruta · «La entrada llena de gorras y zapatos» → Hogar y organización · «Dormir con la luz de la calle» → Descanso · «Pasear al perro sin jalones» → Mascotas. Cada ficha é uma foto ambientada com a frase por cima.
7. **Faixa «Llevando dos sale mejor».** Faixa de ofertas honesta: 3 cartões largos com a conta do próprio pedido («2 por COP 116.900 · COP 58.450 cada uno»). Substitui a «Oferta del día» do ML, que exigiria preço riscado e relógio.
8. **Faixa «Elegidos de la semana».** Passarela de 8 cartões (5 visíveis em 1440 px). Cartão: foto 1:1 em fundo claro, nome em 2 linhas, preço grande, linha verde «Envío gratis · Pagas al recibir», botão «Ver». Ao passar o mouse, a foto troca para a cena de uso.
9. **Par de meio-banners.** Dois banners lado a lado (1 coluna no celular), cada um com a paleta de acento da página de destino: «Entrena en casa» (carvão e lava) → Fitness · «Noche de juegos» (azul-noite e amarelo) → Juegos. É aqui que a home avisa que cada produto tem o seu mundo.
10. **Faixas por categoria.** Uma faixa por categoria com título e «Ver todo»: «Entrena en casa» · «Para la carretera» · «Noche de juegos» · «Casa en orden» · «Cocina que rinde» · «Baño y descanso» · «Mascotas y aire libre». A primeira posição de cada faixa é um cartão duplo com cena de uso; as demais, cartões padrão.
11. **Faixa «Menos de COP 80.000».** Atalho por preço. Itens de até COP 79.900.
12. **«Cómo se paga» em 3 passos.** Bloco de largura total na cor de serviço: «1. Pides con tus datos. Sin tarjeta.» · «2. Te confirmamos por WhatsApp antes de despachar.» · «3. Recibes y pagas en la puerta.» Embaixo: «Si pides productos de bodegas distintas, llegan en paquetes separados y pagas cada uno al recibirlo.» e o link para cambios y garantía [CONFIRMAR].
13. **«Seguiste viendo».** Produtos que o visitante abriu nesta navegação (guardado no próprio navegador). Só aparece se houver histórico real; não se inventa «otros compraron».
14. **Rodapé de empresa grande.** 4 colunas: Categorías · Ayuda (Cómo se paga, Envíos, Cambios y garantía, Rastrea tu pedido, WhatsApp) · La empresa (Quiénes somos, razón social, NIT, dirección, correo) [CONFIRMAR] · Legal (Términos, Tratamiento de datos, Derecho de retracto). Linha final com o logotipo e a frase da marca.

### 2.3 Categorias do lojão (9)

| Categoria | Nome da faixa | Produtos que entram |
|---|---|---|
| Fitness | «Entrena en casa» | Tabla Empuje, kit de 5 bandas, muñequeras |
| Juegos | «Noche de juegos» | Campanazo, puntería con pelotas flotantes, aro de baloncesto con contador, set de marcadores |
| Viaje y carro | «Para la carretera» | Soporte Ruta, parasoles térmicos, aromatizante solar, funda de asiento para mascotas |
| Hogar y organización | «Casa en orden» | Organizador de gorras, zapatero, bandeja de sofá, organizador de documentos, estuche, deflector |
| Cocina | «Cocina que rinde» | Tabla de corte de acero, lonchera de acero, ablandador, soporte de botellón, descorchador |
| Baño y limpieza | «Baño al día» | Ducha bidé, cabezal de ducha |
| Descanso | «Dormir mejor» | Cortina blackout, almohada cervical ×2, cobija de peluche |
| Mascotas | «Para el peludo» | Arnés mochila, cama elevada |
| Aire libre | «Patio y paseo» | Manguera expandible, parrilla portátil plegable |

Tecnología entra quando houver item validado; nenhum ✔ do `concorrentes.json` é de tecnologia (eletrônicos com bateria foram descartados).

### 2.4 Banners do carrossel (4)

**Banner 1 · produto: Tabla Empuje (Fitness)**

- Título: «Entrena en la sala. Hoy.»
- Subtítulo: «Tabla Empuje: cada color te dice dónde van las manos. Sin mensualidad, sin filas.»
- Botão: «Ver la tabla»
- Direção de imagem: Mulher e homem em forma treinando em sala de apartamento, luz lateral dramática, fundo escuro; o acento Lava da página aparece na luz de contorno.

**Banner 2 · produto: Campanazo (Juegos)**

- Título: «Esta noche se juega.»
- Subtítulo: «Campanazo: ves la carta, armas la cara y tocas la campana primero. Se explica en 30 segundos.»
- Botão: «Ver el juego»
- Direção de imagem: Noite de jogo com adultos e crianças misturados, mão no ar indo bater na campainha, luz quente de luminária sobre a mesa, fundo azul-noite.

**Banner 3 · produto: Soporte Ruta (Viaje y carro)**

- Título: «Carretera larga, atrás en su plan.»
- Subtítulo: «Soporte Ruta: la tablet fija en el espaldar, a la distancia que elijas. Nadie la sostiene.»
- Botão: «Ver el soporte»
- Direção de imagem: Interior de carro em estrada colombiana ao entardecer, duas crianças no banco de trás olhando a tela presa no encosto; pai e mãe na frente, relaxados. Carro em movimento só sugerido pela paisagem.

**Banner 4 · página: Cómo se paga (confiança do contra-entrega)**

- Título: «Pagas cuando llega.»
- Subtítulo: «Pides con tus datos, te confirmamos por WhatsApp y pagas al recibir. Envío gratis.»
- Botão: «Cómo se paga»
- Direção de imagem: Entrega na porta de um apartamento colombiano: mensageiro entrega uma caixa de papelão lisa a uma mulher sorrindo. Sem marca de transportadora. Cor da marca escolhida entra na fita da caixa.

Os prompts dos quatro banners estão na seção 4.

### 2.5 Faixas de produto

Preços marcados como estimados são o preço visto na vitrine do concorrente (ou estimativa nossa quando o visto não paga o frete). Nenhum deles é preço aprovado: falta custo na Drop Latam item a item.

**«Llevando dos sale mejor»** · El precio por unidad baja cuando pides dos. La cuenta está a la vista.

_Só entram produtos com degrau real de quantidade. Selo «COP 58.450 cada uno». Sem preço riscado._

| Produto | Categoria | Preço de referência | Fonte |
|---|---|---|---|
| Campanazo · juego de caras con cubos y campana | Juegos | COP 79.900 (nuestro; 2 por COP 116.900) | viveonline #14 (79.900); custo Drop Latam 18.200. |
| Soporte Ruta · tablet en el puesto de atrás | Viaje y carro | COP 89.900 (nuestro; 2 por COP 124.900) | entregandobrand (89.900); custo Drop Latam 20.000. |
| Tabla Empuje · tabla de flexiones con guía de colores | Fitness | COP 109.900 (nuestro; dúo COP 169.900) | bonarellis #2 e #5 (vende a 109.900); custo Drop Latam 24.000. |

**«Elegidos de la semana»** · Lo que estamos recomendando ahora.

_Curadoria nossa. Só passa a se chamar «Lo más pedido» quando houver pedido real para ordenar._

| Produto | Categoria | Preço de referência | Fonte |
|---|---|---|---|
| Tabla Empuje · tabla de flexiones con guía de colores | Fitness | COP 109.900 (nuestro; dúo COP 169.900) | bonarellis #2 e #5 (vende a 109.900); custo Drop Latam 24.000. |
| Campanazo · juego de caras con cubos y campana | Juegos | COP 79.900 (nuestro; 2 por COP 116.900) | viveonline #14 (79.900); custo Drop Latam 18.200. |
| Soporte Ruta · tablet en el puesto de atrás | Viaje y carro | COP 89.900 (nuestro; 2 por COP 124.900) | entregandobrand (89.900); custo Drop Latam 20.000. |
| Organizador de gorras de pared | Hogar y organización | COP 103.900 (estimado) | 2 lojas: entregandobrand #2 (103.900) e lopidoaca #1 (20.000). |
| Ducha bidé para sanitario | Baño y limpieza | COP 129.900 (estimado) | entregandobrand #5, visto a 129.900. |
| Puntería con pelotas flotantes | Juegos | COP 89.900 (estimado) | nitrogeno #1, visto a 89.900. |
| Almohada cervical ×2 | Descanso | COP 99.900 (estimado) | micasaviva #11, visto a 99.900. |
| Arnés mochila para perro | Mascotas | COP 89.900 (estimado) | naiastore #11, visto a 89.900. |

**«Entrena en casa»** · Fitness

| Produto | Categoria | Preço de referência | Fonte |
|---|---|---|---|
| Tabla Empuje · tabla de flexiones con guía de colores | Fitness | COP 109.900 (nuestro; dúo COP 169.900) | bonarellis #2 e #5 (vende a 109.900); custo Drop Latam 24.000. |
| Kit de 5 bandas de resistencia | Fitness | COP 79.900 (estimado) | bonarellis #4, visto a 79.900. |
| Muñequeras de levantamiento (par) | Fitness | COP 39.900 (estimado) | lopidoaca #12, visto a 24.000. Preço baixo demais para pedido sozinho no contra-entrega: entra como complemento do mesmo pacote. |

**«Para la carretera»** · Viaje y carro

| Produto | Categoria | Preço de referência | Fonte |
|---|---|---|---|
| Soporte Ruta · tablet en el puesto de atrás | Viaje y carro | COP 89.900 (nuestro; 2 por COP 124.900) | entregandobrand (89.900); custo Drop Latam 20.000. |
| Parasoles térmicos para carro ×10 | Viaje y carro | COP 99.900 (estimado) | viveonline #5, visto a 99.900. |
| Aromatizante solar para carro | Viaje y carro | COP 79.900 (estimado) | viveonline #10, visto a 79.900. |
| Funda impermeable de asiento para mascotas | Viaje y carro | COP 259.900 (estimado) | tapeecolombia #8, visto a 259.900. Caro e grande: só depois de validar fornecedor. |

**«Noche de juegos»** · Juegos

| Produto | Categoria | Preço de referência | Fonte |
|---|---|---|---|
| Campanazo · juego de caras con cubos y campana | Juegos | COP 79.900 (nuestro; 2 por COP 116.900) | viveonline #14 (79.900); custo Drop Latam 18.200. |
| Puntería con pelotas flotantes | Juegos | COP 89.900 (estimado) | nitrogeno #1, visto a 89.900. |
| Aro de baloncesto de puerta con contador | Juegos | COP 199.900 (estimado) | entregandobrand #11, visto a 199.900. Volumoso: validar frete antes de subir. |
| Set de 128 marcadores | Juegos | COP 89.900 (estimado) | micasaviva #9, visto a 89.900. |

**«Casa en orden»** · Hogar y organización

| Produto | Categoria | Preço de referência | Fonte |
|---|---|---|---|
| Organizador de gorras de pared | Hogar y organización | COP 103.900 (estimado) | 2 lojas: entregandobrand #2 (103.900) e lopidoaca #1 (20.000). |
| Zapatero con cubierta antipolvo | Hogar y organización | COP 79.900 (estimado) | zonat #5, visto a 50.000. Estimativa nossa acima do visto, para caber o frete. |
| Bandeja plegable para sofá | Hogar y organización | COP 59.900 (estimado) | lopidoaca #8, visto a 30.000. Estimativa nossa; margem só fecha em par. |
| Organizador impermeable de documentos | Hogar y organización | COP 129.900 (estimado) | naiastore #10, visto a 129.900. |
| Estuche organizador de cosméticos | Hogar y organización | COP 69.900 (estimado) | lopidoaca #2, visto a 44.000. Estimativa nossa. |
| Deflector de aire acondicionado | Hogar y organización | COP 49.900 (estimado) | lopidoaca #6, visto a 20.000. Complemento de pacote. |

**«Cocina que rinde»** · Cocina

| Produto | Categoria | Preço de referência | Fonte |
|---|---|---|---|
| Tabla de corte de acero 30×40 | Cocina | COP 89.900 (estimado) | miloworld #5, visto a 89.900. |
| Lonchera de acero inoxidable | Cocina | COP 69.900 (estimado) | lopidoaca #11, visto a 31.000. Estimativa nossa. |
| Ablandador de carne | Cocina | COP 64.900 (estimado) | viveonline #12, visto a 64.900. Tem lâminas: aviso de uso na ficha. |
| Soporte para botellón de 20 L | Cocina | COP 74.900 (estimado) | viveonline #8, visto a 74.900. |
| Descorchador eléctrico, set de 5 piezas | Cocina | COP 79.900 (estimado) | viveonline #9, visto a 79.900. |

**«Baño y descanso»** · Baño y limpieza · Descanso

| Produto | Categoria | Preço de referência | Fonte |
|---|---|---|---|
| Ducha bidé para sanitario | Baño y limpieza | COP 129.900 (estimado) | entregandobrand #5, visto a 129.900. |
| Cabezal de ducha de alta presión | Baño y limpieza | COP 79.900 (estimado) | bonarellis #1, preço não visível. Estimativa nossa. |
| Cortina blackout, 2 paneles | Descanso | COP 139.900 (estimado) | tusojoslindos, visto a 139.900. |
| Almohada cervical ×2 | Descanso | COP 99.900 (estimado) | micasaviva #11, visto a 99.900. |
| Cobija de peluche | Descanso | COP 94.900 (estimado) | micasaviva #5, visto a 94.900. Volumosa: validar frete. |

**«Mascotas y aire libre»** · Mascotas · Aire libre

| Produto | Categoria | Preço de referência | Fonte |
|---|---|---|---|
| Arnés mochila para perro | Mascotas | COP 89.900 (estimado) | naiastore #11, visto a 89.900. |
| Cama elevada para mascotas | Mascotas | COP 169.900 (estimado) | naiastore #7, visto a 169.900. |
| Manguera expandible | Aire libre | COP 116.900 (estimado) | entregandobrand #6, visto a 116.900. |
| Parrilla de carbón portátil plegable | Aire libre | COP 129.900 (estimado) | entregandobrand #7, visto a 129.900. |

**«Menos de COP 80.000»** · Soluciones que no pasan de ochenta mil.

_Filtro por preço, como os atalhos de preço do Mercado Livre._

| Produto | Categoria | Preço de referência | Fonte |
|---|---|---|---|
| Campanazo · juego de caras con cubos y campana | Juegos | COP 79.900 (nuestro; 2 por COP 116.900) | viveonline #14 (79.900); custo Drop Latam 18.200. |
| Kit de 5 bandas de resistencia | Fitness | COP 79.900 (estimado) | bonarellis #4, visto a 79.900. |
| Aromatizante solar para carro | Viaje y carro | COP 79.900 (estimado) | viveonline #10, visto a 79.900. |
| Ablandador de carne | Cocina | COP 64.900 (estimado) | viveonline #12, visto a 64.900. Tem lâminas: aviso de uso na ficha. |
| Soporte para botellón de 20 L | Cocina | COP 74.900 (estimado) | viveonline #8, visto a 74.900. |
| Descorchador eléctrico, set de 5 piezas | Cocina | COP 79.900 (estimado) | viveonline #9, visto a 79.900. |

### 2.6 Faixa de confiança do contra-entrega

- **«Pagas al recibir»** · «No pedimos tarjeta ni pago por adelantado. Pagas cuando el pedido llega a tu puerta.»
- **«Envío gratis»** · «El valor que ves es el que pagas. No aparece ningún costo al final. [CONFIRMAR cobertura por ciudad]»
- **«Te confirmamos por WhatsApp»** · «Antes de despachar te escribimos para confirmar el pedido y la dirección.»
- **«Sabes qué llega»** · «Cada ficha dice qué trae la caja, las medidas y para qué no sirve.»
- **«Cambios y garantía»** · «[CONFIRMAR: política y plazo reales antes de publicar. No se publica «garantía» sin regla escrita.]»
- **«Empresa con nombre y NIT»** · «Razón social, NIT, dirección y correo en el pie de página. [CONFIRMAR datos]»

Não entram: contador, «poco stock», estrelas, «+1.000 vendidos», selos genéricos de garantia e «revisa antes de pagar» (só com confirmação da transportadora).

## 3. Ângulo de cada produto

Regra comum às três páginas: cabeçalho, botão de compra, preço e selos são os da marca; a paleta de acento pinta capa e seções. A primeira dobra já tem galeria e caixa de compra com oferta por quantidade. Padrão imersivo: capa de largura total, demonstração interativa de verdade, foto grande mandando, movimento com uma ideia só, nada andando sozinho, sem voz sintética. Responsivo em 390, 680 e 1440 px.

Fórmula das margens (do BRIEF): margem conservadora = 0,6 × (preço − custo) − 1,4 × frete; teto de mídia = 70% da margem.

### 3.1 Tábua de flexões · fitness aspiracional

- **Nome comercial:** Tabla Empuje · tabla de flexiones plegable con guía de colores, 2 mangos y 2 bandas
- **Público-centro:** Homens e mulheres de 20 a 40 anos que treinam ou querem voltar a treinar, em casa ou como complemento da academia; moram em apartamento, têm pouco tempo e não querem mensalidade nem fila. Centro do alvo: homem de 22 a 35 que já faz flexão e quer variar e ter estrutura.
- **Dor principal:** «Hago las mismas flexiones de siempre, no sé dónde poner las manos para cada músculo y a la semana lo dejo.» Falta de estrutura, somada a academia cara ou longe.
- **Promessa honesta:** «Una tabla que te dice dónde poner las manos para cada zona y una rutina corta para no improvisar. El cuerpo lo pones tú.»
- **Título da primeira dobra:** «Tabla Empuje: tu rutina de flexiones, guiada por colores»
- **Gancho:** «Cada color es una zona. Encajas los mangos, sigues la rutina y entrenas en la sala. Sin mensualidad, sin filas.»
- **Direção de foto e vídeo:** Pessoas: latinas, 24 a 34 anos, em forma de verdade (atléticas, definidas, sem corpo de fisiculturista), um homem e uma mulher, roupa de treino escura e lisa. Ambiente: sala de apartamento ao entardecer e academia de bairro com piso de borracha. Luz: lateral dura e quente (laranja) com sombras fundas, suor visível, contraste alto. Ação: flexão no ponto mais baixo, troca de manoplas entre cores, banda esticada em remada. Vídeo: 8 a 12 s em loop na capa, câmera baixa ao nível do chão, corte no ritmo da descida; um plano de detalhe encaixando a manopla com som seco (só se o visitante ligar o som). Sem antes e depois, sem fita métrica, sem balança.
- **Demonstração interativa:** Seletor de zona: à esquerda, silhueta atlética de frente e de costas (desenho da marca, não foto); à direita, a tábua vista de cima em 3D leve. O visitante toca em «Pecho», «Hombros», «Espalda» ou «Tríceps»: a zona acende na silhueta, os furos da cor correspondente acendem na tábua e as duas manoplas deslizam e encaixam neles. Embaixo aparece a rotina daquela zona (3 exercícios, séries e descanso) e o botão «Armar mi rutina de 10 min» junta 3 zonas num cartão para salvar como imagem. O mapa cor → zona é o impresso na peça pelo fabricante; conferir na amostra antes de publicar. Aviso fixo: «Guía de uso. No reemplaza la orientación de un profesional.»
- **Brinde digital:** Com qualquer tábua: guia em PDF «12 rutinas de 10 minutos» feita por nós (custo zero). Substitui o e-book de «definición muscular» do concorrente. Revisar com um profissional de educação física antes de publicar.

**Paleta de acento da página**

| Hex | Papel |
|---|---|
| `#0C0D10` | Carbón: fundo da capa e das seções de treino |
| `#FF4A1C` | Lava: energia, luz de contorno, números das rotinas |
| `#8D96A3` | Acero: texto secundário sobre o carvão |
| `#1E6BFF / #E5342B / #FFD22E / #19A85B` | código da própria tábua (azul, vermelho, amarelo, verde): só no seletor de zona, igual à peça real |

**Seções, na ordem**

- 1. Capa imersiva em carvão: vídeo em loop do treino à esquerda (galeria que o dedo passa: vídeo, 4 cenas, macro das mãos, tábua aberta, tábua dobrada) e caixa de compra à direita com oferta por quantidade, preço e «Pedir y pagar al recibir»
- 2. «Elige la zona»: seletor de zona muscular (demonstração interativa, descrita abaixo)
- 3. «Tu rutina de 10 minutos»: a rotina que o seletor montou, com cronômetro e 3 níveis (rodillas apoyadas · clásica · con banda)
- 4. «Lo que llega»: vista explodida peça por peça (tabla, 2 mangos, 2 bandas, almohadillas), cada peça entra ao rolar; só o que o fornecedor confirmar
- 5. «Se guarda donde quieras»: a tábua dobrando em 3D ou sequência de fotos, com medidas aberta e fechada [CONFIRMAR]
- 6. «Lo que sí / Lo que no»: o que a tábua faz e o que não promete
- 7. Oferta de novo, com a conta por unidade
- 8. «Cómo se paga» em 3 passos
- 9. Preguntas
- 10. Fechamento com cena grande e botão; barra de compra fixa no celular

**Escada de oferta**

| Degrau | Preço | Margem conservadora | Teto de mídia (70%) | Conta |
|---|---:|---:|---:|---|
| Una tabla · kit completo (preseleccionada) | COP 109.900 | COP 19.340 | COP 13.540 | 0.6 × (109.900 − 24.000) − 1.4 × 23.000 |
| Dúo · una para ti y otra para quien entrena contigo · COP 84.950 cada una | COP 169.900 | COP 38.140 | COP 26.700 | 0.6 × (169.900 − 48.000) − 1.4 × 25.000 · frete de 2 unidades é suposição |

**Cinco dúvidas, com resposta honesta**

- **¿Qué trae exactamente el kit?** La tabla plegable, 2 mangos, 2 bandas elásticas y las almohadillas antideslizantes. [CONFIRMAR con el proveedor que el lote trae las bandas; si no, se quitan del título y de las fotos.]
- **Estoy empezando, ¿me sirve?** Sí. Puedes hacer las flexiones con las rodillas apoyadas y la tabla te muestra dónde van las manos. Si tienes una lesión o una condición de salud, consulta primero con un profesional.
- **¿Cuánto peso aguanta y se resbala?** Publicamos el peso máximo solo con el dato del fabricante y nuestra prueba [CONFIRMAR]. Trae almohadillas antideslizantes; úsala en piso plano y seco.
- **¿Con esto voy a marcar o bajar de peso?** La tabla no promete un cuerpo. Te organiza el ejercicio y te ayuda a variar; el resultado depende de tu constancia, tu alimentación y tu descanso.
- **¿Cuánto mide y dónde la guardo?** Se dobla por la mitad para guardarla. Publicamos las medidas abierta y doblada cuando las midamos en la muestra. [CONFIRMAR]

**O que nunca dizer**

- Prometer resultado corporal: «marca abdominales», «baja X kilos», «cuerpo en 30 días», «que noten tu cambio»
- Antes e depois, fita métrica, balança ou corpo de ator como prova
- «Evita lesiones», «corrige la postura» ou qualquer alegação de saúde
- «Reemplaza el gimnasio» (pode dizer «sin mensualidad» como situação, não como equivalência)
- Preço riscado, «40% OFF», «solo hoy», nota e número de avaliações que não temos
- Peso máximo, número de posições ou materiais sem dado do fornecedor; o nome TitanPush do concorrente

### 3.2 Cubos das emoções · jogo

- **Nome comercial:** Campanazo · el juego de las caras: 16 cubos, tarjetas y campana en caja metálica
- **Público-centro:** Adultos de 25 a 45 que armam o plano em casa: pais, tios, padrinhos e grupos de amigos que querem um jogo rápido para grandes e pequenos juntos. Segundo público, tratado com honestidade: docentes de pré-escola e primária, psicólogos e terapeutas ocupacionais que procuram material para conversar sobre emoções.
- **Dor principal:** «En la casa cada uno termina en su pantalla. Los juegos de mesa de siempre toman media hora de explicar y los más pequeños se aburren.»
- **Promessa honesta:** «Un juego que se explica en 30 segundos y pone a competir a grandes y chicos: ves la carta, armas la cara y tocas la campana primero.»
- **Título da primeira dobra:** «Campanazo: arma la cara y toca la campana primero»
- **Gancho:** «Se explica en 30 segundos y nadie quiere perder. 16 cubos, tarjetas de caras y una campana que decide quién ganó.»
- **Direção de foto e vídeo:** Pessoas: adultos de 28 a 40 e crianças de 7 a 11 juntos, colombianos, roupa de casa bem cuidada; expressão de competição e riso, mão indo bater na campainha. Ambiente: mesa de jantar ou de centro à noite, luminária baixa, petiscos; segunda linha em sala de aula e consultório, de dia. Luz: quente e concentrada na mesa com fundo azul-noite; no bloco de docentes, luz de janela, limpa. Ação: carta virando, mãos girando cubos, toque na campainha congelado no ar. Vídeo: uma rodada real completa em 10 s (carta, montagem, campainha, comemoração), câmera de cima e corte para os rostos; som da campainha só com o som ligado. Sem Natal fixo: a página serve o ano todo e ganha selo de presente em datas.
- **Demonstração interativa:** Jogo 3D jogável (Three.js, com alternativa em CSS 3D para celular fraco). Mesa vista de cima em três quartos; uma carta vira e mostra uma cara; o visitante arrasta para girar os cubos (travam de 90 em 90 graus) até a cara bater com a carta; a campainha sobe e ele toca. Três rodadas com cronômetro, depois «Tu tiempo: 0:14. En la mesa es mejor.» e o botão de compra. Modo «Reta a alguien»: a tela se divide em duas metades espelhadas (dois jogadores no mesmo celular, um de cada lado), a mesma carta para os dois, ganha quem tocar a campainha primeiro; placar de melhor de 3. Som: só a campainha e só se o visitante ligar. A regra exata (quantos cubos por cara e por jogador) segue a amostra do produto.
- **Brinde digital:** Com dois ou mais jogos: «Guía de 12 retos» em PDF feita por nós (custo zero). Não usamos «regalo sorpresa» sem dizer o que é.

**Paleta de acento da página**

| Hex | Papel |
|---|---|
| `#17123F` | Noche de juego: fundo da capa e do jogo 3D |
| `#FFC93C` | Amarillo Campana: destaque, placar, toque da campainha |
| `#3BA7F0 / #F0483E / #6CC04A / #FFD84A` | as quatro cores dos cubos reais: equipes e detalhes |
| `#FFF6E3` | Crema: seções de leitura e bloco de docentes |

**Seções, na ordem**

- 1. Capa imersiva azul-noite: o primeiro item da galeria é o jogo 3D jogável; depois vídeo da rodada, cenas e fotos da caixa. Caixa de compra com «Dos juegos» pré-selecionado
- 2. «Así se juega» em 3 passos com vídeo real: ves la carta · armas la cara · tocas la campana
- 3. «Reta a alguien»: o duelo de dois jogadores na mesma tela, com placar
- 4. «5 formas de jugar»: duelo, relevos, contrarreloj, imita la cara, cuenta cuándo te sentiste así [confirmar dinâmicas com a guia do produto]
- 5. «Lo que llega»: caixa metálica, 16 cubos, tarjetas e campainha, com medidas e material [CONFIRMAR]
- 6. «Para el aula y el consultorio»: bloco em crema para docentes e terapeutas, com usos sugeridos e o aviso do que o jogo não é
- 7. «¿Para quién es?»: idade indicada, aviso de peças pequenas e adulto por perto
- 8. Oferta de novo · «Cómo se paga» · Preguntas · fechamento com a campainha como botão

**Escada de oferta**

| Degrau | Preço | Margem conservadora | Teto de mídia (70%) | Conta |
|---|---:|---:|---:|---|
| Un juego · para la casa | COP 79.900 | COP 7.620 | COP 5.330 | 0.6 × (79.900 − 18.200) − 1.4 × 21.000 · não paga mídia sozinho |
| Dos juegos · uno para la casa y uno para regalar · COP 58.450 cada uno (preseleccionado) | COP 116.900 | COP 17.500 | COP 12.250 | 0.6 × (116.900 − 36.400) − 1.4 × 22.000 |
| Tres juegos · para el salón o para los primos · COP 50.300 cada uno | COP 150.900 | COP 25.580 | COP 17.910 | 0.6 × (150.900 − 54.600) − 1.4 × 23.000 · frete de 3 unidades é suposição |

**Cinco dúvidas, com resposta honesta**

- **¿Desde qué edad se juega? ¿Trae piezas pequeñas?** Los cubos son pequeños: no es para menores de 3 años y con los más chiquitos debe haber un adulto al lado. La edad indicada por el fabricante se publica cuando la confirmemos con la muestra. [CONFIRMAR]
- **¿Cuántos pueden jugar?** Con un juego se arma un duelo de dos o por equipos. Si son muchos o quieren que cada uno tenga sus cubos, lleven dos juegos. [CONFIRMAR con las reglas del producto]
- **¿Qué viene en la caja?** 16 cubos de colores, las tarjetas de caras, la campana y la caja metálica para guardarlo todo. Medidas y material de los cubos: [CONFIRMAR].
- **Soy docente o terapeuta, ¿me sirve?** Sirve como material para conversar sobre emociones: nombrar la cara, imitarla, contar cuándo me sentí así. No es una terapia ni un instrumento de diagnóstico, y no reemplaza a un profesional.
- **¿Cuándo pago y cuánto demora?** Pagas cuando lo recibes. El envío es gratis. El tiempo de entrega depende de tu ciudad y te lo confirmamos por WhatsApp antes de despachar. [CONFIRMAR plazos reales]

**O que nunca dizer**

- Promessa terapêutica ou educativa: «mejora la inteligencia emocional», «ayuda con TDAH, autismo o ansiedad», «desarrolla el cerebro», «aprobado por psicólogos»
- «Montessori», «certificado» ou «material seguro, no tóxico» sem documento do fornecedor
- Idade mínima ou número de jogadores sem confirmar na amostra
- «Regalo sorpresa» sem dizer o que é; preço de referência riscado (o concorrente usa 109.900)
- Avaliações, conversas de WhatsApp e depoimentos montados; «4,8 · 1.506 reseñas»
- «Aleja a tus hijos de las pantallas» como promessa (pode ser situação: «una noche sin pantallas»)

### 3.3 Suporte de tablet · viagem de carro com crianças

- **Nome comercial:** Soporte Ruta · soporte de tablet para el puesto de atrás, con brazo extensible y giro
- **Público-centro:** Mães e pais de 28 a 45 com filhos de 3 a 10 anos que viajam de carro: puentes festivos, férias, visita aos avós, trajeto diário longo. Quem compra é quem organiza a viagem. Segundo público: quem leva passageiros atrás com frequência.
- **Dor principal:** «A la media hora de carretera empieza el ‘¿ya vamos a llegar?’. La tablet va en las piernas, se cae, se pelean por sostenerla y alguien termina mareado mirando hacia abajo.»
- **Promessa honesta:** «La pantalla queda fija en el espaldar, a la altura y a la distancia que elijas. Atrás van en su plan y nadie tiene que sostenerla.»
- **Título da primeira dobra:** «Soporte Ruta: la tablet fija en el puesto de atrás»
- **Gancho:** «Se engancha en las varillas del apoyacabezas, el brazo se estira y la pantalla gira. Atrás van en su plan; nadie la sostiene.»
- **Direção de foto e vídeo:** Pessoas: família colombiana, pais de 30 a 40 e duas crianças de 4 a 9, com cinto e cadeirinha corretos sempre. Ambiente: interior de SUV ou sedã limpo, estrada andina, entardecer; parada em mirador. Luz: âmbar de fim de tarde entrando pelas janelas, interior em azul profundo. Ação: crianças tranquilas olhando a tela na altura dos olhos; mão adulta ajustando o braço com o carro parado; close do engate nas varillas. Vídeo: 3 passos de instalação com o carro estacionado (engancha, estira, gira), 10 s; plano de estrada só de ambientação. O motorista nunca aparece olhando a tela e o suporte nunca aparece no painel.
- **Demonstração interativa:** Duas peças. (a) «Muévelo»: o suporte em 3D preso a um encosto; o visitante arrasta para girar a tela (deitada ↔ em pé, 360° se confirmado), puxa um controle para estender o braço e vê a distância mudar em centímetros; um botão alterna «un niño» (tela atrás de um banco) e «dos niños» (braço estendido, tela no meio). (b) «¿Le sirve a tu tablet?»: o visitante escolhe o aparelho numa lista (iPad 10,9, iPad mini, Galaxy Tab A9, Tab A9+, celular grande, «otro») ou informa as polegadas e se usa forro; a resposta sai em três estados: «Sí cabe», «Queda justo: mide el alto con el forro» ou «No cabe». A faixa usada (o concorrente anuncia 4,7 a 11 polegadas) só vai ao ar depois de medir a garra da amostra. Segundo checador: distância entre as varillas do apoyacabezas, com a instrução de como medir.
- **Brinde digital:** Com dois suportes: «Lista de carretera» em PDF (o que levar, jogos sem tela para o caminho). Custo zero.

**Paleta de acento da página**

| Hex | Papel |
|---|---|
| `#0E3A5A` | Azul Carretera: fundo da capa e blocos técnicos |
| `#FFB23E` | Ámbar Atardecer: destaque, linha do trajeto, resultado «Sí cabe» |
| `#E8EEF2` | Niebla: seções de medidas e compatibilidade |
| `#D8472B` | Rojo Aviso: resultado «No cabe» e aviso de uso |

**Seções, na ordem**

- 1. Capa imersiva azul com cena do banco de trás; galeria (cena, close do engate, braço estendido, tela em pé e deitada) e caixa de compra com «Los dos puestos de atrás» pré-selecionado
- 2. «Muévelo»: o suporte em 3D que gira e estende (demonstração interativa)
- 3. «¿Le sirve a tu tablet?»: checador de tamanho
- 4. «Se instala en 3 pasos», com vídeo e o aviso «con el carro detenido»
- 5. «Medidas y compatibilidad»: abertura da garra, distância entre varillas, comprimento do braço, peso [CONFIRMAR tudo na amostra]
- 6. «Lo que sí / Lo que no»
- 7. Oferta de novo · «Cómo se paga» · Preguntas · fechamento com a cena da estrada

**Escada de oferta**

| Degrau | Preço | Margem conservadora | Teto de mídia (70%) | Conta |
|---|---:|---:|---:|---|
| Un soporte | COP 89.900 | COP 11.840 | COP 8.290 | 0.6 × (89.900 − 20.000) − 1.4 × 21.500 |
| Los dos puestos de atrás · COP 62.450 cada uno (preseleccionado) | COP 124.900 | COP 19.440 | COP 13.610 | 0.6 × (124.900 − 40.000) − 1.4 × 22.500 |

**Cinco dúvidas, com resposta honesta**

- **¿Le sirve a mi tablet o a mi celular, con forro?** Usa el verificador de esta página: te dice si cabe, si queda justo o si no cabe. La medida que manda es el alto del equipo con el forro puesto. [CONFIRMAR rango real con la muestra]
- **¿Sirve en mi carro?** Se engancha en las dos varillas metálicas del apoyacabezas. Si tu silla tiene el apoyacabezas integrado, sin varillas, no sirve. Distancia entre varillas compatible: [CONFIRMAR].
- **¿Se mueve con los huecos de la vía?** Va sujeto con una abrazadera a las varillas y el brazo se bloquea. Lo estamos probando en vía real con una tablet de 10 pulgadas y publicamos el video cuando esté. [CONFIRMAR antes de afirmar firmeza]
- **¿Lo puedo usar adelante o para el conductor?** No. Es para los pasajeros de atrás. Se instala y se ajusta con el carro detenido.
- **¿Cómo se instala?** En tres pasos y sin herramientas: enganchas la base a las varillas, estiras el brazo y aprietas la tablet en el soporte. [CONFIRMAR con la muestra]

**O que nunca dizer**

- Alegação de segurança veicular: «seguro en caso de choque», «probado», «certificado», «no se cae nunca»
- «Universal» ou «para cualquier tablet y cualquier carro» sem as medidas reais
- Mostrar ou sugerir uso pelo motorista ou no painel; ajustar com o carro andando
- «Evita el mareo» ou qualquer alegação de saúde; «niños callados todo el viaje» como garantia
- «+1.016 vendidos», «23% OFF», «bajó de precio», prazo de entrega com data inventada
- Criança sem cinto ou sem cadeirinha em qualquer imagem

## 4. Prompts de imagem para o GPT

Em inglês, independentes, sem texto na imagem. Anexar a foto real do produto (`https://github.com/gasparellodev/todero-estudo/blob/main/3-pesquisa-adminer/garimpo-2/%3Cpasta%3E/foto-produto.webp`) nos prompts de tábua, cubos e suporte. Toda cena gerada é ambientação e nunca vira depoimento.

### 4.1 Banners da home (21:9, espaço livre à esquerda)

**Banner 1 · «Entrena en la sala. Hoy.»**

```
Ultra-wide 21:9 cinematic banner photograph. On the right 55% of the frame: an athletic Colombian man in his late twenties, in a dark fitted training t-shirt and shorts, at the bottom of a push-up on a black foldable push-up board placed on the wooden floor of a modern apartment living room at dusk; just behind him an athletic Colombian woman in her late twenties, in a sports top and leggings, kneels tying her hair and watching, ready for her turn. Strong warm orange rim light from the side, deep charcoal shadows, visible sweat sheen, energetic and aspirational but believable bodies (fit, not bodybuilders). The left 45% of the frame is clean dark charcoal wall with soft gradient, completely empty, reserved for text overlay. The push-up board must faithfully match the attached reference photo: a black foldable two-panel rectangular board with rows of round plug-in holes over color-coded tracks (blue, red, yellow and green bands crossing in X shapes), plus two detachable black push-up handles with blue foam grips. Do not redesign the product, do not add or remove parts. Photorealistic commercial photography, natural skin texture, realistic proportions. No text, no letters, no numbers, no logos, no watermarks, no brand names anywhere in the image.
```

**Banner 2 · «Esta noche se juega.»**

```
Ultra-wide 21:9 cinematic banner photograph. On the right 55% of the frame: a lively game night around a wooden dining table in a Colombian home at night; two adults in their thirties (a woman and a man) and two children around eight and ten years old lean over the table, laughing and competing; one adult hand and one child hand are frozen mid-air racing to slap a white desk call bell with a blue base in the center of the table; colorful face cubes and square face cards are scattered on the table. Warm pendant lamp light on the table, deep night-blue background, shallow depth of field, real joyful expressions. The left 45% of the frame is a clean deep night-blue out-of-focus wall, completely empty, reserved for text overlay. The game must faithfully match the attached reference photo: small solid-color wooden cubes (blue, green, red, yellow) printed with cartoon eyes and mouths that combine into funny faces, square face cards with a white border and a colored background, a classic desk call bell with white dome and blue base and blue button, and a white rectangular metal tin box. Do not redesign the product, do not add or remove parts. Photorealistic commercial photography, natural skin texture, realistic proportions. No text, no letters, no numbers, no logos, no watermarks, no brand names anywhere in the image.
```

**Banner 3 · «Carretera larga, atrás en su plan.»**

```
Ultra-wide 21:9 cinematic banner photograph taken from inside a family SUV, camera placed between the two front seats looking toward the back seat. On the right 55% of the frame: two Colombian children, a girl around seven and a boy around five, properly buckled in the rear seat (the younger one in a booster seat), smiling and watching a tablet held by a black mount fixed to the rods of the front passenger headrest. Through the windows, green Andean mountains and golden sunset light. Warm amber light, calm and tidy interior. The left 45% of the frame shows the soft out-of-focus back of the driver seat and window in dark blue tones, clean and uncluttered, reserved for text overlay. The driver is not visible looking at the screen. The tablet mount must faithfully match the attached reference photo: a matte black mount clamped onto the two metal rods of a car headrest, with a two-segment folding extendable arm and a spring-loaded clamp that grips the tablet on its top and bottom edges. Do not redesign the product, do not add or remove parts. Photorealistic commercial photography, natural skin texture, realistic proportions. No text, no letters, no numbers, no logos, no watermarks, no brand names anywhere in the image.
```

**Banner 4 · «Pagas cuando llega.»**

```
Ultra-wide 21:9 cinematic banner photograph. On the right 55% of the frame: at the open door of a bright apartment in a Colombian city, a friendly delivery courier in a plain neutral jacket and plain helmet under his arm hands a plain brown cardboard box sealed with solid red tape to a smiling Colombian woman in her thirties in casual clothes; her other hand holds her phone. Natural daylight from the corridor, warm and trustworthy mood, shallow depth of field. The left 45% of the frame is a clean light warm-beige wall, completely empty, reserved for text overlay. No courier company branding, no visible money, no labels with text on the box. Photorealistic commercial photography, natural skin texture, realistic proportions. No text, no letters, no numbers, no logos, no watermarks, no brand names anywhere in the image.
```

### 4.2 Tábua (4 imagens)

**tabla-01-hero** · capa, 16:9

```
Wide 16:9 dramatic fitness photograph. An athletic Colombian man around 28, lean and defined (fit, not a bodybuilder), short dark hair, wearing a plain black fitted t-shirt and black shorts, is at the lowest point of a push-up with his hands gripping the two handles plugged into a black foldable push-up board on the dark wooden floor of a modern apartment living room at dusk. Camera at floor level, three-quarter front angle, his face focused and intense. Hard warm orange side light, deep charcoal shadows, light haze, visible sweat on arms. Energetic, aspirational mood. The push-up board must faithfully match the attached reference photo: a black foldable two-panel rectangular board with rows of round plug-in holes over color-coded tracks (blue, red, yellow and green bands crossing in X shapes), plus two detachable black push-up handles with blue foam grips. Do not redesign the product, do not add or remove parts. Photorealistic commercial photography, natural skin texture, realistic proportions. No text, no letters, no numbers, no logos, no watermarks, no brand names anywhere in the image.
```

**tabla-02-mujer** · galeria, 4:5

```
Vertical 4:5 dramatic fitness photograph. An athletic Colombian woman around 27, toned and strong, hair in a high ponytail, wearing a plain dark sports top and leggings, holds a high plank on a black foldable push-up board in a neighborhood gym with black rubber flooring. She looks straight ahead with a confident expression. Hard side light with an orange rim on her shoulders and arms, dark background with soft out-of-focus gym equipment, slight sweat sheen. Powerful and aspirational, tasteful, sport-editorial style. The push-up board must faithfully match the attached reference photo: a black foldable two-panel rectangular board with rows of round plug-in holes over color-coded tracks (blue, red, yellow and green bands crossing in X shapes), plus two detachable black push-up handles with blue foam grips. Do not redesign the product, do not add or remove parts. Photorealistic commercial photography, natural skin texture, realistic proportions. No text, no letters, no numbers, no logos, no watermarks, no brand names anywhere in the image.
```

**tabla-03-pareja** · seção de rotina, 16:9

```
Wide 16:9 energetic fitness photograph. Two athletic Colombian friends in their late twenties, a man and a woman, train side by side in a bright apartment living room in the early morning: he does a push-up on a black foldable push-up board, she stands beside him pulling a black resistance band with handles in a rowing motion. Both fit and attractive in plain dark training clothes, smiling slightly with effort. Strong directional sunlight through a window creating long shadows and warm highlights, dynamic composition, floor-level camera. The push-up board must faithfully match the attached reference photo: a black foldable two-panel rectangular board with rows of round plug-in holes over color-coded tracks (blue, red, yellow and green bands crossing in X shapes), plus two detachable black push-up handles with blue foam grips. Do not redesign the product, do not add or remove parts. Photorealistic commercial photography, natural skin texture, realistic proportions. No text, no letters, no numbers, no logos, no watermarks, no brand names anywhere in the image.
```

**tabla-04-manos** · macro, 1:1

```
Square 1:1 macro photograph. Close-up of two strong male hands with chalk dust gripping the blue foam grips of two black push-up handles plugged into the round holes of a black push-up board, color-coded blue, red, yellow and green tracks clearly visible around the handles. Veins and tendons visible on the forearms, shallow depth of field, hard warm orange light from the left, dark charcoal background, fine dust particles in the light. The push-up board must faithfully match the attached reference photo: a black foldable two-panel rectangular board with rows of round plug-in holes over color-coded tracks (blue, red, yellow and green bands crossing in X shapes), plus two detachable black push-up handles with blue foam grips. Do not redesign the product, do not add or remove parts. Photorealistic commercial photography, natural skin texture, realistic proportions. No text, no letters, no numbers, no logos, no watermarks, no brand names anywhere in the image.
```

### 4.3 Cubos (3 imagens)

**cubos-01-noche** · capa, 16:9

```
Wide 16:9 cinematic photograph of a competitive family game night in a Colombian home. Around a wooden dining table at night: a man and a woman in their thirties and two children aged about eight and ten, all leaning in, laughing and shouting with excitement. An adult hand and a child hand race to hit a white desk call bell with a blue base in the middle of the table, frozen mid-motion. On the table: small colorful face cubes being assembled into funny faces, square face cards, a white metal tin box, glasses of juice and a bowl of snacks. Warm low pendant light on the table, deep night-blue background, shallow depth of field, authentic joyful competition. The game must faithfully match the attached reference photo: small solid-color wooden cubes (blue, green, red, yellow) printed with cartoon eyes and mouths that combine into funny faces, square face cards with a white border and a colored background, a classic desk call bell with white dome and blue base and blue button, and a white rectangular metal tin box. Do not redesign the product, do not add or remove parts. Photorealistic commercial photography, natural skin texture, realistic proportions. No text, no letters, no numbers, no logos, no watermarks, no brand names anywhere in the image.
```

**cubos-02-close** · galeria e «Lo que llega», 1:1

```
Square 1:1 close-up product-in-use photograph on a warm wooden table at night. In the foreground, four small wooden cubes (two yellow on top of each other making one funny cartoon face with big eyes and a wide grin) next to a matching square face card; around them more blue, green and red face cubes, a fan of square face cards, and a white desk call bell with blue base slightly out of focus behind. Adult fingers gently rotate one cube. Warm lamp light, deep blue background bokeh, crisp detail on the printed faces. The game must faithfully match the attached reference photo: small solid-color wooden cubes (blue, green, red, yellow) printed with cartoon eyes and mouths that combine into funny faces, square face cards with a white border and a colored background, a classic desk call bell with white dome and blue base and blue button, and a white rectangular metal tin box. Do not redesign the product, do not add or remove parts. Photorealistic commercial photography, natural skin texture, realistic proportions. No text, no letters, no numbers, no logos, no watermarks, no brand names anywhere in the image.
```

**cubos-03-aula** · bloco «Para el aula y el consultorio», 16:9

```
Wide 16:9 bright daytime photograph in a tidy Colombian primary school classroom. A friendly teacher in her thirties sits at a low round table with three children aged six to eight; she holds up a square card showing a cartoon face while the children arrange small colorful face cubes to copy it, one child making the same facial expression. A white desk call bell with blue base sits on the table. Soft natural window light, calm and warm atmosphere, light cream and pastel tones, clean uncluttered background with shelves out of focus. Documentary, honest, not staged-looking. The game must faithfully match the attached reference photo: small solid-color wooden cubes (blue, green, red, yellow) printed with cartoon eyes and mouths that combine into funny faces, square face cards with a white border and a colored background, a classic desk call bell with white dome and blue base and blue button, and a white rectangular metal tin box. Do not redesign the product, do not add or remove parts. Photorealistic commercial photography, natural skin texture, realistic proportions. No text, no letters, no numbers, no logos, no watermarks, no brand names anywhere in the image.
```

### 4.4 Suporte (3 imagens)

**soporte-01-viaje** · capa, 16:9

```
Wide 16:9 cinematic photograph inside a clean family SUV on a Colombian mountain road at golden hour, camera between the front seats looking back. Two Colombian children in the back seat, a girl about eight and a boy about five in a booster seat, both wearing seat belts correctly, relaxed and smiling as they watch a tablet held at eye level by a black mount fixed to the rods of the front seat headrest. Green Andean mountains and warm sunset light through the windows, deep blue interior shadows, calm peaceful mood, tidy car. The tablet mount must faithfully match the attached reference photo: a matte black mount clamped onto the two metal rods of a car headrest, with a two-segment folding extendable arm and a spring-loaded clamp that grips the tablet on its top and bottom edges. Do not redesign the product, do not add or remove parts. Photorealistic commercial photography, natural skin texture, realistic proportions. No text, no letters, no numbers, no logos, no watermarks, no brand names anywhere in the image.
```

**soporte-02-close** · galeria e «Se instala en 3 pasos», 4:5

```
Vertical 4:5 detailed close-up photograph inside a parked car in daylight. A black tablet mount is clamped onto the two chrome metal rods of a light grey leather front-seat headrest; its two-segment folding arm is extended toward the camera and ends in a spring-loaded clamp gripping a tablet in landscape orientation with a blank dark screen. An adult hand adjusts the angle of the arm joint. Crisp focus on the clamp and hinge, soft natural light from the side window, clean neutral interior, shallow depth of field. The tablet mount must faithfully match the attached reference photo: a matte black mount clamped onto the two metal rods of a car headrest, with a two-segment folding extendable arm and a spring-loaded clamp that grips the tablet on its top and bottom edges. Do not redesign the product, do not add or remove parts. Photorealistic commercial photography, natural skin texture, realistic proportions. No text, no letters, no numbers, no logos, no watermarks, no brand names anywhere in the image.
```

**soporte-03-familia** · fechamento, 16:9

```
Wide 16:9 lifestyle photograph at a scenic roadside viewpoint in the Colombian coffee region at late afternoon. A family SUV is parked with the rear door open; a mother and father in their thirties stand beside it laughing, the father holding a thermos, while their two children aged about five and eight sit in the back seat with seat belts off because the car is parked, one of them pointing at a tablet held by a black mount on the front seat headrest. Rolling green hills, warm amber sunlight, relaxed road-trip atmosphere, natural candid moment. The tablet mount must faithfully match the attached reference photo: a matte black mount clamped onto the two metal rods of a car headrest, with a two-segment folding extendable arm and a spring-loaded clamp that grips the tablet on its top and bottom edges. Do not redesign the product, do not add or remove parts. Photorealistic commercial photography, natural skin texture, realistic proportions. No text, no letters, no numbers, no logos, no watermarks, no brand names anywhere in the image.
```

### 4.5 Fotos de produto para as faixas da home (12, fundo de estúdio claro, 1:1)

Quando houver foto do fornecedor do item, anexar e pedir fidelidade a ela; sem referência, a imagem serve só para a prévia e é trocada pela foto real antes de publicar.

**vit-01-bandas** · Kit de 5 bandas de resistencia

```
Clean e-commerce product photograph. A set of five flat loop resistance bands in five different solid colors (yellow, red, green, blue, black), neatly fanned out, with a small plain black mesh carry pouch beside them. Isolated product on a seamless very light warm-grey studio background (#F4F4F2), soft even softbox lighting, gentle natural contact shadow under the product, three-quarter front view, product centered and filling about 70% of the frame, sharp focus across the whole product, true-to-life colors. Square 1:1. No people, no hands, no props, no packaging text, no text, no letters, no logos, no watermarks. If a supplier reference photo is attached, match that exact product faithfully instead of inventing a design.
```

**vit-02-munequeras** · Muñequeras de levantamiento (par)

```
Clean e-commerce product photograph. A pair of black padded weightlifting wrist wraps with hook-and-loop closure and thumb loops, one lying flat and one rolled. Isolated product on a seamless very light warm-grey studio background (#F4F4F2), soft even softbox lighting, gentle natural contact shadow under the product, three-quarter front view, product centered and filling about 70% of the frame, sharp focus across the whole product, true-to-life colors. Square 1:1. No people, no hands, no props, no packaging text, no text, no letters, no logos, no watermarks. If a supplier reference photo is attached, match that exact product faithfully instead of inventing a design.
```

**vit-03-punteria** · Puntería con pelotas flotantes

```
Clean e-commerce product photograph. A floating ball shooting target toy game: a compact electric base with several small holes blowing air that keeps lightweight colorful foam balls hovering above it, with a toy foam dart blaster lying next to it. Isolated product on a seamless very light warm-grey studio background (#F4F4F2), soft even softbox lighting, gentle natural contact shadow under the product, three-quarter front view, product centered and filling about 70% of the frame, sharp focus across the whole product, true-to-life colors. Square 1:1. No people, no hands, no props, no packaging text, no text, no letters, no logos, no watermarks. If a supplier reference photo is attached, match that exact product faithfully instead of inventing a design.
```

**vit-04-aro** · Aro de baloncesto de puerta con contador

```
Clean e-commerce product photograph. An over-the-door mini basketball hoop with a clear backboard, orange rim, white net, an electronic score counter display at the top (display blank), and a small rubber mini basketball in front. Isolated product on a seamless very light warm-grey studio background (#F4F4F2), soft even softbox lighting, gentle natural contact shadow under the product, three-quarter front view, product centered and filling about 70% of the frame, sharp focus across the whole product, true-to-life colors. Square 1:1. No people, no hands, no props, no packaging text, no text, no letters, no logos, no watermarks. If a supplier reference photo is attached, match that exact product faithfully instead of inventing a design.
```

**vit-05-parasoles** · Parasoles térmicos para carro ×10

```
Clean e-commerce product photograph. A set of silver reflective insulating car window sunshade panels with black fabric edges, several panels stacked and two standing upright showing the quilted reflective surface. Isolated product on a seamless very light warm-grey studio background (#F4F4F2), soft even softbox lighting, gentle natural contact shadow under the product, three-quarter front view, product centered and filling about 70% of the frame, sharp focus across the whole product, true-to-life colors. Square 1:1. No people, no hands, no props, no packaging text, no text, no letters, no logos, no watermarks. If a supplier reference photo is attached, match that exact product faithfully instead of inventing a design.
```

**vit-06-gorras** · Organizador de gorras de pared

```
Clean e-commerce product photograph. A wall-mounted baseball cap organizer rack holding ten plain solid-color baseball caps (no logos) in a vertical row, shown mounted on a plain light wall section. Isolated product on a seamless very light warm-grey studio background (#F4F4F2), soft even softbox lighting, gentle natural contact shadow under the product, three-quarter front view, product centered and filling about 70% of the frame, sharp focus across the whole product, true-to-life colors. Square 1:1. No people, no hands, no props, no packaging text, no text, no letters, no logos, no watermarks. If a supplier reference photo is attached, match that exact product faithfully instead of inventing a design.
```

**vit-07-bandeja** · Bandeja plegable para sofá

```
Clean e-commerce product photograph. A foldable bamboo sofa armrest tray table that wraps over a couch arm, shown draped over a light grey sofa armrest section, holding a plain white mug. Isolated product on a seamless very light warm-grey studio background (#F4F4F2), soft even softbox lighting, gentle natural contact shadow under the product, three-quarter front view, product centered and filling about 70% of the frame, sharp focus across the whole product, true-to-life colors. Square 1:1. No people, no hands, no props, no packaging text, no text, no letters, no logos, no watermarks. If a supplier reference photo is attached, match that exact product faithfully instead of inventing a design.
```

**vit-08-zapatero** · Zapatero con cubierta antipolvo

```
Clean e-commerce product photograph. A tall narrow multi-tier shoe rack with a grey non-woven dustproof fabric cover, front zipper half open showing neatly arranged plain shoes on the shelves. Isolated product on a seamless very light warm-grey studio background (#F4F4F2), soft even softbox lighting, gentle natural contact shadow under the product, three-quarter front view, product centered and filling about 70% of the frame, sharp focus across the whole product, true-to-life colors. Square 1:1. No people, no hands, no props, no packaging text, no text, no letters, no logos, no watermarks. If a supplier reference photo is attached, match that exact product faithfully instead of inventing a design.
```

**vit-09-tabla-acero** · Tabla de corte de acero 30×40

```
Clean e-commerce product photograph. A rectangular brushed stainless steel cutting board with rounded corners and a hanging hole, lying at a slight angle with a soft reflection on its surface. Isolated product on a seamless very light warm-grey studio background (#F4F4F2), soft even softbox lighting, gentle natural contact shadow under the product, three-quarter front view, product centered and filling about 70% of the frame, sharp focus across the whole product, true-to-life colors. Square 1:1. No people, no hands, no props, no packaging text, no text, no letters, no logos, no watermarks. If a supplier reference photo is attached, match that exact product faithfully instead of inventing a design.
```

**vit-10-lonchera** · Lonchera de acero inoxidable

```
Clean e-commerce product photograph. A rectangular stainless steel lunch box with inner compartments and a lid with side latches, lid placed beside it, empty and clean. Isolated product on a seamless very light warm-grey studio background (#F4F4F2), soft even softbox lighting, gentle natural contact shadow under the product, three-quarter front view, product centered and filling about 70% of the frame, sharp focus across the whole product, true-to-life colors. Square 1:1. No people, no hands, no props, no packaging text, no text, no letters, no logos, no watermarks. If a supplier reference photo is attached, match that exact product faithfully instead of inventing a design.
```

**vit-11-ducha** · Cabezal de ducha de alta presión

```
Clean e-commerce product photograph. A handheld high-pressure shower head with a chrome handle and a round face with many fine nozzles, lying diagonally with a coiled chrome hose behind it. Isolated product on a seamless very light warm-grey studio background (#F4F4F2), soft even softbox lighting, gentle natural contact shadow under the product, three-quarter front view, product centered and filling about 70% of the frame, sharp focus across the whole product, true-to-life colors. Square 1:1. No people, no hands, no props, no packaging text, no text, no letters, no logos, no watermarks. If a supplier reference photo is attached, match that exact product faithfully instead of inventing a design.
```

**vit-12-almohadas** · Almohada cervical ×2

```
Clean e-commerce product photograph. Two white contoured memory foam cervical pillows with a wave ergonomic shape, one stacked partly on the other, with soft knitted white covers. Isolated product on a seamless very light warm-grey studio background (#F4F4F2), soft even softbox lighting, gentle natural contact shadow under the product, three-quarter front view, product centered and filling about 70% of the frame, sharp focus across the whole product, true-to-life colors. Square 1:1. No people, no hands, no props, no packaging text, no text, no letters, no logos, no watermarks. If a supplier reference photo is attached, match that exact product faithfully instead of inventing a design.
```

## 5. Riscos e o que validar

- Nome: nenhuma das três foi checada na SIC (classe 35) nem no RUES. A checagem feita foi busca na web e DNS em 19/12/2026. Antes de aprovar: SIC, RUES, Instagram, TikTok e compra do domínio.
- «Todero» pode ler como ferragem ou serviço de reparo. Validar com 5 a 10 pessoas na Colômbia mostrando o logotipo e a capa com fitness, jogo e carro.
- Parecer grande sem ser: o formato Mercado Livre com 3 produtos reais fica vazio. A home precisa de pelo menos 20 a 25 itens ativos ou as faixas além das três primeiras ficam como «Próximamente» sem data. Não exibir produto que não se pode despachar.
- Os 25 itens do portfólio têm preço de vitrine de concorrente, não custo nosso. Cada um precisa de custo na Drop Latam, estoque e conta de margem antes de entrar. Vários (muñequeras, deflector, bandeja) não pagam um frete sozinhos.
- Carrinho misto: cada fornecedor é um pacote, um frete e um pagamento na porta. O carrinho precisa mostrar «Paquete 1 de 2» e o valor de cada um; desconto cruzado entre pacotes destrói a margem. Confirmar como o Releasit trata isso.
- Cubos: um jogo sozinho deixa margem de COP 7.620 e não paga mídia. O estoque da Dropmarket a 18.200 era de 72 unidades; a 23.770 (Tendex) a margem de um jogo cai para cerca de COP 4.280. Fechar fornecedor e quantidade antes de anunciar.
- Tábua: confirmar se o lote da Cubimart a 24.000 traz as 2 bandas e as almofadas; sem elas mudam título, fotos e preço. Peso máximo e medidas só com amostra.
- Suporte: 92 unidades na Martventas. Faixa de 4,7 a 11 polegadas, distância entre varillas e firmeza em via real são do anúncio do concorrente; sem amostra testada o checador não pode ir ao ar.
- Fitness aspiracional sem promessa: as fotos de gente em forma são ambientação, não resultado. Manter fora antes e depois, medidas de corpo e frases de transformação; a política da Meta para anúncios de fitness também barra isso.
- Crianças em imagem gerada: sempre com cinto e cadeirinha, sem rosto de criança real, e marcadas como ambientação. Nenhuma cena pode virar depoimento.
- «Envío gratis», prazo, cambios, garantia e «revisa antes de pagar»: nada disso vai ao ar sem a regra real da transportadora e da Dropi. Os textos estão com [CONFIRMAR].
- Jogo 3D e 3D do suporte em celular de entrada: medir peso e quadros em aparelho simples; ter a alternativa em CSS 3D ou sequência de fotos.
- Fontes: Big Shoulders Display, Chivo, Unbounded, Hanken Grotesk, Anybody e Instrument Sans existem no Google Fonts (conferido em 19/12/2026) e cobrem ñ, ¡ e ¿ (Latin-1). Conferir os pesos e o desenho do «ñ» na prévia.
- Sazonalidade: os três produtos estavam em alta em dezembro (presente, Ano Novo, viagem de férias). Medir de novo em janeiro antes de escalar.

## Fontes da checagem de nome

- Busca na web em 19/12/2026 por «Todero», «Atino» e «Sirve» como loja ou marca na Colômbia; consulta de DNS dos domínios .co, .com.co e .com; leitura do título de atino.com.co.
- «Guacal» foi cogitado e descartado: na Colômbia a palavra é usada para a caixa de transporte de mascotas ([Mercado Libre](https://listado.mercadolibre.com.co/guacal-iata), [Homecenter](https://www.homecenter.com.co/homecenter-co/k/guacal-para-perro)).
- Existência das seis famílias tipográficas conferida no Google Fonts em 19/12/2026.
