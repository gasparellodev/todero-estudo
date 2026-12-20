# Revisão 2 do lojão · prévia de 20/12/2026 (34 produtos, molde drop)

Objeto: `lojao/index.html` (gerado por `build.py` a partir de `produtos.json` + `src/`), servido em `localhost:8794`.
Como foi conferido: navegador embutido em 1440x900 e no preset de celular (375x812; o painel não ofereceu 390), 45 rotas varridas por script (rolagem lateral, galeria, banners, botões de pedir), home inteira, cantos Herramientas e Mascotas, páginas `#p-cubos`, `#p-tabla`, `#p-soporte`, `#p-sapatero`, `#p-comedero` (Mascotas) e leitura por script das outras 29, gaveta de pedido, carrinho, Notas ligadas e desligadas, console.
Não conferido: foto do fornecedor na Drop Latam contra as imagens da loja (sem acesso ao painel), 680 px, tour guiado, marcas Atino e Sirve vestindo a loja.

## 1. Veredito

**Ainda não vai ao Vinícius. Falta uma rodada curta, só de texto e de regra no `build.py`; a estrutura está aprovada.**

O pedido dele foi atendido no desenho: só a home tem cara de Mercado Livre; as 34 páginas de produto seguem o molde drop (banner do problema, faixa de oferta, banner da solução, benefícios, passos, banner de detalhe, bloco de oferta, ñapa, o que chega, "Otros vs.", confiança, sí/no, perguntas, fecho com foto, relacionados), com 5 botões de pedir por página, barra fixa no celular e no desktop e gaveta estilo Releasit. Sem preço riscado, sem estrela, sem contador, sem "poco stock". Preço pela regra da margem em todos.

O que segura: com as Notas desligadas (o jeito que ele vai olhar), o texto do cliente aparece quebrado em 14 páginas e afirma como fato 173 dados que o próprio JSON marca como não confirmados (B1). É conserto de regra, não de desenho. Com o B1 e os importantes I1, I2, I4 e I8 aplicados, pode ir; I3, I5, I6 e I7 vão junto como aviso escrito para ele.

## 2. Revisão anterior: o que fechou

| Item | Estado | Observação |
|---|---|---|
| B1 modelo que não existe (solar, comedero) | ◐ | Imagens novas (`n-luces-solares-*`, `n-comedero-*`), "No trae base con ventosa" no texto. Mas 21 de 34 produtos estão como "parecido" nas Notas. Ver I6. |
| B2 logotipos quebrados em `#marca` | ✔ | Sirve com o visto, Atino com o rastro. |
| B3 loja vazia | ✔ | 34 produtos, 9 cantos, Lavandería de volta. Resta Herramientas com 1 produto (I3). |
| B4 páginas genéricas de estúdio | ✔ | As 31 têm 4 imagens e o molde completo. Resta a repetição de imagem (I2). |
| I1 arraste dos cubos | ✔ | `offsetWidth` em `app.js` linha 855. |
| I2 "por confirmar" visível | ◐ | Selos somem sem Notas, mas a remoção criou o B1 desta revisão. |
| I3 carta e campainha no celular | ✔ | Carta, 4 cubos e campainha na mesma tela. |
| I4 fileira de estúdio na home | ✔ | "¿Qué quieres resolver hoy?" com antes/depois. |
| I5 cantos sem cena | ✔ | Todos os blocos da home com cena. |
| I6 compra some no desktop | ✔ | Barra colada sob o cabeçalho. |
| I7 logotipo da Todero | não reavaliado | |
| I8 cronômetro | ✔ no código | `visibilitychange` em `app.js` linha 766; não testei o tempo. |
| I9 vídeo | ✘ | Nenhum `<video>` nem quadro "Video de uso". Ver I7. |
| I10 envio grátis | ◐ | "Envío gratis" saiu, mas "Envío a toda Colombia" segue afirmado. Entra no B1. |
| I11 cinto | ✔ | Agora em Lavandería y orden. |
| A2 `wa.me` vazio, A4 alvos de 44 px, A11 título da aba | ✔ | |

## 3. Problemas priorizados

Arquivos: `lojao/produtos.json`, `lojao/build.py`, `lojao/src/app.js`, `lojao/src/style.css`. Depois de mudar, rodar `build.py` e reabrir.

### Bloqueia

