palavra = input("Digite uma palavra ou frase: ")

contador = 0

for letra in palavra:
    
    if letra == 'a':
        contador = contador + 1
    if letra == 'e':
        contador = contador + 1
    if letra == 'i':
        contador = contador + 1
    if letra == 'o':
        contador = contador + 1
    if letra == 'u':
        contador = contador + 1
    
   
    if letra == 'A':
        contador = contador + 1
    if letra == 'E':
        contador = contador + 1
    if letra == 'I':
        contador = contador + 1
    if letra == 'O':
        contador = contador + 1
    if letra == 'U':
        contador = contador + 1
        
print("A palavra/frase tem", contador, "vogais")