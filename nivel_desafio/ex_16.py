
#Criando arquivo csv
import pandas as pd

dados = {
    'Nome': ['Melissa', 'Israel', 'Otto', 'Sofia', 'Rui'],
    'Idade': [21, 20, 6, 18, 4],
    'Cidade': ['Salvador', 'Manaus', 'Biritinga', 'Salvador', 
               'Biritinga'],
    'Renda': [2500.00, 4500.00, 3200.00, 5800.00, 3800.00]
}

df = pd.DataFrame(dados)

df.to_csv('dados_clientes.csv', index=False)

print("Arquivo CSV salvo")
print("Dados criados:")
print(df)







#Programa
import pandas as pd

print("Análise de dados")
print()


print("Carregando dados")
df = pd.read_csv('dados_clientes.csv')
print("Dados carregados")
print()
print("Mostrando os dados:")
print(df)
print()

print("Médias")
media_idade = df['Idade'].mean()
media_renda = df['Renda'].mean()
print(f"Média de idade: {media_idade:.1f} anos")
print(f"Média de renda: R$ {media_renda:.2f}")
print()

print("Cidade com mais clientes")
clientes_por_cidade = df['Cidade'].value_counts()
print("Quantidade por cidade:")
print(clientes_por_cidade)
print()


cidade_top = clientes_por_cidade.index[0]
quantidade_top = clientes_por_cidade.iloc[0]
print(f"Cidade com mais clientes: {cidade_top}")
print(f"Total de clientes: {quantidade_top}")
print()


print("Filtrar por renda")
valor = float(input("Digite o valor mínimo da renda: R$ "))


clientes_filtrados = df[df['Renda'] > valor]

print(f"\nClientes com renda acima de R$ {valor:.2f}:")
print(f"Total encontrado: {len(clientes_filtrados)}")
print()

if len(clientes_filtrados) > 0:
    print("Clientes filtrados:")
    for i in range(len(clientes_filtrados)):
        nome = clientes_filtrados.iloc[i]['Nome']
        cidade = clientes_filtrados.iloc[i]['Cidade']
        renda = clientes_filtrados.iloc[i]['Renda']
        print(f"  - {nome} | {cidade} | R$ {renda:.2f}")
else:
    print("Nenhum cliente encontrado")

print()
