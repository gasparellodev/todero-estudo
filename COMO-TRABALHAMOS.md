# Como trabalhamos no Todero

O passo a passo que usamos para escolher, precificar e montar cada produto. Siga nesta ordem.

## 1. Adminer: achar o que está vendendo

- Acesso pela conta do Léo. A pesquisa foi feita pelo GPT (agente) navegando na Adminer com essa conta.
- O que olhamos em cada produto: **anúncios ativos**, **variação em 7 dias**, **quantos anunciantes** e **há quanto tempo roda**. Muitos anúncios ativos e crescendo indicam que alguém está lucrando.
- Baixamos de 3 a 6 criativos por produto, o print da página do concorrente e a foto do produto. Tudo fica em `3-pesquisa-adminer/`, uma pasta por produto, com a `ficha.md`.
- Foram 4 rodadas:
  - `garimpo-1-anuncios`: a primeira amostra (Pelafácil, Solarmax, Pijama de colorir);
  - `garimpo-2`: 17 produtos da primeira lista;
  - `garimpo-3`: produtos por canto da casa;
  - `garimpo-4`: o suporte que parece de console, o Gamepad X e as 22 páginas de concorrentes estudadas, com a `SINTESE.md`.
- Os criativos dos concorrentes são **só para estudo** (gancho, ângulo, ritmo). Nunca reaproveitar o vídeo ou a imagem deles.

## 2. Drop Latam: conferir custo e fornecedor

- Só consulta. Não clicar em «Enviar al cliente», «Solicitar muestra», importar, favoritar nem mexer em configuração.
- Na página do produto, as abas são Detalles, Garantías e Recursos. Anotamos:
  - custo;
  - estoque;
  - cidade do fornecedor;
  - o que vem na caixa;
  - medidas;
  - a garantia (os 6 que conferimos dão **10 dias** para produto incompleto, com defeito, quebrado ou diferente).
- O link de cada produto está na ficha em `2-produtos/`. Os custos de todos os candidatos estão em `4-estudos/custos-drop-latam/`.
- O que o fornecedor diz e não dá para provar (horas de bateria, IP65, «cualquier juego») **não vai para a loja** até testar com amostra.

## 3. Preço e margem

A regra está em `1-loja/codigo/` e na ficha de cada produto. Frete estimado de **$ 24.000** por pedido.

- **Primeira oferta (P1)**: o maior valor entre o preço do concorrente e o custo + $ 89.333, arredondado para cima até terminar em 900. Os $ 89.333 garantem uma margem conservadora de $ 20.000.
- **Segunda oferta**: 2 unidades. O maior valor entre 2 × custo + $ 106.000 e 1,5 × P1.
- **Terceira oferta** (quando faz sentido): 3 unidades. O maior valor entre 3 × custo + $ 106.000 e 2 × P1.
- **Margem otimista** = 0,75 × (preço − custo) − frete. Conta que 75% dos pedidos são entregues.
- **Margem conservadora** = 0,6 × (preço − custo) − 1,4 × frete. Conta que só 60% são entregues e que a recusa paga frete de volta.
- **Teto de anúncio por venda** = 70% da margem conservadora.

## 4. Imagens no GPT

- Para cada produto: foto de estúdio, foto do problema («antes»), foto da solução em uso e foto de detalhe.
- Usamos a foto do fornecedor como referência, para o produto sair igual ao que chega na casa do cliente.
- Os prompts estão em `5-artes-gpt/prompts2/` e as referências em `5-artes-gpt/ref-drop/`. O script `gerar2b.sh` roda o GPT/Codex com prompt e referência.
- Conferimos cada imagem à mão: quantidade certa (ex.: 1 estaca com 6 luzes), sem acessório que não vem na caixa, sem marca de terceiros.

## 5. Página do produto

- Texto em **espanhol da Colômbia**, com:
  - gancho;
  - problema e solução;
  - «Lo que ganas» e «Así se usa»;
  - comparação com o jeito de hoje;
  - medidas;
  - objeções;
  - o que vem na caixa;
  - ficha técnica;
  - para quem serve e para quem não serve;
  - como funciona o pagamento na entrega;
  - perguntas frequentes.
- Tudo está em `1-loja/produtos.json`. A anatomia das páginas dos concorrentes que copiamos (estrutura, não conteúdo) está em `4-estudos/loja/ARQUITETURA-CONCORRENTES.md` e em `3-pesquisa-adminer/garimpo-4/SINTESE.md`.

**Regras de honestidade.** Nenhum destes itens entra na loja:

- preço riscado;
- estrelas ou avaliações inventadas;
- depoimento inventado;
- contador de vendidos;
- contagem regressiva;
- escassez falsa;
- «envío gratis»;
- «garantía»;
- prazo de entrega em dias;
- promessa de desempenho que não medimos;
- nome de marca de terceiros (ex.: o console do gamepad).

## 6. Shopify

- Os produtos sobem como **rascunho**. Nada é publicado sem OK do Vinícius e do Léo.
- O formulário de pagamento na entrega é o **Releasit**, e o app precisa ser instalado na loja.
- Antes de publicar, ainda falta confirmar:
  - o prazo de entrega por cidade;
  - o fluxo de troca com a transportadora;
  - os itens marcados com `[CONFIRMAR]` nas fichas.
