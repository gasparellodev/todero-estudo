# Arquitetura da página que vende (concorrentes COD Colômbia) · 20/12/2026

Pedido do Vinícius: olhar toda a arquitetura dos componentes puxados da Adminer (gatilhos, parte visual, chamadas, conexões), ver o criativo e o vídeo e fazer o mesmo padrão, para gerar gatilho e quebrar objeção do cliente.

## 0. Base e limites da leitura

- **Páginas:** 15 do garimpo 2 (`.coleta/PAGINAS.json`, as 15 abertas por print) + 31 do garimpo 3 (fichas e SINTESE). Vi no print, em mosaico, 18 delas: Almohada, Caneca, Expansor, Roscador, Cubos, Comedero, Termo, Tapete sanitário, Tabla, Organizador, Estante com ventosas, Peitoral, Portão de tela, Potes, Apoio de braço, Tapete absorbente (mais Mop/Varal/Protetor só pela ficha). Frequência abaixo = quantas das 15 do garimpo 2 (n/15); onde confirmei também no garimpo 3, digo.
- **Vídeos:** 55 arquivos (`duracoes.txt` em `/private/tmp/claude-501/s/868846715284/scratchpad/quadros/`). Tirei 6 quadros de cada um e olhei 22 deles. Só 4 são horizontais/quadrados (Tampão C03 720x720, Tapete absorbente C01 e C03 720x720, Tampão C02 720x960); os outros 51 são 9:16 (3 em 576x1024 ou 404x718 de fonte pior).
- **Limite importante:** o print de página não mostra vídeo. Não há prova, nos 46 prints e fichas, de vídeo embutido na página do concorrente, a não ser a menção do Roscador ("vídeos da terraja fazendo a rosca") e o carrossel do Termo. O vídeo está comprovado no **anúncio**, e a página reaproveita os mesmos quadros em imagem estática. Quando abaixo eu disser "como entra na página", é leitura do print, não de reprodução.
- **Print em branco:** em ~10 dos mosaicos grandes há imagens em cinza ou em branco (lazy load não renderizou: Termo, Peitoral, Mop). Ali eu só afirmo o que aparece.
- Tudo que o concorrente faz e que a nossa regra proíbe está marcado na seção 2. Nada disso entra na loja.

## 1. Esqueleto da página que vende

Sequência que se repete, do topo ao rodapé. Frequência n/15 (garimpo 2), exemplo com a página de origem.

