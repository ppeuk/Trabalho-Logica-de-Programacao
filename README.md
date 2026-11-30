**Café da Praça: Análise de Vendas**

Trabalho de Python da aula de Lógica de Programação.

**Sobre a empresa**

Escolhemos uma cafeteria fictícia, o Café da Praça, em Campinas. Ela vende brigadeiro, bolo de cenoura, pão de queijo, suco de laranja, coxinha, cappuccino e café expresso. Os produtos ficam em três categorias: Doces, Salgados e Bebidas.

A ideia é que o dono veja como foram as vendas de outubro de 2026 e consiga planejar novembro. As vendas estão em um CSV e as metas em um JSON separado, por isso o programa abre os dois arquivos e monta o relatório.

**Arquivos**

vendas.csv: as vendas de outubro. Cada linha tem data, produto, categoria, quantidade, preço e forma de pagamento, separados por ponto e vírgula.

configuracao.json: os dados da empresa, a meta de faturamento do mês, o orçamento de despesas e a meta de cada categoria.

analise.py: o programa.

README.md: este arquivo.

**O que o programa faz**

Primeiro ele lê o CSV com csv.DictReader e o JSON com json.load(). Para cada venda, multiplica o preço pela quantidade e guarda o resultado em uma lista. Duas funções que fizemos, calculartotal() e calcularmedia(), trabalham em cima dessa lista, e usamos max() e min() para achar a maior e a menor venda.

Também tem dois dicionários. Um conta as unidades vendidas de cada produto e o outro soma o faturamento de cada categoria, e é com eles que o programa descobre o produto mais vendido e quais categorias bateram a meta. No fim ele compara o faturamento com a meta do mês e com o orçamento de despesas.

**Como executar**

Precisa ter o Python instalado. Não precisa instalar mais nada, porque o csv e o json já vêm com ele. É só baixar os arquivos, colocar tudo na mesma pasta e rodar: python analise.py

**Resultado**

A cafeteria faturou R$ 1.275,50, que é 85% da meta de R$ 1.500,00, então faltaram R$ 224,50. O produto mais vendido foi o café expresso, com 55 unidades. Só a categoria Doces bateu a meta. Mesmo assim, o faturamento cobriu o orçamento de despesas de R$ 1.000,00 e ainda sobraram R$ 275,50.