**B1 · Sem Notas, o texto do cliente quebra e dado não confirmado vira afirmação.**
Onde: todas as `#p-*`. A regra está em `build.py`, funções `conf()`, `limpo()` e `so_notas()` (linhas 44 a 68), e no CSS que esconde `.conf`.
O que acontece: `[CONFIRMAR …]` some para o cliente e o resto da frase fica.
(a) Frase quebrada, visível em 14 páginas. Exemplos lidos na tela:
- `#p-sapatero`: cartão "Capacidad real · Cuántos pares caben por nivel:."; banner de detalhe "Material y acabado:; peso máximo por nivel:."; "Medidas finales: antes de comprar si tu espacio es justo."
- `#p-solar`: "Encendido de noche · Encendido automático y horas de luz:."
- `#p-pala`: "Cabeza metálica · Resistencia del metal:."
- `#p-parrilla`: "Para asar · Combustible que usa (carbón u otro):."
- Também em `org-nevera`, `papel-cocina`, `potes`, `repisa-ducha`, `tapete-bano`, `escobilla`, `trapero`, `panos`, `tendedero`, `aspersor`, `tabla`.
(b) Dado não confirmado lido como fato: 173 itens em `beneficios`, `si`, `pasos`, `detalle`, `recibes` e `ficha` (contagem por script em `produtos.json`). Exemplos: `comedero.beneficios[3]` "Los platos se retiran para lavarlos" (a nota diz "confirmar si son desmontables"); `filtro-lavaplatos.detalle` "Material: acero inoxidable"; `soporte.ficha` "Horizontal y vertical; 360°"; `termo.detalle` "450 ml… acero inoxidable". Fere "especificação só a confirmada pelo fornecedor".
(c) Legenda de detalhe que é só a lista do que falta: `#p-cubos` "Cantidad de tarjetas, material y medidas de la caja."; `#p-comedero` "Altura, material y capacidad de cada plato."; `#p-tabla` "Material, medidas y peso máximo."
(d) Promessa de loja sem dado: "Envío a toda Colombia" (bloco de oferta e `confianza()`), "Revisas antes de pagar · Ves el paquete en la puerta." (`confianza()`, linha ~1004) e "Si algo llega mal → Cambio según la política escrita" (`OTROS_VS`). Os três têm `[CONFIRMAR]` no código e aparecem como certos.
Conserto, em `build.py`:
1. `so_notas(txt)`: além do teste atual, devolver `True` quando o texto limpo casar com `re.search(r":\s*[.;,]|:\s*$", t)`. Resolve (a).
2. Em `beneficios()`, `pasos()`, `recibes()`, `ficha()` e `lo_que_si()`: o item inteiro (o `<li>` ou a `<tr>`, título junto) recebe `so-notas` quando o texto bruto contém `[CONFIRMAR`. Hoje o título do cartão fica e só o corpo quebra. Em `banner(p, "detalle")`: se `txt` contém `[CONFIRMAR`, o `<p>` recebe `so-notas` e fica só a manchete.
3. Ajustar a grade: `ul.bfs` usa a classe `n{len(bs)}`; contar só os itens visíveis para o cliente (classe `n3` com 3 visíveis) e, com Notas ligado, deixar a grade em `auto-fit`.
4. No fim do `build.py`, imprimir por produto quantos benefícios e quantos "Lo que sí" sobram para o cliente. Produto com menos de 3 benefícios ou menos de 2 "sí": reescrever em `produtos.json` com frase que não dependa de dado (o que se vê na foto do fornecedor e o uso), sem `[CONFIRMAR]`. Exemplo: `sapatero.beneficios[3]` "Capacidad real / Cuántos pares caben por nivel: [CONFIRMAR]" → "A la vista / Ves todos los pares sin abrir cajas ni puertas."
5. Promessas de loja: em `confianza()`, "Envío a toda Colombia" → "Envío por transportadora" com corpo "Te decimos el plazo de tu ciudad por WhatsApp."; o cartão "Revisas antes de pagar" recebe `so-notas`. Em `bloco_oferta()`, trocar "Envío a toda Colombia" por "Envío por transportadora". Em `OTROS_VS`, a linha "Si algo llega mal" recebe `so-notas`. No topo da home, o campo "Envío a · Toda Colombia" do cabeçalho segue a mesma troca ("Envío a · Tu ciudad").
Aceite: com Notas desligadas, rodar no console a busca por `/:\s*[.;,]|:\s*$/` no texto de cada `section[data-rota^="p-"]` (tirando `.conf` e `.so-notas`): só pode sobrar "Ñapa:". Nenhum item com `[CONFIRMAR` no JSON aparece para o cliente.

### Importante