| # | Bloco | Freq. | Função | Visual típico | Exemplo |
|---|---|---|---|---|---|
| 1 | **Faixa rolante no topo** ("Envío gratis · Pagas al recibir · WhatsApp") | 14/15 | oferta + confiança | faixa de 1 linha, cor chapada (preto, vermelho, verde) com ícone/emoji | Roscador/Expansor (tusojoslindos): "Envío gratis a toda Colombia · Pagas cuando recibes · Te acompañamos por WhatsApp"; Caneca (lopidoaca): vermelho com "PAGO CONTRA ENTREGA" |
| 2 | **Primeira dobra: galeria + título com a dor + preço + escada + botão grande** | 15/15 | atenção + oferta | galeria à esquerda (5 a 10 imagens, 1ª já com texto/selo), à direita H1, 3 a 4 bullets com check, preço, cartões 1/2/3, botão verde/vermelho largo, 3 ícones (pago al recibir, envío, garantía) | Expansor: H1 "Horma Ajustable a lo Largo y a lo Ancho", escada $89.900 / $139.900 ("2 hormas · el par") / $179.900; Cubos (Hogarivo): escada com "REGALO DE NAVIDAD" |
| 3 | **Escada de quantidade** (1 / 2 / 3, o do meio marcado) | 8/15 (+ Estante ventosas, Sapateira, Portão, Escobilla, Synton no garimpo 3) | oferta | cartões com preço total e "cada uno"; selo "Más vendido / Mejor precio / Popular" | Portão (viasky): 1 / 2 / 3 portas, o do meio "MEJOR PRECIO"; Escobilla: totais 135.830, 191.760, 223.720 |
| 4 | **Selo/linha de confiança sob o botão** (pago al recibir, confirmamos por WhatsApp/ligação, 10 días) | 12/15 | objeção (confiança no COD) | 3 ícones pequenos + microtexto | Expansor/Roscador: "te llamamos para confirmar tu dirección antes de despachar" |
| 5 | **Banner do problema** (manchete-pergunta + foto da dor) | 13/15 | atenção/dor | banner largo, manchete em caixa alta, ícones X | Roscador: "La rosca que se dañó, la rehaces tú"; Portão: "Amas a tu perro... pero ya no puedes con el desorden" (6 cartões numerados de dores) |
| 6 | **Banner da solução / produto em uso** | 14/15 | desejo | foto ambientada, manchete positiva, botão repetido | Organizador (micasaviva): "Más orden, más espacio, menos estrés" |
| 7 | **Benefícios com ícone** (3 a 5 linhas curtas) | 13/15 | desejo | ícones em círculo, 2 colunas | Organizador: "Aprovecha mejor el espacio / Mantén todo organizado..." |
| 8 | **Cómo funciona / Así se usa** (3 a 4 passos numerados com foto) | 9/15 (+ Portão "Instálala en 4 pasos", Tapete absorbente) | desejo + objeção de uso | número em círculo ao lado de foto; às vezes GIF/frames | Roscador: "1 Sujeta el tubo / 2 Pon la guía y la terraja / 3 Rosca a velocidad baja" |
| 9 | **Faixa de números em 3 caixas** ("6 piezas / 3 medidas / 1 caja") | 3/15 | prova (concreta, sem opinião) | faixa escura, 3 caixas com número grande | Roscador "Todo lo que necesitas en una caja pequeña"; Expansor "2 dimensiones · 24-48 h · 0 manuales" |
| 10 | **Antes e depois / problema x resultado** | 5/15 | desejo + prova | duas fotos lado a lado, rótulos Antes/Después | Organizador (cozinha bagunçada x estante), Comedero (cachorro derramando x comendo), Portão "Antes y ahora" |
| 11 | **Comparação "nosso x o que você faz hoje"** | 5/15 | objeção (preço/alternativa) | tabela com ✓ e ✗, coluna nossa destacada | Roscador: "Contra lo que haces hoy" (kit x llamar al plomero x cambiar el tramo); Cubos: "Este juego vs. otra tarde de pantallas"; Portão: "¿Malla mágica o reja metálica?" |
| 12 | **O que chega / ficha técnica / medidas** | 12/15 | objeção (o que recebo, tamanho) | lista de peças ou acordeão, às vezes cota na imagem | Caneca: infográfico com 42 cm x 9,5 cm; Potes: "1 XL 2,8 L, 2 L 1,2 L, 3 M, 3 S" |
| 13 | **Provas: nota, depoimentos, prints de WhatsApp** | 13/15 nota; 6/15 depoimento | prova social | estrelas no hero, cartões com foto e nome, mockup de WhatsApp | Cubos: 3 prints de conversa de WhatsApp; Termo: 4 cartões "Compra verificada" |
| 14 | **Garantia escrita** | 7/15 com prazo | objeção (risco) | caixa com escudo e prazo | Expansor/Roscador "10 días de garantía"; Tapete absorbente: selo 30 dias + política |
| 15 | **Pagamento contra entrega explicado** | 3/15 explícito (Tapete absorbente, Portão, Synton no garimpo 3) | objeção (confiança) | 3 passos numerados + caixa de garantia | Tapete absorbente (variadomundo): "1 Pide sin tarjeta / 2 Envío gratis y sin pago / 3 Pagas en efectivo al recibir" |
| 16 | **FAQ** (5 a 10 perguntas) | 10/15 (14/31 no garimpo 3) | objeção | acordeão | Portão: 10 perguntas incluindo "¿Y si mi perro la empuja por debajo?" e "¿Sirve para bebés?" |
| 17 | **CTA final com foto e frase** | 8/15 | oferta | banner escuro ou foto, botão grande | Portão: "Esta noche cocinas, duermes y abres la puerta sin tu perro encima" |
| 18 | **Relacionados + rodapé de políticas** | 9/15 | descoberta | grade de 4 cartões | Peitoral, Comedero |
| — | **Botão de compra repetido** entre blocos | 3 a 6 vezes por página | oferta | mesmo botão verde/vermelho; Caneca repete 5x | Caneca "CLICK AQUÍ, PAGA EN CASA" |
| — | **Barra fixa** de preço + botão (celular) | ~5/15 visíveis (Almohada, Synton) | oferta | barra inferior com miniatura | Almohada: barra "$109.900 · Pedir ahora" |

**Ordem típica dos 18 blocos.** 1 → 2 → 3/4 → 5 → 6 → 7 → 8 (+9) → 10 → 11 → 12 → 13 → 14 → 15 → 16 → 17 → 18. As páginas mais maduras (Expansor, Roscador, Portão, Cubos, Synton) são as que têm os blocos 9, 11, 14, 15 e 16. As mais fracas (Estante ventosas, Organizador, Comedero, Termo) são quase só imagem com texto embutido e valem pelo "como empilham gatilho".

**Página-referência a copiar em estrutura:** o par Expansor/Roscador (tusojoslindos): é a que mais se parece com o nosso tom honesto (tem "Qué esperar, sin mentiras", "Antes de comprar... revisa 3 cosas", "Contra lo que ya conoces", faixa de números, garantia de 10 dias com condições, FAQ, "Por qué comprar aquí"). Segundo: Portão de tela (viasky), com "Antes y ahora", tabela de superfícies e passos de instalação.

