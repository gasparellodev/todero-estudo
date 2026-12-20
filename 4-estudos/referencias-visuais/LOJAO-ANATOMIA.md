# Lojão: anatomia da home (formato Mercado Livre) e molde de página de produto

Data: 19/12/2026. Pesquisa visual de leitura em sites públicos.

## Aviso de método (ler primeiro)

- **Atualização 20/12/2026: a seção (a) foi medida ao vivo no Chrome (ver abaixo).** O texto a seguir descreve o que ocorreu antes: mercadolibre.com.co e .mx devolveram HTTP 403 ("Hubo un error accediendo a esta pagina")** no navegador embutido, em home e /ofertas. **amazon.com foi bloqueado pela ferramenta** ("Claude cannot access this site"). Não contornei.
- A seção (a) agora está medida (20/12), mas é um retrato de uma home em campanha de Natal; o miolo varia por data.
- **Medido ao vivo:** Falabella Colômbia (1440 px) e as páginas de produto da parte 2 (Tonal, Exploding Kittens, Yoto, Peak Design, Therabody). Falabella no celular e Gymshark/Bowflex/Hydrow não foram vistos (404/redirecionamento); ficam como pendência.

---

## (a) Anatomia da home do Mercado Livre Colômbia (medido ao vivo em 20/12/2026 no Chrome)

Fonte: mercadolibre.com.co, janela de 1408 px de viewport, altura total da página 4.310 px. **Atenção: a home estava em takeover de campanha de Natal ("12 12 navidad", H1 oculto)**, então o miolo é de banners de campanha; o esqueleto (cabeçalho, carrossel, grade de cartões de produto, marcas, rodapé) é o fixo. Janela do Chrome não passou de 500 px de largura (viewport seguiu em 1408), então **o celular NÃO foi medido** (ver nota ao fim). Cookies: banner fixo no rodapé ("Aceptar cookies" / "Configurar cookies"), não aceitei.

**Geral:** fundo branco no corpo, com **degradê de campanha** atrás dos blocos (vermelho no topo que vira creme/branco). Conteúdo numa coluna de **1184 px, centrada (x 112 a 1296)**. Fonte **Proxima Nova** (fallback -apple-system, Roboto, Arial). Gap padrão entre tiles e cartões **16 px**. Raio dos tiles/banners **6 px**. Texto: preto a 90% (rgba 0,0,0,.9), secundário a 55%.