**I1 · Texto do cliente fala em "el anunciante", "el anuncio" e "la bodega".**
Onde, em `produtos.json` (o cliente lê isso):
- `potes.detalle.txt` "El anunciante habla de cierre Airlock…"; `potes.beneficios[3][2]` "…según el anunciante"; `potes.faq[3].a` "El anuncio muestra etiquetas…".
- `papel-cocina.beneficios[2][2]` "…según el anunciante"; `papel-cocina.faq[0].a` "El anuncio habla de 60 cm…".
- `filtro-lavaplatos.beneficios[1][2]`, `.detalle.txt`, `.faq[0].a`, `.faq[1].a`.
- `repisa-ducha.faq[3].a`; `tapete-bano.detalle.txt` e `.faq[0].a`.
- `termo.ficha[0][1]` "450 ml según el anuncio", `termo.detalle.txt`, `termo.faq[1].a` "Depende del modelo de la bodega."
- `soporte.ficha[0][1]` "…según el anuncio del proveedor"; `pelafacil.detalle.txt` "…según la descripción del proveedor"; `pala.faq[1].a` "…según la bodega"; `org-nevera.faq[0].a` e `.faq[2].a`; `quitapelos.recibes[0]` "(modelo de la bodega)".
Conserto: o cliente não sabe que existe anúncio de concorrente. Trocar por frase de loja: "La medida exacta te la confirmamos por WhatsApp antes de despachar." A origem do dado vai para `notas.falta`. Medida sem confirmação sai do texto (B1 já esconde a linha).

**I2 · A mesma imagem aparece duas ou três vezes na mesma página.**
Onde: as 31 páginas do molde. A galeria é `estudio, antes, solucion, detalle` e os três banners usam as mesmas `antes`, `solucion`, `detalle`; o fecho repete `solucion` (medido: 3 de 3 banners já estão na galeria; nas três especiais, 2 de 3).
Conserto em `build.py`, onde monta `p["fotos"]` dos produtos sem `imagens`: galeria = `estudio, solucion, detalle` (a cena `-antes` não mostra o produto e não é foto de galeria). Em `fecho()`, usar `p["bn"]["detalle"]` quando existir, em vez de `solucion`. Para os produtos que vão para anúncio primeiro, gerar mais uma cena `n-<slug>-uso` e incluir na galeria.

**I3 · Herramientas é um canto de um produto só.**
Onde: `#canto-herramientas` (887 px de página), bloco na home (cena + um cartão solto no meio), atalho redondo, menu e rodapé.
Conserto (regra já dada na revisão 1, B3.3): em `build.py`, canto com menos de 2 produtos não ganha bloco na home, atalho nem item de menu; a página continua. Ou entrar com mais 2 produtos de ferramenta com fornecedor na Drop Latam.

**I4 · "Continuar" do carrinho acaba em beco; o pedido aceita formulário vazio.**
Onde: `app.js` linha ~540 (`campo()` com `disabled`) e linha ~494 (`submit` de `[data-pd-form]`).
O que acontece: no carrinho, "Continuar · pago al recibir" abre campos desativados, sem resumo, sem total e só com "Volver al carrito". Na gaveta de pedido da página, "Confirmar pedido" com tudo em branco vai direto para "Así se vería la confirmación".
Conserto: (a) no carrinho, mesma tela da gaveta de pedido: resumo por pacote, total "Pagas al recibir", campos ativos e botão "Confirmar pedido · pago al recibir" levando à mesma confirmação; manter o aviso "Vista previa: no se envía ningún dato". (b) nos dois formulários: `required` em nombre, celular, ciudad e dirección; celular com `inputmode="numeric" pattern="3[0-9]{9}"`; no `submit`, `if (!form.reportValidity()) return;`. Mensagem de erro em espanhol: "Escribe tu celular de 10 dígitos."

**I5 · Notas com número velho.**
Onde: `build.py` linha 1274 e vizinhas (`NOTAS["inicio"]`).
- "(3 com página especial + 8 do garimpo)" → "(3 com página especial + 31 no molde drop)".
- "Carrossel sem autoplay: 6 banners, só 2 de produto (tábua e cubos); os outros são de canto (pátio, cozinha, mascotes)…" → são 7: pátio, treino, cozinha, mascotes, noite de jogo, lavanderia e pagamento.
- "(Elegidos, Llevando dos, Para la casa, Hasta $100.000)" → "Hasta $120.000".
- "Selos «por confirmar» marcam… envio grátis…" → tirar "envio grátis".
Não achei "11 produtos" em lugar nenhum.

**I6 · 21 de 34 produtos são "parecido, não igual ao da foto".**
Onde: `notas.status == "parecido"` (as Notas escrevem "ajustar foto ou texto antes de anunciar"). Só 4 são "igual" (`potes`, `filtro-lavaplatos`, `reja-mascotas`, `relleno-asiento`); os 9 antigos não têm o campo.
Risco: é o mesmo assunto do B1 da revisão 1 (vender modelo que a Drop Latam não tem). Não deu para conferir as fotos do fornecedor. `quitapelos`: a nota diz "o modelo é rodillo" e a imagem de estúdio mostra uma peça rosa redonda; conferir primeiro. `solar.notas.falta` ainda diz "Refazer as imagens da loja com o modelo certo": apagar se já foi feito.
Conserto: não é de código. Mandar junto da prévia a lista dos 21 com o link da Drop Latam (já está em `notas.link`) e a frase "imagem gerada a partir do modelo parecido; conferir antes de anunciar". Corrigir `potes.notas.estoque` (6785405 parece id, não estoque).