## 2. Gatilhos usados e como aparecem

| Gatilho | Como aparece nos concorrentes | Podemos usar? |
|---|---|---|
| **Escada de kit** | 1/2/3 em cartões com total e "cada uno"; o do meio com selo; terceiro por ~COP 40.000 (Expansor, Roscador). Rótulos funcionais: "Una para cada casa" (Portão: "Con el pack de 2 tienes una fija en cada casa"), "Para ti y para regalar" (Termo). | **Sim**, com a conta real. Já fazemos. Melhorar o rótulo por uso ("una por pie", "una por carro", "una para cada baño"). |
| **Brinde / ñapa** | E-book (Tabla), areia grátis (Tapete), guia + caixa de presente (Cubos), botiquín (Almohada), correia grátis (Peitoral), luvas e bolsa (Parrilla). | **Sim se tem custo zero e é verdadeiro.** Já usamos guia em PDF. Brinde físico só com o item no pedido. |
| **Contra-entrega** | Faixa no topo, botão "Paga al recibir", 3 passos (Tapete absorbente), caixa "Contraentrega" (Portão), nome de transportadoras com logo (Organizador). | **Sim** (é a nossa operação). Logo de transportadora só se for a real. |
| **Envio grátis** | Faixa + selo; prazo "24-72 h" (Expansor), "2 a 4 días" (Organizador), "2-5 días" (Tabla, Soporte). | **Só com cobertura e prazo confirmados**; hoje "por confirmar". |
| **Garantia** | 10 días (Expansor/Roscador), 30 días (Almohada, Malha, Tapete absorbente), 90 días (Tabla), 6 meses (Peitoral), 2 días útiles para reportar defeito (Caneca). | **Sim, mas só com regra escrita** pelo Vinícius. Os prazos acima são do concorrente, não nossos. |
| **Prova social** | Nota 4,7 a 5,0 com "+1.426 reviews", "+1000 clientes", "14.673 compradores", cartões "Compra verificada" (marcados pela própria loja), prints de WhatsApp. | **Não** o que for número ou depoimento inventado. **Sim** o que for real: depois dos primeiros pedidos, depoimento real com autorização, ou conversa de WhatsApp real. Antes disso, prova "feita por nós" (medida com régua, foto da amostra). |
| **Escassez** | Cronômetro "00:14:58" (Comedero), "Solo quedan 27", "10 personas viendo" (Comedero), Black Friday "fim em 15/11" (Estante), "quedan muy pocas unidades" (Potes). | **Não.** Só data real de campanha com prazo real (ex.: "Natal: pedidos até X para chegar antes do dia 24") se a transportadora confirmar. |
| **Antes e depois** | Estante, Organizador, Comedero, Portão, Tabla, Caneca. Quase todos ilustrados/gerados (a página do Organizador é toda arte de IA, com rostos de "Laura M." etc.). | **Sim**, mas com foto real da nossa amostra no mesmo ângulo. Ilustração só se rotulada "ilustrativo". Antes/depois de corpo (Tabla) **não**. |
| **Autoridade** | Selos "Producto en destaque", "Tienda verificada" nos vídeos (do Adminer/loja), "Compra garantizada", citação do American Kennel Club (Portão), "Garantía de satisfacción 100%" com selo azul. | **Não** selo que não existe. Autoridade nossa: "revisamos la ficha del proveedor" e "esto sí / esto no" (já no molde). |
| **Preço riscado / % de desconto** | 13/15 usam ("$160.000 → $89.900", "-44%", "Ahorras $70.100"). | **Não.** |
| **Urgência de despacho** ("tu pedido llega 19/22/25 dic" - Almohada) | Linha do tempo de entrega com datas. | Só com data real da transportadora. |
| **Personalização / pergunta de tamanho** | Peitoral: "antes de enviar te escribimos por WhatsApp para confirmar la talla". Expansor: "una horma por pie". | **Sim**, é verdade operacional e quebra objeção. |
| **Pergunta de dor como H1** | "¿LOS SIFONES DE TU CASA SE TAPAN…?", "¿Cuánto espacio ocupa?" | **Sim.** |

## 3. Vídeos

### 3.1 O que os vídeos demonstram (55 arquivos, 22 olhados em mosaico, com os JSON `VIDEO-A..D` e `COMPARATIVO-CRIATIVO.md`)