Blocos, de cima para baixo (y = posição na página):
1. **Cabeçalho amarelo #FFE600, 100 px, largura total, sem sombra.** Linha 1: logo 134x~39 à esquerda, **busca 588x40 (x 296), raio 2 px**, placeholder "Buscar productos, marcas y más…", lupa à direita; à direita um **banner "Meli+ Disfruta tus beneficios" (~325x39)**. Linha 2: "Ingresa tu ubicación" com pino; links 14 px: Categorías (dropdown), Ofertas, Cupones, Supermercado (selo "NUEVO"), Moda, Vender, Ayuda/PQR; à direita Crea tu cuenta, Ingresa, Mis compras, carrinho. Abaixo, uma faixa de ~68 px com a **contagem regressiva** ("Los regalos te llegan: 04 Días 02:24:13") em vermelho-escuro sobre amarelo claro.
2. **Carrossel de banners, 1408x340 (y 168), largura total, 8 slides**, imagens de **1920x500** com corte central (object-fit), troca automática, **bolinhas pequenas embaixo ao centro**, sem setas visíveis em repouso. Uma faixa de texto animada ("TE LLEGAN ANTES DE NAVIDAD") sobre o topo do banner.
3. **4 tiles de categoria de campanha, 284x284 (y 516), gap 16:** "Juguetería 40% OFF", "Celulares 40% OFF", "Tenis 50% OFF", "TV y audio 50% OFF"; fundo amarelo, título 24 px vermelho-escuro, foto do produto recortada à direita e **mini-etiqueta branca com nome, preço antigo riscado e preço (ex.: $359.940) dentro do tile**. Esses tiles **não sobrepõem o carrossel**: começam depois dele (o tile 284 se encaixa abaixo, y 516, o carrossel acaba em 508).
4. **2 faixas "Regalos hasta $39.900" e "Regalos hasta $199.900"** (584x73 cada, 2 colunas, y 816), texto grande vermelho sobre fundo creme: atalho por faixa de preço.
5. **Título de seção em faixa, 1184x99, y 905:** "Encuentra el regalo para todos" (amarela, texto vinho 34 px bold). Em seguida **4 tiles 284x142** (Moda para ellos/ellas, Electro, Accesorios, "hasta 50% OFF"), e **2 tiles largos 584x165** (Belleza, Perfumes "hasta 35% OFF").
6. Mais 3 faixas-título coloridas de 99 px, cada uma com 4 tiles de 284x142 (e uma linha de 8): **"Lo que los niños quieren" (verde, tiles verdes: Carros y motos eléctricas 60%, Muñecos, Regalo prometido, Hobbies)**, **"Tecnología para dar" (vermelho, tiles vermelhos: Tablets/Gaming "12 cuotas 0% interés", Smartwatches)**, e uma linha de tiles creme "Regalos premium / Mascota / Virales / San Victorino". **Cada seção ganha sua cor** (amarelo, verde, vermelho) e o formato se repete: faixa-título 99 px + 4 tiles 142 px.
7. **Carrossel de categorias com círculos/quadrados de 117x117 (y 2062), 8 itens visíveis, legenda embaixo** (Muebles y colchones, Deportes, Accesorios de motos, Herramientas, Movilidad, Cocina, Suplementos, Accesorios de carros), gap 16.
8. **"Tus marcas favoritas con más descuento" (título 18 px semibold, centrado):** 8 cartões de marca **93x93**, logo sobre cinza claro + **tarja vermelha embaixo "HASTA 45% OFF"**.
9. **2 banners de parceria/branding 584x292** (y 2402): Bancolombia + Puntos, e ação solidária "Envíos de ilusión".
10. **Faixa de fechamento 1184x99** ("Liquidación de fin de año", vermelha, texto amarelo) + link "Términos y condiciones" azul centrado.
11. **Faixa de produtos reais: "Tus regalos de navidad hasta 55% OFF" (h2 24 px, 600) + link azul "Ver más >" ao lado do título (não à direita) (y 2896). Grade de cartões: 6 por linha, 2 linhas visíveis (12 cartões), gap 16.** O módulo é grade (no desktop mostrou 2 linhas de 6), não carrossel de uma linha.
12. **"Productos más buscados" (h3 em y 3843)**, **"Buscar productos por letra inicial" (A a Z, y 3985)** e bloco de texto SEO **"Más información" (h2, y 4151)**: links de texto, fundo branco.
13. **Rodapé branco, ~159 px**, enxuto (links legais, endereço), sem colunas pesadas.

