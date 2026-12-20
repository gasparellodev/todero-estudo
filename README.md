# Lojão Todero · base de estudo

Tudo o que fizemos para montar o **Todero**, a loja de soluções para casa com pagamento na entrega na Colômbia: os 35 produtos, a pesquisa de anúncios na Adminer, os custos na Drop Latam, as imagens feitas no GPT e a loja montada.

**Painel visual (comece por aqui):** https://claude.ai/artifact/Br7kkdiD4ksJyPD4QV6XL2
**Prévia da loja funcionando:** https://claude.ai/artifact/XrujwRyTB5zdR3D4PCND8K

## Como está organizado

| Pasta | O que tem | Quando abrir |
|---|---|---|
| [`1-loja/`](1-loja/) | A prévia da loja (abre no navegador), o `produtos.json` com todos os textos e preços, e o código que monta a página | Para ver a loja inteira ou copiar texto de um produto |
| [`2-produtos/`](2-produtos/) | **Uma pasta por produto**, agrupada pelo canto da casa: ficha com ofertas, custo, margem, link da Drop Latam, o que falta confirmar, fotos da loja e fotos do fornecedor | Para estudar ou subir um produto |
| [`3-pesquisa-adminer/`](3-pesquisa-adminer/) | Os 4 garimpos na Adminer: vídeos e imagens dos anúncios dos concorrentes, prints das páginas deles e uma ficha por produto | Para ver de onde veio cada produto e cada ângulo |
| [`4-estudos/`](4-estudos/) | Os documentos de estratégia: a marca e a home, a arquitetura das páginas dos concorrentes, posicionamentos, revisões, custos da Drop Latam | Para entender o porquê das decisões |
| [`5-artes-gpt/`](5-artes-gpt/) | Os prompts usados no GPT para gerar as fotos ambientadas e as referências do fornecedor | Para refazer ou criar uma imagem nova no mesmo padrão |
| [`COMO-TRABALHAMOS.md`](COMO-TRABALHAMOS.md) | O passo a passo: Adminer, Drop Latam, preço e margem, imagens, Shopify, regras da página | Antes de mexer em qualquer coisa |

## O caminho de um produto

1. **Adminer**: acha o produto que está rodando anúncio na Colômbia (quantos anúncios ativos, quanto cresceu em 7 dias, quais criativos). Fica em `3-pesquisa-adminer/`.
2. **Drop Latam**: confere se existe, quanto custa, estoque e o que o fornecedor garante. O link fica na ficha do produto.
3. **Preço e margem**: escada de ofertas (1, 2 ou 3 unidades) com a nossa margem. A conta está na ficha.
4. **Imagens**: GPT gera as fotos ambientadas a partir da foto do fornecedor. Prompts em `5-artes-gpt/`.
5. **Página**: texto em espanhol da Colômbia que responde às objeções do cliente. Fica em `1-loja/produtos.json`.
6. **Shopify**: sobe como rascunho. Nada é publicado sem OK.

## Avisos

- Os vídeos, imagens e prints de concorrentes em `3-pesquisa-adminer/` são **só referência de estudo**. Não reaproveitar em anúncio nosso: gravamos e geramos o nosso.
- Preços em pesos colombianos (COP). Custos da Drop Latam conferidos entre 19 e 20/12/2026; podem mudar.
- O que está marcado como `[CONFIRMAR]` nas fichas ainda não foi verificado com amostra ou com o fornecedor.