| Padrão | Exemplos | Duração | O que mostra |
|---|---|---|---|
| **Uso em close, ação contínua, sem fala** | Pelador P1/P3, Soporte C03, Caneca C03, Roscador C03, Termo C01 | 10 a 15 s | mão do produto em ação já nos primeiros 3 s; legenda por palavra; corta para o segundo uso |
| **Dor → solução no mesmo cenário** | Caneca C02 (lixeira velha → abre e mostra escova oculta aos 4 s), Cinturones C01, Expansor C01 (dedo apertado → regulagem) | 11 a 22 s | primeiro quadro é o problema, solução entra em ~2 s |
| **Unboxing + cores/variantes** | Termo C02 (35 s) e C03 (42 s), Cubos C02, Tabla C03 | 20 a 42 s | tira da caixa, mostra material (SUS316), liga a tela, passa pelas 4 cores |
| **Teste de resistência encenado** | Malha C02 (isqueiro na trama/ilhós, "deja de comprar mallas que se rasgan"), Roscador C01 ("temple"), Tampão (kit na pia) | 12 a 30 s | queima, puxa, aperta; **não é teste controlado** (a própria síntese avisa) |
| **Montagem e compatibilidade** | Soporte C01-C03 (encosto, giro 360°), Estante ventosas C03 ("no lo compres sin revisar primero tu pared" — gira a perilla, mede), Sapateira C01 (monta peças) | 15 a 31 s | passo a passo, escala com mão, frase de objeção de superfície |
| **Rotina em cenário real com apresentadora** | Estante Lavadora C01 (apresentadora com medidas "166x65x25 cm" na legenda), Peitoral C01 (UGC + radiografia + produto na mão), Malha C01 | 15 a 62 s | pessoa fala para câmera, produto no ambiente, medida em texto na imagem |
| **Esquete / história** | Tabla C03 ("la vecina vino por el secreto, es una tabla"), Almohada C02/C03 (horas de desconforto), Tapete C03 ("POV: lo pediste pensando que tu perro no lo iba a usar") | 22 a 44 s | objeção vira gancho ("e se meu cão não usar?") |
| **Prova de função com som/efeito** | Cubos C03 (campainha), Solarmax S1-S3 (luz acende), Pijama J3 (tinta sai na água) | 22 a 55 s | o "momento uau" visual/sonoro no 1/3 do vídeo |
| **Banner de oferta sobreposto** | Cubos (faixa verde "PAGAS AL RECIBIR · ENVÍO GRATIS"), Tampão (pílula laranja rotativa "KIT X 2, 4 Y 6", "PAGA AL RECIBIR", "ENVÍO GRATIS"), Estante ventosas ("¡COMPRA HOY! Envío gratis + pago en casa") | todo o vídeo | oferta e COD em legenda fixa durante a demonstração |

Duração mediana dos anúncios em 9:16: 21 s (10 a 62). Os mais longos (Tapete absorbente 168 s; Pelador P2 95 s) são horizontais/quadrados ou "vídeo longo de resposta de dúvida".

### 3.2 Onde o vídeo entra na página (o que o print permite afirmar)

1. **Galeria do topo:** a imagem 1 do concorrente é quase sempre o **quadro zero do anúncio** transformado em capa (texto grande, selo, cena em uso). Ex.: Expansor ("AGRANDA TUS ZAPATOS EN CASA" com horma amarela), Cubos (capa de presente), Termo ("TERMO INTELIGENTE 2X1"). Imagens 2 a 5: detalhe, kit, escala, antes/depois.
2. **Blocos "Así se usa" / "Cómo funciona"**: 3 passos com **frame recortado do vídeo** (Roscador: foto de mão com o tubo em cada passo; Portão: "Instálala en 4 pasos"). É a continuidade mais direta com o corpo do anúncio.
3. **Depoimento:** vídeo de cliente não apareceu em nenhum print; o que aparece é cartão com foto + texto e mockup de WhatsApp (Cubos).
4. **GIF entre seções:** não comprovado nos prints. Bolhas animadas "pessoa comprando" (Organizador) aparecem como notificação dinâmica, não GIF de produto.
5. **Vídeo longo:** só nos anúncios (Pelador P2, Tapete absorbente 168 s), não visto na página.

### 3.3 Como o criativo do anúncio continua na página

| Do anúncio | Na página |
|---|---|
| Mesma abertura (quadro zero) | Imagem 1 da galeria e banner do problema repetem a cena (Portão: "Tu perro, solo donde tú quieras"; Caneca: "Papeleras feas y olores" → banner do problema) |
| Mesma promessa em 1 frase | H1 da página é a legenda do vídeo (Estante ventosas: "ORGANIZA TU BAÑO SIN TALADROS"; Termo: "temperatura siempre a la vista") |
| Mesmo visual (cor, selo, faixa) | Faixa de oferta do vídeo vira faixa do topo (Tampão: "KIT X 2, 4 Y 6 UNIDADES" nos dois) |
| Mesma oferta | Preço do par e COD aparecem nas legendas e na escada (Termo "Lleva 2 por $99.900"; Cubos "2.º a $36.900") |
| Mesma objeção do gancho | Vira bloco/FAQ: Tapete "e se meu cão não usar?" → "Rápida adaptación" + "¿Cómo puedo enseñar a mi perrito?"; Estante ventosas "revisa tu pared" → tabela de superfícies |

