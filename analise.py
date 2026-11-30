# Trabalho prático - Café da Praça
# Análise das vendas usando os arquivos vendas.csv e configuracao.json

import csv
import json


# função que soma os valores de uma lista
def calculartotal(valores):
    total = 0
    for valor in valores:
        total += valor
    return total


# função que calcula a média dos valores de uma lista
def calcularmedia(valores):
    total = 0
    for valor in valores:
        total = total + valor
    media = total / len(valores)
    return media


# leitura do arquivo JSON com as informações da empresa
with open("configuracao.json", "r", encoding="utf-8") as arquivo:
    empresa = json.load(arquivo)

print(f"Empresa: {empresa['empresa']}")
print(f"Período: {empresa['periodo']}")
print()

# leitura do arquivo CSV com as vendas
valores = []
vendas = 0
unidades = 0
produtos = {}
faturamentos = {}

with open("vendas.csv", "r", encoding="utf-8", newline="") as arquivo:
    leitor = csv.DictReader(arquivo, delimiter=";")

    for linha in leitor:
        produto = linha["produto"]
        categoria = linha["categoria"]
        quantidade = int(linha["quantidade"])
        preco = float(linha["preco"])

        # valor total da venda
        venda = quantidade * preco
        valores.append(venda)

        # contador e acumulador
        vendas += 1
        unidades += quantidade

        # quantidade vendida de cada produto
        if produto in produtos:
            produtos[produto] += quantidade
        else:
            produtos[produto] = quantidade

        # faturamento de cada categoria
        if categoria in faturamentos:
            faturamentos[categoria] += venda
        else:
            faturamentos[categoria] = venda

        print(f"{linha['data']} - {produto}: {quantidade} x R$ {preco:.2f} = R$ {venda:.2f}")

# faturamento total do período
faturamento = calculartotal(valores)
media = calcularmedia(valores)

print()
print(f"Faturamento total: R$ {faturamento:.2f}")
print(f"Vendas registradas: {vendas}")
print(f"Unidades vendidas: {unidades}")
print(f"Média por venda: R$ {media:.2f}")
print(f"Maior venda: R$ {max(valores):.2f}")
print(f"Menor venda: R$ {min(valores):.2f}")

# produto com maior quantidade vendida
maisvendido = ""
maior = 0

for produto in produtos:
    if produtos[produto] > maior:
        maior = produtos[produto]
        maisvendido = produto

print()
print("Unidades vendidas por produto:")
for produto in produtos:
    print(f"{produto}: {produtos[produto]}")
print(f"Produto mais vendido: {maisvendido} ({maior} unidades)")

# faturamento de cada categoria comparado com a meta da categoria
print()
print("Faturamento por categoria:")
for categoria in empresa["categorias"]:
    valor = faturamentos[categoria]
    metacat = empresa["metas"][categoria]

    if valor >= metacat:
        print(f"{categoria}: R$ {valor:.2f} - meta de R$ {metacat:.2f} atingida")
    else:
        print(f"{categoria}: R$ {valor:.2f} - meta de R$ {metacat:.2f} não atingida")

# comparação com a meta de faturamento
meta = empresa["meta"]
porcentagem = faturamento / meta * 100

print()
print(f"Meta de faturamento: R$ {meta:.2f}")
print(f"Porcentagem atingida: {porcentagem:.1f}%")

if faturamento >= meta:
    print("Parabéns! A meta do mês foi atingida.")
else:
    falta = meta - faturamento
    print(f"A meta não foi atingida. Faltaram R$ {falta:.2f}.")

# comparação com o orçamento de despesas
despesas = empresa["orcamento"]
saldo = faturamento - despesas

print()
print(f"Orçamento de despesas: R$ {despesas:.2f}")

if saldo >= 0:
    print(f"O faturamento cobre as despesas. Sobram R$ {saldo:.2f}.")
else:
    print(f"O faturamento não cobre as despesas. Faltam R$ {-saldo:.2f}.")