**Cartão de produto (poly-card), medido:**
- **Largura 184 px, altura ~397 px** (até ~420 com cupom). Fundo branco, **sem borda, sombra 0 1px 2px rgba(0,0,0,.12)**, raio 6 px, padding interno 16 px.
- **Imagem 184x184** (largura total do cartão, topo com cantos 6/6/0/0), fundo da foto **cinza muito claro** (produto isolado, sem moldura).
- **Etiqueta sobre a foto, canto inferior esquerdo:** "MÁS VENDIDO" (laranja #FF7733, texto branco 10 px/600, caixa alta, raio 0) ou "OFERTA IMPERDIBLE" (azul).
- **Nome:** 14 px, peso 400, cor rgba(0,0,0,.9), **2 linhas** com reticências (h3 sem negrito visível).
- **Preço antigo riscado:** 12 px, cinza (rgba 0,0,0,.55), acima do preço atual.
- **Preço atual:** **24 px, peso 400**, preto 90%, formato "$ 699.900" (COP, sem centavos, ponto como milhar).
- **Desconto:** selo "41% OFF" **verde #00A650, texto branco 14 px/600, raio 2 px**, ao lado ou sob o preço.
- **Parcelas:** "6 cuotas de $ 116.650 con 0% interés" em **verde #00A650 14 px**.
- **Frete:** "Envío gratis" 14 px/600 verde, com logo itálico **"FULL" (raio)**; sem frete: sem a linha.
- **Cupom opcional:** chip azul-claro "$ 2.899.900 con Cupón".
- Sem estrelas e sem botão de comprar na home. Cartão inteiro é clicável.
- Setas de carrossel: 32 px, círculo branco.

**Cores medidas:** amarelo do cabeçalho **#FFE600**; verde de desconto/frete **#00A650**; laranja de selo **#FF7733**; azul de link **#3483FA** (links "Ver más", "Términos"); texto rgba(0,0,0,.9) e .55; fundo dos tiles da campanha amarelo/vinho/verde/vermelho (cores da campanha, mudam por data).

**Celular (390 px): não medido** (o Chrome limitou a janela a 500 px e o viewport não mudou). Valor de memória, a conferir: cabeçalho compacto com busca larga, carrossel mais baixo com swipe, faixas de cartões rolando de lado com o 3º cortado, barra inferior fixa no app. Pendência: medir com emulação de dispositivo.

**Lições para o nosso lojão:** (1) **a home do ML é majoritariamente banner/tile de campanha, com preço dentro da arte, em 4 colunas de 284 px**, e só no fim a grade de produtos; (2) **cada seção tem uma cor e uma faixa-título de 99 px**, o que dá "vários universos" na mesma página; (3) **cartão de produto é enxuto: 184 px, foto, nome 2 linhas, preço 24 px, % OFF verde, frete verde**; (4) **cabeçalho amarelo + faixa de contagem regressiva** dá urgência sem poluir; (5) container de **1184 px** e gap **16 px**, raio 6 px.


## Falabella Colômbia (medido ao vivo, 1440 px)

- Faixa de cabeçalho: busca, "Ingresa tu ubicación", Mi cuenta, carrinho; sob ele uma tira de abas (Regalables, 0% interés, Compra con puntos).
- **Banner único de 1440x360 px (4:1)**, carrossel de 4 slides; arte temática de Natal com copy curto ("Lo último te llega primero antes de Navidad") + botão rosa.
- **Mosaico de tiles de campanha**, não carrossel de produtos: tiles de ~311x400 px e 634x400 px (o dobro) em grades de 4 colunas, 400 px de altura, gap ~12 px, começa a ~480 px do topo. Cada tile é uma arte editorial com **preço dentro da imagem** (ex.: "Audífonos JBL $84.900", "Desde $59.990"), selo de desconto ("30% dto.", "50% dto.", "Cupón 15%") e tiles largos para a campanha principal. Linhas depois: tiles 312x402 repetidos em 4 colunas por muitas fileiras (altura total da página ~7.500 px).
- Blocos de texto: "Mejores categorías" (13 itens), "Favoritos", "Tendencias", marcas (Adidas, Asics, Apple, Bose...). Tipografia Lato.
- **O que faz melhor que o ML:** mosaico editorial com grande apelo visual e hierarquia (tiles de 2 larguras); preço e % dentro da arte; faixa de benefícios (0% interés) logo no topo; menos poluição por cartão. **Pior:** cabeçalho/CSS carregou devagar (faixa sem estilo por alguns segundos), sem cartões de produto reais acima da dobra.
- **Amazon:** bloqueado, não observado. Referência de memória (não verificada): cartões 4x1 de categoria com 4 miniaturas, banner com gradiente que desce para cartões, faixas de "Recomendado para você". Conferir depois.

---

## (b) Especificação da NOSSA home (inspirada no ML, identidade própria, contra-entrega Colômbia)

Mantém a lógica do ML (cabeçalho forte, banner, atalhos, muitas faixas de produto, categorias, confiança) mas com **identidade própria**: não usar amarelo nem azul do ML. Sugestão: cabeçalho em **cor-assinatura própria** (decidir na fase de marca; ex.: coral/laranja quente ou verde-profundo) + neutros. Moeda COP, sem parcelamento.

Largura útil 1200 px centrada (ML mede 1184), fundo #F5F5F7, blocos brancos, raio 8 px (ML usa 6), gap entre blocos 24 px, entre cartões 16 px (ML mede 16). Ajuste 20/12 pós-medição do ML: a home real é majoritariamente tiles de campanha (4 colunas de 284x284 e 284x142, com preço dentro da arte e faixas-título de 99 px, cada seção com sua cor) e só depois a grade de produtos (6 por linha); os atalhos NÃO sobrepõem o carrossel. Texto base 15 px, títulos de faixa 22 px semibold, preço 22 a 24 px bold.

1. **Barra de utilidade (32 px):** "Pagas al recibir en tu puerta · Envío a toda Colombia · Cambios fáciles" + WhatsApp. (Substitui "cuotas".)
2. **Cabeçalho (2 linhas, ~104 px):** logo, busca de 600 px com placeholder "Busca juegos, ejercicio, viaje...", localização "Enviar a [ciudad]" (define prazo e disponibilidade do contra-entrega), conta, pedidos ("Rastrea tu pedido"), carrinho com contador. Linha 2: Categorías (mega-menu), Ofertas del día, Fitness, Juegos y familia, Viajes y auto, Hogar, Tecnología, Ayuda.
3. **Carrossel (1240x360 px desktop; 390x200 mobile), 4 slides:** cada slide é a campanha de um público (fitness, jogo, viagem, oferta geral), com fotografia real de pessoas, 1 frase (máx. 6 palavras) e 1 botão. Autoplay 6 s, pausa no hover, barra de progresso.
4. **4 cartões de atalho sobrepostos ao banner (~295x170 px):** "Paga al recibir", "Envío a todo el país", "Cambios sin drama", "Rastrea tu pedido". Cada um com ícone, 1 linha e link. Mobile: faixa horizontal rolável.
5. **Compre por necessidade (6 círculos de 88 px, rolagem no celular):** Moverte (fitness), Jugar en familia, Viajar con niños, Casa, Tecnología, Regalos.
6. **Oferta del día (bloco com contador, 5 cartões):** 1 destaque (300 px) + 4 cartões; selo "-X%" e barra "Quedan N unidades".
7. **Faixa de produto "Lo más vendido" (6 cartões visíveis, desktop; 2,3 no celular).**
8. **Banners duplos de campanha (2 colunas, 610x220 px):** um aponta para a loja fitness, outro para a de jogos; cada um com foto do público.
9. **Faixa por vertical** (uma para cada: Fitness, Juegos, Viajes con niños), com título, foto-capa de 300 px à esquerda e 4 cartões à direita: faz a home "parecer vários universos" sem virar loja única infantil.
10. **Grade de categorias (cartões 2x2 com 4 miniaturas, 4 por linha, 295x300 px).**
11. **Faixa "Lo que dicen nuestros clientes" (só reviews reais; vazia até existirem; ver regra: nunca inventar).**
12. **Confiança (4 colunas):** Paga al recibir, Garantía/cambio, Soporte por WhatsApp, Seguimiento del envío.
13. **Faixa "Vistos recientemente" + "Recomendados para ti" (localStorage).**
14. **Rodapé:** 4 colunas (Compra, Ayuda, Empresa, Legal), razão social/NIT, políticas, WhatsApp, selos de contra-entrega, e-mail; barra inferior com direitos.

**Cartão de produto (nosso; o do ML mede 184x397, imagem 184, preço 24 px/400, selo % verde #00A650 raio 2 px, sem botão):** 200 a 220 px de largura (mobile ~170 px), imagem 1:1 de 220 px com fundo branco ou ambientada, segunda imagem no hover, preço 22 px COP "$89.900", preço antigo riscado só se real, "-X%" verde, selo **"Pagas al recibir"** (sempre), **"Envío gratis"** se aplicável, nome 2 linhas 14 px, estrelas só com reviews reais, botão "Agregar" aparece no hover (no celular, botão compacto sempre visível). Raio 10 px, borda 1 px #EEE, sombra no hover.

**Celular:** busca fixa em largura total; barra inferior fixa (Inicio, Categorías, Ofertas, Pedidos, Carrito); faixas de produto rolam de lado com o 3º cartão cortado; sem mega-menu (gaveta lateral).

---

## (c) Molde da página de produto moderna

Referências vistas ao vivo: **Tonal 2** (tonal.com/products/tonal-2), **Exploding Kittens** (explodingkittens.com/products/exploding-kittens-original-edition), **Yoto Player 4** (us.yotoplay.com/players/yoto-player-4), **Peak Design Mobile Tripod** (peakdesign.com/products/mobile-tripod), **Therabody Theragun Prime Plus** (therabody.com/products/theragun-prime-plus). Tentativas com 404/redirecionamento: Gymshark, Bowflex, Hydrow.

**Observado:**
- **Tonal 2:** migalhas, galeria à esquerda (~50% da largura) com 7 miniaturas e contador "01 / 07", foto ambientada (sala real, pessoa treinando); caixa de compra à direita: título 40 px, estrelas + "4,6 Trustpilot, 985+ reviews", frase de uma linha, seletor Comprar/Alugar, preço **$3.436** com antigo riscado **$4.295** e selo verde "SAVE 20%", financiamento ("$96/mo") discreto, seleção de bundle em radio com preço adicional, depois seções: "110-patent smart. 250-pound strong", "Your strength journey, fully equipped", "A full gym on your wall", "The people have spoken" (reviews), FAQ, acessórios, CTA final. Efeito a copiar: **bundle como radio cards que atualizam o preço**.
- **Exploding Kittens:** fundo de cor chapada laranja, título gigante em caixa alta, selo "BESTSELLER" inclinado, copy bem-humorada; seções: "O que tem na caixa", **vídeo "Quem lê regra é o pior: assista"**, guia rápido em passos, "coisas que você deve saber", prova social ("recorde do Kickstarter"), "Você também pode gostar". Preço $19,99; frete grátis a partir de $40 na faixa superior. Efeito: **página com a personalidade do produto, vídeo de como jogar**.
- **Yoto Player 4:** sticky bar no topo com preço ($149,99) e "Add to cart" ao rolar; seções "Take a closer look", "Meet the Yoto Player", "What's included?", "Technical specifications", "Bestsellers/Trending", FAQ "Questions? We're all ears" (copy de voz própria). Efeito: **barra de compra grudada**.
- **Peak Design Mobile Tripod:** galeria em grade 2 colunas de imagens (sem carrossel), seletor de cor em quadrados, preço $79,95, estrelas 4,7 (338), faixa "Garantia vitalícia · 30 dias para devoluções"; seções: descrição, specs, materiais e sustentabilidade, "o que vem na caixa". Para viagem/carro: **foto de uso real + specs limpas + garantia explícita**.
- **Therabody Theragun Prime Plus:** galeria com miniaturas verticais + vídeo, selo "Sale", **$329,99 riscado $429,99**, selos de confiança (FDA, 1 ano de garantia), código promocional com prazo, "Compare Prime Plus e Prime" (tabela), "O que dizem os especialistas", add-ons. Efeito: **tabela comparativa e selos de confiança logo na caixa de compra**.

### Molde recomendado (desktop 1240 px; mobile 1 coluna)

**Primeira dobra**
1. Migalhas pequenas.
2. **Galeria (coluna esquerda 58%, ~700 px):** foto principal ambientada 1:1 ou 4:5, 7 a 9 miniaturas (vídeo de uso na 2ª posição, medidas, o que vem na caixa); zoom no hover; no celular, swipe com contador.
3. **Caixa de compra (direita 42%, sticky):** nome (32 a 36 px), 1 frase de benefício, estrelas **só reais**, preço 36 px com antigo riscado e % se real; **seletor de ofertas em radio cards (1 / 2 / 3 unidades, com economia)**; selo "Pagas al recibir"; botão grande "Pedir ahora, pago al recibir" (fixo no rodapé no celular); linha de entrega ("Llega entre X y Y a [ciudad]"); 3 ícones: contra-entrega, troca, soporte WhatsApp.
4. Faixa de 3 a 4 benefícios curtos.

**Seções abaixo (ordem)**
1. Cena de uso em tela larga (foto/vídeo de pessoas usando) + frase-promessa.
2. 3 a 4 benefícios em blocos alternados foto/texto.
3. Vídeo curto (autoplay mudo, em loop) de uso.
4. Como funciona (3 passos) e/ou o que vem na caixa.
5. Medidas e especificações (tabela + ilustração com cotas).
6. Comparativo (nós vs alternativa).
7. Reviews reais (nunca inventadas; se não houver, mostrar "Sé de los primeros" e a garantia).
8. FAQ (entrega, contra-entrega, troca, uso).
9. Garantia e troca.
10. Quem comprou também / vistos recentemente.
11. CTA final repetindo a caixa de compra; sticky bar de preço ao rolar (como Yoto).

### Variações por ângulo

- **Fitness (tábua de flexões):** fotos de pessoas com físico em dia, luz dura e dramática, fundo escuro ou tom grafite, tipografia condensada em caixa alta, **vídeo de treino em loop na galeria**, seção "programa/ejercicios" (grade com 8 a 12 variações de flexão), antes/depois **só com permissão e real**, comparativo de músculos trabalhados, selo "Entrena en casa". Preço com oferta 1/2 (par para dupla).
- **Jogo (cubos das emoções):** cores vivas, formas arredondadas, personalidade como Exploding Kittens, **vídeo "como jogar" em 30 s**, "o que vem na caixa", idades e nº de jogadores em ícones, benefício para pais (ensina emoções), cenas de família real jogando, ofertas de presente (kit + cartão).
- **Viagem de carro (suporte de tablet):** tom calmo e prático, foto no banco traseiro com crianças e tablet fixo, **compatibilidade (tamanhos de tablet, modelos de carro)** em destaque, ilustração de instalação em 3 passos, medidas e ajuste, segurança (não bloqueia airbag, cinto), garantia à la Peak Design, frase "viagem sem briga".

---

## (d) 10 detalhes de acabamento que separam loja grande de template de dropshipping

1. **Fotografia coerente:** mesma luz, mesmo tratamento e mesma proporção em todo o catálogo; sem imagens de fornecedor com marca d'água ou chinês no fundo.
2. **Tipografia e escala de espaçamento únicas** (2 famílias, escala 4/8 px); nada de fonte padrão do tema.
3. **Preço honesto:** preço "antigo" só quando já foi praticado; sem contadores falsos nem "só restam 3" fixos (inventário real).
4. **Microinterações curtas:** hover com 2ª foto, botão que muda de estado ao adicionar, mini-carrinho lateral (drawer), skeleton nas imagens, 150 a 250 ms de transição.
5. **Busca que funciona:** autocompletar com imagem, categorias e produto; correção de erro de digitação; sem resultados = sugestão.
6. **Contra-entrega explicada com cuidado:** checkout em 1 tela (nome, celular, cidade, endereço, referência), confirmação por WhatsApp, janela de entrega visível, "revisa antes de pagar".
7. **Páginas de política reais:** troca, envio, privacidade, termos, NIT/razão social, endereço e contato humano; rodapé que parece empresa.
8. **Estados vazios, 404 e carregamento desenhados** (copy com a voz da marca), e-mails/WhatsApp de pedido com a identidade da loja.
9. **Velocidade e acessibilidade:** imagens WebP/AVIF com tamanhos responsivos, LCP < 2,5 s no 4G, contraste AA, foco visível, tamanhos de toque de 44 px.
10. **Reviews e prova social reais** com data, cidade e foto do cliente; nada de nomes e fotos de banco de imagem. Sem reviews ainda: mostrar garantia e "Sé el primero" em vez de inventar.

---

## Pendências

- Medir a home do ML no celular real (emulação de dispositivo): a janela do Chrome não encolheu abaixo de 500 px. Amazon ainda não observada.
- Ver Falabella no celular (390 px).
- Páginas de equipamento fitness que falharam (Bowflex, Hydrow, Gymshark): buscar URLs corretas.
- Decidir a cor-assinatura e a tipografia da marca antes de aplicar as medidas acima.