**Lacuna que o garimpo deixa explícita:** o preço do anúncio e o da página divergem em vários casos (Cinturones 79.900 x 74.900; Organizador 99.900 x 99.000). Para a Todero, uma única fonte de preço.

## 4. Mapa de objeções por produto

Formato: objeção do cliente → o que quebra, sem prometer o que não está confirmado. `[CONF]` = depende de dado da amostra, do fornecedor ou da decisão do Vinícius. Base: perguntas a validar das fichas, FAQ publicada pelo concorrente e o que o cliente do COD pergunta.

Objeções recorrentes em **todos** os produtos (não repetir na lista): (a) "¿Sí funciona?" → mostrar demonstração real no vídeo + "Lo que sí / lo que no" (já temos); (b) "¿Y si no estoy / no me gusta?" → 3 passos do pagamento + garantia escrita `[CONF]`; (c) "¿Cuánto cuesta el envío?" → "Envío gratis a ciudades principales" `[CONF cobertura]`.

### Cocina
| Produto | Objeção real | O que quebra |
|---|---|---|
| **Termo (2 por $119.900)** | ¿Mantiene el calor de verdad? / ¿la pantalla usa pila? / ¿vienen los dos del mismo color? / ¿es 2×1 de verdad? (a página do concorrente dizia "2X1" sem preço unitário) | Ficha com capacidade e material **do fornecedor**; "conserva, no calienta"; horas só com **prova nossa** `[CONF]`; bateria da tela `[CONF]`; mostrar a conta "2 por $X = $Y cada um", sem chamar de 2x1; seletor de cor só do que chega |
| **Pelador Pelafácil ×2** | ¿Corta fino de verdad? / ¿hace juliana? / ¿se oxida? / ¿vienen dos? | Vídeo de uso em 3 alimentos (batata, cenoura, tomate); ficha "acero de fábrica [CONF grado]"; "chegam 2 peladores" na capa; juliana só se a amostra fizer |
| **Organizadores de nevera** | ¿Qué medidas? / ¿sirve para comida (BPA)? / ¿cuántos vienen? | Foto com régua dentro de uma geladeira real; "7 piezas: lista com medida de cada caixa" `[CONF]`; material de contato com alimento só com ficha `[CONF]` |
| **Papel adhesivo para estufa** | ¿Aguanta el calor? / ¿se pega y se quita? / ¿qué mide cada rollo? | FAQ copiável do padrão do concorrente: "3 rollos de 60 cm x 2 m" `[CONF]`; distância mínima de chama `[CONF do fornecedor]`; passo a passo de colar sem bolha (já no ñapa) |
| **Set recipientes herméticos** | ¿Es hermético de verdad? / ¿qué capacidades? / ¿lleva BPA? | Medidas e litros por peça `[CONF]`; teste de vedação **filmado por nós** (virar de cabeça para baixo com água) antes de usar a palavra "hermético" em manchete `[CONF]` |
| **Tapón filtro lavaplatos ×2** | ¿Sirve para mi desagüe? / ¿se tapa? / ¿vienen 2? | Diâmetro aceito com foto do ralo medido `[CONF]`; "Mide tu desagüe antes de pedir" (bloco de medida); chegam 2 |

### Mascotas
| Produto | Objeção | O que quebra |
|---|---|---|
| **Tapete sanitario** | ¿Mi perro lo va a usar? / ¿huele? / ¿cuánto cuesta reponer la grama y la arena? | Bloco "e se não usar": passo a passo dos 3 primeiros dias (o "guia de entrenamiento" do kit); custo de reposição **explícito** `[CONF]` (o concorrente não mostra e isso é a principal dúvida de preço); não prometer "99% aprenden" |
| **Reja de malla** | ¿Mi perro la salta? / ¿sirve para mi puerta? / ¿sirve con bebés? | Tabela de medida do vão vs. rede (como no Portão); "No es para niños ni bebés" (já no não); porte máximo `[CONF]` |
| **Quitapelos reutilizable** | ¿Sirve en mi tela? / ¿cómo se vacía? | Vídeo passando no sofá real; lista de tecidos testados **por nós** `[CONF]` |
| **Comedero elevado** | ¿Qué altura? / ¿se resbala? / ¿es el par? / ¿sirve para mi gato/perro? | Foto com régua (altura mín e máx) `[CONF]`; ventosa: superfícies `[CONF]`; "chegam 2 tigelas" na capa; **nada** de benefício de digestão/postura (o concorrente promete, nós não) |

