import pandas as pd
import matplotlib.pyplot as plt

print("Criando arquivo de dados...")

dados = {
    'Nome': ['Melissa', 'Israel', 'Otto', 'Sofia', 'Rui'],
    'Idade': [21, 20, 6, 18, 4],
    'Cidade': ['Salvador', 'Manaus', 'Biritinga', 'Salvador', 
               'Biritinga'],
    'Renda': [2500.00, 4500.00, 3200.00, 5800.00, 3800.00]
}

df = pd.DataFrame(dados)
df.to_csv('dados_clientes.csv', index=False)
print("Dados criados com sucesso!\n")



print("Carregando dados do CSV")
df = pd.read_csv('dados_clientes.csv')
print("Dados carregados")
print("\nDados completos:")
print(df)


clientes_por_cidade = df['Cidade'].value_counts()
print("Clientes por cidade:")
print(clientes_por_cidade)


plt.figure(figsize=(10, 5))  


cidades = clientes_por_cidade.index.tolist()  
quantidades = clientes_por_cidade.values.tolist()  


barras = plt.bar(cidades, quantidades, color=['blue', 'green', 'orange'])


plt.title('Distribuição de Clientes por Cidade', fontsize=14)
plt.xlabel('Cidades', fontsize=12)
plt.ylabel('Número de Clientes', fontsize=12)

for barra in barras:
    altura = barra.get_height()
    plt.text(barra.get_x() + barra.get_width()/2., altura,
             f'{int(altura)}',
             ha='center', va='bottom')

plt.tight_layout()
plt.savefig('grafico_barras_cidades.png')
plt.show()

print("Gráfico de barras criado. (salvo como 'grafico_barras_cidades.png')")
print()


print("Criando histograma de idades.")


plt.figure(figsize=(10, 5))

plt.hist(df['Idade'], bins=5, color='lightblue', edgecolor='black')


plt.title('Distribuição de Idades dos Clientes', fontsize=14)
plt.xlabel('Idade', fontsize=12)
plt.ylabel('Número de Clientes', fontsize=12)


media_idade = df['Idade'].mean()
plt.axvline(media_idade, color='red', linestyle='--', linewidth=2, 
            label=f'Média: {media_idade:.1f} anos')
plt.legend()


plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('grafico_histograma_idades.png')
plt.show()

print("Histograma criado (salvo como 'grafico_histograma_idades.png')")
print()

print("Criando gráfico de renda média por cidade.")


renda_por_cidade = df.groupby('Cidade')['Renda'].mean()
print("Renda média por cidade:")
print(renda_por_cidade)

plt.figure(figsize=(10, 5))


barras_renda = plt.bar(renda_por_cidade.index, renda_por_cidade.values, 
                        color=['lightblue', 'lightgreen', 'lightcoral'])

plt.title('Renda Média por Cidade', fontsize=14)
plt.xlabel('Cidades', fontsize=12)
plt.ylabel('Renda Média (R$)', fontsize=12)

for barra in barras_renda:
    altura = barra.get_height()
    plt.text(barra.get_x() + barra.get_width()/2., altura,
             f'R$ {altura:.2f}',
             ha='center', va='bottom')

plt.tight_layout()
plt.savefig('grafico_renda_cidades.png')
plt.show()

print("Gráfico de renda criado. (salvo como 'grafico_renda_cidades.png')")
print()
