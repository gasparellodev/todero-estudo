# Brief · loja de família e casa (Colômbia, pagamento na entrega) · 19/12/2026

## O que o Vinícius pediu (palavras dele, resumidas)
- Uma **loja geral de e-commerce** de produtos para **família e casa** ("pra casa, brincadeira, jogo, de tudo, produtos feitos pra família"), com **categorias**, cara de e-commerce de verdade: home, páginas de categoria, página de produto, **carrinho** para somar itens e estimular gasto maior.
- A loja recebe vários produtos ao longo do tempo; vamos subindo e validando. Cada página de produto aproveita a particularidade do produto.
- Começar por **três páginas de produto**: **Cubos das emoções** (jogo de família, página **bem imersiva**, que gere desejo, "faça sentido com o jogo"), **Tábua de flexões** e **Suporte de tablet para carro**.
- Mesmo ângulo e copy dos concorrentes como base, melhorando em pontos estratégicos; página mais interativa, bonita, com cor. "Objetiva, mas acolhedora", "pouca balela", e no produto "destruir no sentido bom". Pensar gatilhos de cor, chamadas, copy, oferta.
- Portfólio pré-montado: olhar os produtos mais vendidos das lojas concorrentes, para ter base de catálogo e categorias desde o início.
- "Faça o melhor e-commerce da sua vida."

## Mercado e operação
- Colômbia, **espanhol colombiano** em todo texto da loja. Pagamento contra entrega (COD), fornecedor Drop Latam (Dropi), Shopify + formulário Releasit no modelo da Casa Lumi. Nesta fase é **protótipo navegável** (HTML/CSS/JS), para aprovar estrutura, visual e oferta; depois vira tema Shopify.
- Frete com recaudo de COP 21 a 28 mil por pedido. Margem por pedido despachado: otimista 75% entregues, recusa = 1 frete; conservador 60%, recusa = 2 fretes. Teto de mídia = 70% da margem conservadora.

## Os três produtos (dados reais)
| Produto | Custo Drop Latam | Oferta do concorrente | Margem conservadora | Concorrente |
|---|---:|---|---:|---|
| Cubos das emoções | 18.200 (Dropmarket, ids 1892399 e 1628082) · 23.770 Tendex 1186714 · 25.000 GGP 1858529 | 1 por 79.900 · 2 por 116.800 · brindes | 7.620 (1) · 17.440 (2) | viveonlinenow.com/products/juego-emociones-cubos-campana |
| Tábua de flexões | 24.000 Cubimart 2200223 · 25.915 La Bodeguita China 1713701 (2.325 un.) | 109.900 com bandas e e-book | 19.340 | bonarellis.com/products/titanpush-fb |
| Suporte tablet carro | 20.000 Martventas 2073993 (92 un.) | 1 por 89.900 · 2 por 119.900 | 11.840 (1) · 16.440 (2) | entregandobrand.com/products/soporte-tablet-para-carro |

Fichas completas (copy dos anúncios, análise vídeo a vídeo, página do concorrente, dúvidas): `https://github.com/gasparellodev/todero-estudo/blob/main/3-pesquisa-adminer/garimpo-2/%3CJuego-Cubos-Emociones%7CTabla-Flexiones%7CSoporte-Tablet-Carro%3E/ficha.md`, print da página `pagina-*.png`, criativos `C0*.mp4/jpg`. Síntese: `https://github.com/gasparellodev/todero-estudo/blob/main/3-pesquisa-adminer/garimpo-2/SINTESE.md`. Custos: `~/Projects/garimpo-nova-loja/CUSTOS-GARIMPO-2-2026-12-19.md`.