### Baño
| Produto | Objeção | O que quebra |
|---|---|---|
| **Caneca delgada** | ¿Cabe en mi baño? / ¿cuánto pesa y mide? / ¿incluye la escobilla? | Cotas na imagem do detalhe (42 cm x 9,5 cm foi o que o concorrente mostrou: usar a medida **da nossa unidade** `[CONF]`); "escova inclusa" na primeira dobra |
| **Repisa de ducha con ventosas** | ¿Se cae? / ¿en qué superficie pega? / ¿aguanta peso? / ¿pega en rejunte? | Bloco "Revisa tu pared" (o gancho do próprio anúncio Estante ventosas C03); tabela de superfícies sim/não (lisa, azulejo grande, rejunte) `[CONF]`; peso máximo só com teste `[CONF]` |
| **Tapete absorbente** | ¿Se resbala mojado? / ¿qué tamaño? / ¿cómo se lava? / ¿qué tan rápido seca? | Medida (o concorrente: 50 x 80 cm) `[CONF do nosso]`; base antiderrapante só se a amostra confirmar `[CONF]`; instrução de lavagem; vídeo derramando água |
| **Escobilla de baño con base** | ¿Llega bajo el borde? / ¿cuántos repuestos? / ¿cómo se limpia la base? | Foto do cabeçote sob a borda; "vienen X refis" `[CONF]` (a escada do concorrente dependia disso) |

### Lavandería
| Produto | Objeção | O que quebra |
|---|---|---|
| **Cinturón elástico ×2** | ¿Qué talla? / ¿cabe en cualquier pasador? / ¿aguanta? / ¿es 1 o 2? | "Chegam 2" na capa; faixa de cintura em cm `[CONF]`; compatibilidade com passante (o concorrente não tinha FAQ de tamanho: buraco a ocupar); resistência só com medida `[CONF]` |
| **Zapatero 5 niveles** | ¿Cuántos pares? / ¿es estable? / ¿cuánto mide la caja? / ¿se arma solo? | Pares por nível `[CONF]`; medida da caixa embalada e do móvel montado; "Se arma en X min" só com tempo medido |
| **Trapero giratorio** | ¿Qué tan grande el balde? / ¿cuántos repuestos? / ¿mi piso? | Litros e refis `[CONF]`; vídeo em piso comum; guia "cómo trapear cada piso" (já é ñapa) |
| **Paños de microfibra** | ¿Dejan marcas? / ¿cuántos vienen? / ¿medidas? | Quantidade e medida na capa `[CONF]`; guia "vidrios sin rayas"; "limpa com água" só se o teste confirmar |
| **Tendedero plegable** | ¿Cuánto aguanta? / ¿cuánto mide plegado? / ¿es estable? | Carga **do fabricante** (15 kg segundo o concorrente) `[CONF]`; foto aberto x dobrado ao lado de uma porta; de piso ou parede (a ficha avisa confusão) |

### Patio
| Produto | Objeção | O que quebra |
|---|---|---|
| **Parrilla portátil** | ¿Viene armada? / ¿cuánto pesa? / ¿sirve en terraza? | Tempo de montagem `[CONF]`; peso embalado `[CONF]`; brinde de luvas só se vem no pedido |
| **Aspersor** | ¿Con qué manguera? / ¿cuánto cubre? | Rosca/conector aceito `[CONF]`; cobertura em metros medida; conectores |
| **Pala compacta** | ¿Es resistente? / ¿de qué material? | Material e dimensão do fornecedor `[CONF]`; vídeo em terra de vaso |
| **Luces solares** | ¿Cuántas horas dura? / ¿resiste lluvia? / ¿cuántas vienen? | **Não** prometer 6-12 h nem IP sem teste (o concorrente cita autonomia do fabricante); foto noturna **nossa** `[CONF]`; "una por maceta" na escada |

### Carro y viaje
| Produto | Objeção | O que quebra |
|---|---|---|
| **Soporte Ruta** | ¿Le sirve a mi tablet/carro? / ¿se mueve en las curvas? / ¿qué tan ancho? | Faixa de polegadas (4,7 a 11 pol segundo o concorrente) `[CONF]`; "Mide la distancia entre las varillas del apoyacabezas" (bloco de medida); teste com tablet e capa `[CONF]` |
| **Bolso de viaje expandible** | ¿Cuánto mide abierto? / ¿lo aceptan como equipaje de mano? | Medidas fechada e expandida `[CONF]`; regra da companhia **não** prometida |
| **Kit de frascos de viaje** | ¿Cuánto cabe? / ¿se riega? / ¿pasa en el avión? | Capacidade por frasco `[CONF]`; teste de vedação nosso; limite de líquido **não** prometido |
| **Relleno de espacios del asiento** | ¿Sirve para mi carro? / ¿estorba el cinturón? | "Mide el espacio" + marcas compatíveis `[CONF]` |