**I7 · Nenhum vídeo em nenhuma página.**
Onde: todas as `#p-*` (0 `<video>`). O padrão de anúncio pede vídeo; os criativos de referência existem só como texto nas Notas.
Conserto para a prévia (igual ao I9 da revisão 1): na galeria, uma miniatura "Video de uso · por grabar", visível só com Notas, com o título de `notas.criativos[0]`. Não usar vídeo de concorrente. Avisar o Vinícius que vídeo é a pendência conhecida.

**I8 · "Pagas al recibir" duas vezes na faixa da primeira dobra.**
Onde: `ul.pg-faixa` de 14 produtos (`org-nevera`, `papel-cocina`, `potes`, `filtro-lavaplatos`, `repisa-ducha`, `tapete-bano`, `escobilla`, `sapatero`, `trapero`, `panos`, `tendedero`, `parrilla`, `aspersor`, `pala`). O JSON já traz o item e `pagina_produto()` (linha ~1029) acrescenta outro.
Conserto: só acrescentar o `<li>` final se nenhum item de `p["faixa"]` contiver "recibir".

### Ajuste

**A1 · "Para la casa" fecha com linha de 4 cartões e um buraco** (aba "Todo", 1440). Limitar a múltiplos de 5 ou completar com um cartão "Ver todo".

**A2 · Preço muito acima do concorrente em 8 produtos.** Pela regra da margem, `panos` 105.900 (ref. 59.900), `pala` 109.900 (59.900), `quitapelos` 110.900 (59.900), `bandas` 104.900 (59.900), `reja-mascotas` 108.900 (69.900), `papel-cocina` 149.900 (94.900), `potes` 146.900 (89.900), `kit-viaje` 122.900 (79.900). Ele autorizou subir; só deixar a lista à vista na nota da home para ele decidir quais vão para anúncio.

**A3 · Notas ligadas no meio da página não mostram nada na tela.** O painel `#pv-notas` fica no topo (posição estática). Ao ligar, rolar até ele ou mostrar um aviso curto "Notas ligadas: painel no topo e selos na página".

**A4 · 7 imagens sem `width`/`height`.** Completar em `build.py` (`_com_dim`).

**A5 · Movimento em laço.** Só `furo` (zona ativa da tábua) e `chama` (campainha pronta), os dois em estado de jogo. Aceitável; não acrescentar outros.

**A6 · Logotipo da Todero** (I7 da revisão 1) segue por decidir; não reavaliado aqui.

## 4. O que está bom e não deve ser mexido

- **Home.** Cara de Mercado Livre só nela: contêiner de 1200 px, carrossel de 7 banners com foto e manchete legível, atalhos por canto, "¿Qué quieres resolver hoy?" com antes/depois, "Llevando dos sale mejor" com a conta verdadeira, blocos por canto com cena. Sem laterais estranhas.
- **Ordem e ritmo do molde drop.** Problema (kicker vermelho) → faixa amarela de oferta → solução com botão → benefícios → passos → detalhe → bloco de oferta escuro → ñapa → o que chega → faixa preta "Pagas cuando llega" → "Otros vs." → confiança → sí/no → perguntas → fecho com foto. É o que ele pediu: vários banners e várias chamadas, alinhados.
- **Banners.** Manchete em HTML sobre degradê, legível nas 5 páginas olhadas, em 1440 e no celular (no celular o texto desce para baixo da foto). Revelação ao rolar funciona; nada em loop.
- **Escada de oferta.** "Ahorras $X" é conta do próprio pedido; a escolha vale na página inteira (caixa, bloco de oferta, fecho, barra fixa e gaveta mostraram $209.900 depois de escolher "Dos zapateros").
- **Barra de compra.** Embaixo no celular, colada sob o cabeçalho no desktop.
- **Gaveta de pedido.** Resumo, escada, ñapa, campos, total "Pagas al recibir", aviso de prévia e tela de confirmação.
- **Carrinho.** Um pacote por produto, "pagas cada uno al recibirlo", sugestão de trocar para o kit, botões de 44 px.
- **As três especiais.** Tábua (escura, laranja), cubos (jogo 2x2, carta e campainha juntos no celular), suporte (estrada). Identidade própria mantida dentro do molde.
- **Técnica.** Console limpo, zero rolagem lateral nas 45 rotas em 1440 e em 375, título da aba por rota, `#marca` com os logotipos certos.
- **Honestidade de vitrine.** Sem preço riscado, estrela, depoimento, contador ou "poco stock" em nenhuma rota; "Foto de ambientación" marcada nas cenas.
