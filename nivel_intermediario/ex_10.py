print("Conversor de tempaeratura")

def celsius_para_fahrenheit(celsius):
    return (celsius * 9/5) + 32

def fahrenheit_para_celsius(fahrenheit):
    return (fahrenheit - 32) * 5/9


print("1- Celsius para Fahrenheit")
print("2- Fahrenheit para Celsius")
opcao = input("Escolha: ")

if opcao == "1":
    c = float(input("Celsius: "))
    f = celsius_para_fahrenheit(c)
    print(f"{c}°C = {f}°F")
elif opcao == "2":
    f = float(input("Fahrenheit: "))
    c = fahrenheit_para_celsius(f)
    print(f"{f}°F = {c}°C")
else:
    print("Opção inválida")