### Entreno
| Produto | Objeção | O que quebra |
|---|---|---|
| **Tabla Empuje** | ¿Sirve para ganar músculo? / ¿cuánto peso aguanta? / ¿es para principiantes? | "No promete un cuerpo" (já); carga máxima só com dado `[CONF]`; rotina de 10 min (ñapa); **sem antes e depois de corpo** |
| **Bandas elásticas** | ¿Qué resistencia? / ¿cuántas vienen? | Níveis e kgf `[CONF]`; qual banda para quem |
| **Pedalera portátil** | ¿Es estable? / ¿cuánto pesa? / ¿para mayores? | Cadeira firme (condição do próprio gancho do concorrente); resistência/estabilidade só com teste `[CONF]`; **nada** de saúde |

### Sala
| Produto | Objeção | O que quebra |
|---|---|---|
| **Campanazo** | ¿Para qué edad? / ¿qué incluye? / ¿es seguro (piezas pequeñas)? | "3+ con un adulto cerca" `[CONF]` + ficha de 16 cubos / cartas / campana; regras em 1 página (guia); idade e norma só com documento `[CONF]` |
| **Protector de sofá** | ¿Sirve para mi sofá? / ¿se mueve? / ¿se lava? | Tabela de medida por nº de lugares `[CONF]`; como fixa; instrução de lavagem |
| **Ajedrez magnético** | ¿Qué tamaño? / ¿se pierden fichas? | Medidas dobrado/aberto; imãs `[CONF]` |

### Herramientas
| Produto | Objeção | O que quebra |
|---|---|---|
| **Kit roscador PVC** | ¿Sirve con mi taladro? / ¿qué PVC? / ¿sirve con metal o gas? / ¿vale la pena frente al plomero? | Já temos o FAQ do concorrente como molde: "no incluye manera", "solo PVC de agua" `[CONF]`; tabela "kit x llamar al plomero x cambiar el tramo"; vídeo de rosca numa conexão real |

## 5. Diferença para o nosso molde atual

Comparado com `PADRAO-PDP-DROP.md` e `lojao/build.py` (função `pagina_produto`, comentário "molde drop"). O molde já cobre bem: banners problema/solução/detalhe, escada, ñapa, "Otros vs.", "Lo que sí/no", FAQ com pergunta real, barra fixa e gaveta de pedido. O que a análise dos concorrentes mostra que falta:

### 5.1 O que falta
1. **Vídeo e GIF: zero.** `build.py` não tem `<video>`, `.mp4` ou `poster`. Os concorrentes têm o vídeo de 10 a 25 s 9:16 como peça central no anúncio e usam o quadro dele na capa e nos passos. Nossa regra de padrão diz que nenhum produto vai ao ar sem vídeo.
2. **Bloco "paga al recibir" em 3 passos na página de produto.** Existe `passos_pago()` só na home. Na PDP só há `cp-linhas` e a `confianza()` de 4 cartões. Tapete absorbente e Portão colocam os 3 passos + "o que fazer se não estou em casa" colados à oferta. É a principal objeção do COD.
3. **Bloco "mide antes de pedir".** Páginas de encaixe (Expansor, Portão, Synton, Estante ventosas, Protector) têm "Antes de comprar revisa 3 cosas" ou tabela de superfícies. Nós temos `ficha` com [CONFIRMAR], mas não um bloco com ação do cliente (medir, checar compatibilidade).
4. **Faixa de números em 3 caixas.** "6 piezas / 3 medidas / 1 caja" (Roscador), "2 dimensiones / 24-48 h / 0 manuales" (Expansor). Prova concreta sem opinião. Só com números confirmados.
5. **Seletor de variante** (talla, cor, medida). Peitoral e Synton têm; nós não (cinturón, protector de sofá, tapete absorbente, relleno asiento, comedero com cor).
6. **Garantia escrita em uma frase** perto do botão. Os concorrentes dizem "10 días / incompleto, roto o defectuoso". Hoje o nosso é "por confirmar". Depende de decisão do Vinícius.
7. **Mecanismo de prova real.** Não temos como mostrar avaliação verdadeira depois do primeiro pedido (formulário pós-entrega, print de WhatsApp com autorização). Sem isso, a página perde o bloco 13 inteiro, que 13/15 concorrentes têm.
8. **"O que acontece depois do pedido"** em 3 linhas (Synton: "¿Qué pasa después de hacer mi pedido?"; Expansor: "te llamamos para confirmar tu dirección"). Temos a frase "confirmamos por WhatsApp" mas não explicada como linha do tempo.

