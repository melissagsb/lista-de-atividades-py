print("Crie sua lista de compras")
lista_compras = []

while True:
    print("\n1-Adicionar")
    print("2 -Remover")
    print("3-Ver lista")
    print("4-Sair")
    
    opcao = input("Opção: ")
    
    if opcao == "1":
        item = input("Item: ")
        lista_compras.append(item)
        print("Adicionado!")
    
    elif opcao == "2":
        if len(lista_compras) == 0:
            print("Lista vazia!")
        else:
            print("Lista:", lista_compras)
            item = input("Digite o nome do item para remover: ")
            if item in lista_compras:
                lista_compras.remove(item)
                print("Removido!")
            else:
                print("Item não encontrado!")
    
    elif opcao == "3":
        print("Sua lista:", lista_compras)
    
    elif opcao == "4":
        print("Tchau!")
        break
    
    else:
        print("Opção inválida!")