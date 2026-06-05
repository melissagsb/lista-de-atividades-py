nome_arquivo = input("Digite o nome do arquivo: ")

try:
  with open(nome_arquivo, 'r' , encoding= 'utf-8') as arquivo:
    conteudo = arquivo.read()
    print("\n Conteúdo do arquivo:")
    print(conteudo)

except FileNotFoundError:
      print("O arquivo não foi encontrado.")