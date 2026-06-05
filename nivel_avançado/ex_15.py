import csv

produtos = []
quantidades = []
precos = []

with open("vendas.csv", 'r') as arquivo:
    leitor = csv.reader(arquivo)
    next(leitor) 
    
    for linha in leitor:
        produtos.append(linha[0])
        quantidades.append(int(linha[1]))
        precos.append(float(linha[2]))

total = 0
for i in range(len(produtos)):
    total = total + (quantidades[i] * precos[i])

mais_vendido = produtos[0]
maior_qtd = quantidades[0]

for i in range(len(produtos)):
    if quantidades[i] > maior_qtd:
        maior_qtd = quantidades[i]
        mais_vendido = produtos[i]

print("Total de vendas:", total)
print("Produto mais vendido:", mais_vendido)