import random

letras_maiusculas = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
letras_minusculas = "abcdefghijklmnopqrstuvwxyz"
numeros = "0123456789"
especiais = "!@#$%&*()_+=-{}[];:,.?"


print(" Gerador de Senhas")

tamanho = input("Digite o tamanho da senha (ex: 8, 12, 16): ")
tamanho = int(tamanho)  

print(" Caracteres:")
print("Responda com S (Sim) ou N (Não)")

maiuscula = input("Incluir letras maiúsculas? (S/N): ")
minuscula = input("Incluir letras minúsculas? (S/N): ")
numero = input("Incluir números? (S/N): ")
especial = input("Incluir caracteres especiais? (S/N): ")

caracteres_permitidos = ""

if maiuscula == "S" or maiuscula == "s":
    caracteres_permitidos = caracteres_permitidos + letras_maiusculas
    print(" - Letras maiúsculas incluídas")

if minuscula == "S" or minuscula == "s":
    caracteres_permitidos = caracteres_permitidos + letras_minusculas
    print(" - Letras minúsculas incluídas")


if numero == "S" or numero == "s":
    caracteres_permitidos = caracteres_permitidos + numeros
    print("  - Números incluídos")


if especial == "S" or especial == "s":
    caracteres_permitidos = caracteres_permitidos + especiais
    print("  - Caracteres especiais incluídos")


if len(caracteres_permitidos) == 0:
    print("\nERRO: Opção Inválida")
else:

    print(f"Tamanho da senha: {tamanho} caracteres")
    print(f"Caracteres disponíveis: {len(caracteres_permitidos)} tipos")
    senha = ""
    

    for i in range(tamanho):
        caractere_sorteado = random.choice(caracteres_permitidos)
        senha = senha + caractere_sorteado
    
    print("\n" + "=" * 50)
    print("Sua senha gerada é:")
    print(f"\n{senha}\n")
  

print("8Programa encerrado.")