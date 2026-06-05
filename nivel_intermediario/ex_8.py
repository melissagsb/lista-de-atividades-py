print("Crie sua agenda de contatos pessoais")
agenda = []

while True:
    print("\n1-Adicionar")
    print("2-Buscar")
    print("3-Listar")
    print("4-Sair")
    
    opcao = input("Escolha: ")
    
    if opcao == "1":
        print("\nNovo contato:")
        nome = input("Nome: ")
        telefone = input("Telefone: ")
        email = input("Email: ")
        

        contato = {"nome": nome, "telefone": telefone, "email": email}
        
        agenda.append(contato)
        print("Contato registrado")
    
    elif opcao == "2":
        if len(agenda) == 0:
            print("Agenda vazia")
        else:
            nome_busca = input("Nome para buscar: ")
            achei = False
            
            for c in agenda:
                if c["nome"] == nome_busca:
                    print("\nEncontrei:")
                    print("Nome:", c["nome"])
                    print("Telefone:", c["telefone"])
                    print("Email:", c["email"])
                    achei = True
                    break
            
            if achei == False:
                print("Não foram encontrados resultados para", nome_busca)
    
    elif opcao == "3":
        if len(agenda) == 0:
            print("Agenda vazia")
        else:
            print("\nMinha agenda:")
            for c in agenda:
                print(c["nome"], "-", c["telefone"], "-", c["email"])
    
    elif opcao == "4":
        print("Adeus")
        break
    
    else:
        print("Opção inválida")