### 5.2 O que está fraco
- **Tabela "Otros vs. Todero"** compara só jeito de comprar, igual em todos os produtos. A dos concorrentes (Roscador, Cubos, Portão) compara o **produto contra a alternativa do cliente** ("llamar al plomero", "otra tarde de pantallas", "reja metálica"). Fazer uma por produto, com atributos verdadeiros.
- **Passos "Cómo funciona"** em texto, sem imagem do passo. Os melhores têm foto do passo (frame do vídeo). Sem vídeo, usar fotos reais da amostra.
- **Capa da galeria:** a 1ª imagem é de estúdio, limpa. A do concorrente é o quadro zero do anúncio com a promessa. Manter o estúdio (regra), mas a **2ª** deve ser a cena do anúncio com a promessa em HTML (alt) e a faixa `data-demo`.
- **Chamada de oferta intermediária** fraca no celular: o concorrente repete o botão 3 a 6 vezes; nós temos 3 CTAs + barra fixa. OK, mas falta um botão logo após o bloco de passos (onde a vontade de compra é maior).
- **Continuidade anúncio → página:** o produto tem `criativos_ref` só nas Notas. Falta campo `gancho_anuncio` (frase do quadro zero) que alimente H1/banner do problema, para a página falar o mesmo que o vídeo.

### 5.3 O que NÃO copiar (já recusado, manter)
Preço riscado, % de desconto, estrelas e "+N reviews", depoimento/print de WhatsApp de terceiros, cronômetro, "quedan X", "personas viendo", "N compradores/pedidos", selo "Producto en destaque / Compra garantizada" sem origem, "99% aprenden", promessas de saúde/postura/músculo, benefício térmico sem teste, "2X1" sem preço unitário, ilustração de IA vendida como cliente real (Organizador usa "Laura M., Bogotá" em arte gerada).

### 5.4 Ordem recomendada (para o construtor)

0. Faixa de topo (já) · **1ª dobra:** galeria (1ª estúdio, 2ª cena/quadro zero, **3ª vídeo 9:16 de 8 a 15 s muted/loop com poster**, 4 a 6 cenas/detalhe/escala) + caixa de compra com **H1 da dor em 1 frase + 3 bullets check** + escada + **seletor de variante quando houver** + botão + **garantia em 1 frase** + 3 ícones (pago al recibir / WhatsApp / envío por confirmar).
1. Banner do problema (frase = gancho do anúncio) → faixa de oferta (kit).
2. Banner da solução com botão.
3. **Vídeo de demonstração ou GIF de 6 a 10 s** no meio da página (uso real), logo depois do benefício, com legenda de 1 linha e botão.
4. Benefícios (3 a 4).
5. **Cómo funciona em passos com foto do passo** (+ botão).
6. **Faixa de números em 3 caixas** (só dado confirmado).
7. **"Mide antes de pedir"** (nos produtos de encaixe) ou **"Antes de comprar revisa 3 cosas"**.
8. Banner de detalhe (material, cota, escala com régua).
9. Bloco de oferta (escada com conta real) + ñapa.
10. Lo que recibes + ficha.
11. **Comparativo por produto "Contra lo que haces hoy"** (ex.: kit x chamar o técnico) + Otros vs. Todero.
12. **Pagos al recibir em 3 passos + "qué pasa si no estoy"** (aproveitar `passos_pago()`), confianza (4 cartões).
13. Lo que sí / lo que no.
14. **Prova real** (só quando existir: depoimento autorizado, print de WhatsApp real, foto de cliente). Até lá, "Prueba nuestra": foto da amostra com régua e vídeo.
15. FAQ (5 a 8 com as objeções da seção 4 do respectivo produto).
16. Fecho com foto e botão · relacionados (mesmo canto) · barra fixa · gaveta.

### 5.5 Como o vídeo entra no molde (concreto)
- Novo campo por produto: `video: {src, poster, dur, formato}` e `video_demo: [{src, legenda, momento_prova_seg}]`. Sem o arquivo, o bloco não aparece (regra do Notas).
- **Slot A (galeria):** miniatura "demo" já existe (`DEMO_THUMB`); estender para `<video muted loop playsinline preload="none" poster>`; sem som por padrão; `prefers-reduced-motion` mostra só o poster.
- **Slot B (meio da página):** vídeo 9:16 (largura de celular) ao lado de 3 passos no desktop; empilhado no celular. 8 a 15 s.
- **Slot C (opcional):** vídeo "unboxing / o que chega" 15 a 25 s para os de kit (termo, cubos, potes, organizadores).
- **Conteúdo mínimo do vídeo próprio:** quadro zero = promessa; o uso real em ≤ 3 s; a medida/escala na tela; sem oferta falada que não esteja na página. **Não** reaproveitar vídeo de concorrente, só o desenho do roteiro (dor → solução em 2 s, close, 2º uso, objeção da seção 4).
- **Vídeos que mais valem filmar primeiro** (maior reuso de padrão e menor custo): Pelador (3 alimentos), Caneca (abre a lixeira e mostra a escova), Repisa (gira a perilla e testa a parede), Roscador (rosca numa conexão), Comedero (altura + ventosa), Soporte (encaixe e giro).

### 5.6 Pendências de decisão (do Vinícius, não minhas)
Texto de garantia e prazo; cobertura e prazo de envio; se "revisas antes de pagar" é real na transportadora; como coletar prova real depois do primeiro pedido; e quem filma os vídeos (amostra em mãos).