## Nosso padrão (obrigatório)
- Estrutura de página de produto da Casa Lumi (padrão Santori): compra com galeria e ofertas por quantidade primeiro; depois prova/antes e depois, usos, ficha, como pedir (pago contra entrega), perguntas, CTA. Docs: `~/Projects/gasplab-base/gasplab/80-clientes/casa-lumi-loja-e-tema.md` e `casa-lumi-marca-e-regras.md`; protótipo antigo e especificações em `~/Projects/loja-natal-latam/docs/PAGINA-ESPETACULO.md` e `docs/EXPERIENCIA-JUEGO.md`.
- **Honestidade (regra da Casa Lumi):** sem preço riscado nem "antes", sem "compra 1 lleva 2", sem avaliação ou depoimento inventado, sem contador falso nem "poco stock", prazo só real, especificação só a confirmada pelo fornecedor, nenhuma promessa terapêutica (cubos), de resultado corporal (tábua) ou de segurança veicular não comprovada (suporte). Comparação permitida: a do próprio pedido ("2 por COP 116.800, COP 58.400 cada uno"). Cena gerada por IA é ambientação.
- **Régua visual do Vinícius:** identidade própria e memorável (tipografia com personalidade, logotipo desenhado, nunca fonte padrão), interação de verdade, movimento com direção (uma ideia central, poucos gestos com sentido), objeto de produto em 3D real quando o produto é um objeto, foto grande do produto manda, carrossel não anda sozinho, nada "mínimo" nem genérico, responsivo em 390, 680 e 1440 px. Sem voz sintética, sem som a cada toque.
- Imagens geradas pelo Codex (GPT), com a foto real do produto como referência.

## Pastas
- Projeto: `~/Projects/loja-familia/` (`docs/`, `referencias/`, `catalogo/`, `arte/`, `site/`).

## Mudança de escopo (19/12, mensagem nova do Vinícius)
"Antes de você montar, eu quero um artefato com toda a prévia. A gente não vai sair aplicando, não. Então, precisa validar 3 posições diferentes. Então, a gente precisa realmente de algo disruptivo ali."
→ Entrega agora: **um artefato de prévia com 3 posicionamentos bem diferentes e disruptivos**, lado a lado: marca (nome, conceito), identidade visual (cores, tipos, logotipo, gesto gráfico), estrutura da loja (home, categorias, carrinho, oferta), e o jeito de vender os cubos, a tábua e o suporte em cada um. Nada é aplicado na Shopify. Ele valida um caminho antes.

## Virada de direção (19/12, ~23h30, palavras do Vinícius)
"Não linkar tanto assim a distribuição tão infantil. Cada produto resolve uma dor, então ele pode ser apresentado de formas diferentes... a tábua de exercício tem que ter uma página onde tenha muita coisa de exercício chamativa, pessoas bonitas, com o físico em dia; o jogo deve ser uma página diferente, focada para aquele público-alvo, e assim sucessivamente... comunicar de forma profissional, como uma empresa que tem produtos que resolvem seus problemas... aparentar ser um encontro grande, com diversos produtos, soluções, identidade visual bacana, toda congruente, efeitos que façam sentido... Não sou uma loja de família: sou um e-commerce, um LOJÃO... Seguindo o formato de um Mercado Livre, principalmente a HOME (não as páginas de produto). As páginas de produto têm que ser realmente mais modernas. A home faz sentido entrar nesse formato próximo, puxando para uma identidade visual própria. Use o GPT para acessar visualmente as referências. Me entrega o melhor que você pode."

→ Nova leitura: **marca = lojão de soluções** (multi-categoria, profissional, confiável no contra-entrega), **home no formato Mercado Livre** (busca grande, carrossel de banners, atalhos de categoria, faixas de produtos, ofertas do dia, confiança) com identidade própria; **cada página de produto tem o próprio ângulo e público**: Tábua = fitness aspiracional (pessoas em forma, energia, treino); Cubos = jogo/noite de família e professores; Suporte = viagem de carro com crianças. Nada de tom infantil na marca. Ainda é PRÉVIA, nada vai para a Shopify. Os 3 posicionamentos antigos (Ratico, Mostrador, Sin Cuento) ficam como histórico.

## Regras de 20/12 (Vinícius)
- **Preço:** "Independente que o valor vá ficar maior, pode subir o preço e colocar nossa margem... o importante é que a gente tenha os produtos lá." → todo produto com fornecedor (igual/parecido) entra; preço 1 un. = max(preço do concorrente, custo + (meta + 33.600)/0,6) arredondado para cima em ...900, com meta de margem conservadora = COP 20.000 (frete 24.000, d=0,60, recusa = 2 fretes).
- **Página de produto = padrão e-com drop forte** (só a home tem cara de Mercado Livre): "seções mais chamativas, mais gatilhos, vários banners, várias chamadas de oferta... baseado em tudo que foi levantado dos concorrentes, para interligar com o nosso criativo chamativo e converter o lead."
