num = float(input("Informe um número inteiro para ver a tabuada: "))

try:
    num = int(num)

except ValueError:
    print("O numéro informado não é um número inteiro.")

print(f"A tabuada do número {num} é: ")
for i in range(1, 11):
    resultado = num * i
    print(f"{num} x {i} = {resultado}")
