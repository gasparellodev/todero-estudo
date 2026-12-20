# Padrão de página de produto drop (concorrentes COD Colômbia) · 20/12/2026

Base: 12 fichas lidas (garimpo 2: cubos, tábua, suporte, termo, caneca, comedero, tapete sanitário, roscador; garimpo 3: potes, estante com ventosas, sapateira, pedal) e 7 páginas inteiras olhadas no print (`pagina-*.png`): roscador (tusojoslindos), caneca (lopidoaca), comedero (naiastore), cubos (viveonlinenow/Hogarivo), filtro de pia (mipaquete), potes (marahstore), termo (zonat). Montagens em `/private/tmp/.../scratchpad/pdp-prints/`.

## 1. O que se repete nas páginas que vendem

**Ordem das seções (molde médio).**
1. Faixa de aviso no topo, rolando: "Envío gratis · Pagas al recibir · Atención por WhatsApp" (as 7 têm; várias repetem a faixa no meio da página, como em cubos e roscador).
2. Primeira dobra: galeria grande à esquerda; à direita título com a dor ou o benefício, preço grande, **escada de quantidade em cartões** (1 / 2 / 3, com o do meio marcado "Más vendido" ou "Mejor precio"), botão verde ou vermelho enorme "Lo quiero · pago al recibir" / "Click aquí, paga en casa" / "Realizar pedido", e debaixo 3 ícones (pago al recibir, envío, WhatsApp/garantía).
3. Banner do problema: manchete-pergunta em caixa alta ("¿LOS SIFONES DE TU CASA SE TAPAN…?", "Olvídate de las papeleras viejas…", "¿Te pasa esto?") com foto do problema.
4. Banner da solução: "La solución definitiva", "Dale una apariencia de lujo…", foto ambientada do produto já em uso.
5. Benefícios com ícone ou bolinha numerada (3 a 4 linhas curtas: Rápido / Parejo / Fácil / Tres medidas).
6. "Cómo funciona" / "Así se usa" em 3 ou 4 passos numerados com foto ao lado (roscador, comedero, cubos).
7. Banner de detalhe: macro do material, encaixe, medidas com cotas (caneca, filtro, potes).
8. Comparação "Nuestro producto vs. otros / vs. llamar al plomero / vs. tarde de pantallas": tabela de ✓ e ✗ (roscador, comedero, cubos, tábua).
9. "Lo que recibes" / "El kit incluye" / "Este set incluye" com a lista de peças (filtro, potes, roscador, cubos).
10. Bloco de confiança: "Por qué comprar aquí" com 4 ícones (pagas al recibir, envío gratis, te acompañamos por WhatsApp, garantía) e garantia escrita (roscador 10 dias; potes 30 dias; caneca 2 dias úteis para reportar).
11. FAQ curta (6 a 8 perguntas: ¿Cómo pago?, ¿Cuánto tarda?, medidas, compatibilidade, ¿y si llega con un problema?).
12. CTA final com foto e frase ("Una tarde de Navidad sin pantallas…", "Ordénalos ahora…") e relacionados ("Te puede gustar también").

**Chamadas de oferta repetidas.** O botão de compra aparece de 3 a 6 vezes ao longo da página (caneca: 5 botões verdes iguais entre os blocos). Entre blocos entram faixas curtas: "2 × $XXX", "Pagas al recibir", "Envío gratis a toda Colombia". A escada aparece no topo e de novo perto do fim.

**Barra fixa.** No celular, barra de baixo com preço e botão; no desktop, o botão grande fica preso ou a faixa de aviso repete a oferta.

**Formulário de contra-entrega (Releasit).** O botão abre um modal/gaveta com: resumo do pedido e da oferta escolhida, nome, celular (WhatsApp), departamento/ciudad, dirección, barrio/referencia, às vezes upsell de "agrega otro por $X" e o total "Pagas al recibir". Depois, confirmação por WhatsApp ou ligação antes de despachar (roscador diz isso por escrito).

**Cores.** Fundo branco ou creme; um verde forte (COD/compra) ou vermelho; preço em preto grande; selos amarelos ou vermelhos nos cartões da escada; banners escuros de impacto no meio (roscador "Todo lo que necesitas en una caja pequeña"; cubos "Una tarde de Navidad sin pantallas").

## 2. O que os concorrentes fazem e nós NÃO fazemos (regra de honestidade)
Preço riscado ("$160.000 → $89.900", "-44%", "Ahorras $70.100"), estrelas e "+1.426 reviews", depoimentos e prints de WhatsApp de clientes, contador "Esta oferta finaliza en 00:14:58", "Solo quedan 27 productos", "10 personas viendo este producto", "Más de 115.000 clientes satisfechos", "quedan muy pocas unidades", selos de garantia sem regra escrita. Tudo isso fica fora.

## 3. Nosso molde (aplicado em `lojao/build.py`, todos os produtos)
| # | Seção | O que leva |
|---|---|---|
| 0 | Primeira dobra | galeria (foto de estúdio primeiro, depois as cenas) + caixa de compra com a escada 1/2/3, preço por unidade, "Ahorras $X frente a llevar uno", botão "Pedir y pagar al recibir" |
| a | Banner "El problema" | imagem `-antes` larga, manchete em HTML por cima, kicker vermelho |
| — | Faixa de oferta | "Llevando 2 pagas $X c/u" |
| b | Banner "La solución" | imagem `-solucion`, manchete na cor de gatilho do canto |
| c | Beneficios | 3 a 4 com ícone SVG |
| d | Cómo funciona | 3 passos numerados (nos 3 especiais, a demonstração própria: zonas da tábua, jogo dos cubos, fotos do suporte) |
| e | Banner de detalhe | imagem `-detalle` com o detalhe de material/encaixe |
| f | Bloco de oferta | escada de novo, com conta por unidade, "ahorras $X" verdadeiro, botão grande e "Pagas al recibir" |
| g | Lo que recibes | só o confirmado; o resto com [CONFIRMAR] (aparece só em Notas) + ficha técnica |
| h | Otros vs. [marca] | tabela honesta: forma de pagar, confirmação por WhatsApp, preço sem riscado, trocas [CONFIRMAR], atendimento; nada sobre o produto que não esteja confirmado |
| — | Faixa de oferta | "Pagas cuando llega" |
| i | Faixa de confiança | pago contra entrega, envío a toda Colombia, revisas antes de pagar [CONFIRMAR], WhatsApp |
| j | Lo que sí / Lo que no + FAQ | honestidade antes de pedir |
| k | Último CTA | foto de fundo, frase final e a oferta escolhida com botão |
| l | Relacionados | primeiro os do mesmo canto |
| — | Barra fixa | celular embaixo, desktop colada sob o cabeçalho, com o preço da oferta escolhida |
| — | Gaveta de pedido | estilo Releasit: resumo da oferta, nombre, celular, ciudad, dirección, referencia, total "Pagas al recibir", aviso "Vista previa: no se envía ningún dato" |

Gatilhos usados, todos verdadeiros: contra-entrega, economia real do kit (conta do próprio pedido), ñapa digital de custo zero, envio (cobertura [CONFIRMAR]), trocas e garantia [CONFIRMAR]. "El más pedido" não aparece na loja (seria hipótese).
Movimento: banners entram com revelação (o texto sobe) e a imagem tem parallax leve; nada em loop, nada com `prefers-reduced-motion`.
