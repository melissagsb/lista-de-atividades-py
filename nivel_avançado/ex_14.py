print("Validador de CPF")
def validar_cpf(cpf):
 
    cpf_limpo = ""
    
    for caractere in cpf:
        if caractere >= '0' and caractere <= '9':
            cpf_limpo = cpf_limpo + caractere
    
    if len(cpf_limpo) != 11:
        return False
    
    primeiro_digito = cpf_limpo[0]
    todos_iguais = True
    
    for digito in cpf_limpo:
        if digito != primeiro_digito:
            todos_iguais = False
            break
    
    if todos_iguais == True:
        return False
   
    soma = 0
    peso = 10
    
    for i in range(9):  
        digito = int(cpf_limpo[i])  
        soma = soma + (digito * peso)
        peso = peso - 1 

    resto = (soma * 10) % 11
    if resto == 10:
        primeiro_verificador = 0
    else:
        primeiro_verificador = resto
    
    if primeiro_verificador != int(cpf_limpo[9]):
        return False
    
    soma = 0
    peso = 11
    
    for i in range(10):  
        digito = int(cpf_limpo[i])
        soma = soma + (digito * peso)
        peso = peso - 1
    
    resto = (soma * 10) % 11
    if resto == 10:
        segundo_verificador = 0
    else:
        segundo_verificador = resto
    
    if segundo_verificador != int(cpf_limpo[10]):
        return False
    
    return True


cpf_teste = input("Digite o CPF: ")

if validar_cpf(cpf_teste):
    print(f"CPF {cpf_teste} é VÁLIDO!")
else:
    print(f" CPF {cpf_teste} é INVÁLIDO!")
