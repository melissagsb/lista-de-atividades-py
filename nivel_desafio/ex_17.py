class ContaBancaria:
    def __init__(self, numero_conta, titular, saldo=0):
        self.numero_conta = numero_conta
        self.titular = titular
        self.saldo = saldo
    
    def depositar(self, valor):
        if valor > 0:
            self.saldo = self.saldo + valor
            return True
        return False
    
    def sacar(self, valor):
        if valor > 0 and self.saldo >= valor:
            self.saldo = self.saldo - valor
            return True
        return False
    
    def verificar_saldo(self):
        return self.saldo


class Cliente:
    def __init__(self, nome, cpf):
        self.nome = nome
        self.cpf = cpf
        self.contas = []


class Banco:
    def __init__(self, nome):
        self.nome = nome
        self.clientes = []
        self.numero_conta = 1000
    
    def adicionar_cliente(self, cliente):
        self.clientes.append(cliente)
    
    def criar_conta(self, cliente, saldo=0):
        conta = ContaBancaria(self.numero_conta, cliente.nome, saldo)
        cliente.contas.append(conta)
        self.numero_conta = self.numero_conta + 1
        return conta
    
    def buscar_cliente(self, cpf):
        for cliente in self.clientes:
            if cliente.cpf == cpf:
                return cliente
        return None
    
    def buscar_conta(self, numero):
        for cliente in self.clientes:
            for conta in cliente.contas:
                if conta.numero_conta == numero:
                    return conta
        return None


banco = Banco("Banco Python")

while True:
    print("SISTEMA BANCÁRIO")
    print("1- Cadastrar cliente")
    print("2- Criar conta")
    print("3- Depositar")
    print("4- Sacar")
    print("5- Ver saldo")
    print("6- Buscar cliente")
    print("7- Listar clientes")
    print("8- Sair")
    
    opcao = input("\nEscolha uma opção: ")
    
    if opcao == "1":
        nome = input("Nome do cliente: ")
        cpf = input("CPF: ")
        cliente = Cliente(nome, cpf)
        banco.adicionar_cliente(cliente)
        print("Cliente cadastrado.")
    
    elif opcao == "2":
        cpf = input("CPF do cliente: ")
        cliente = banco.buscar_cliente(cpf)
        if cliente is not None:
            saldo = float(input("Saldo inicial: R$ "))
            conta = banco.criar_conta(cliente, saldo)
            print(f"Conta {conta.numero_conta} criada!")
        else:
            print("Cliente não encontrado")
    
    elif opcao == "3":
        num = int(input("Número da conta: "))
        conta = banco.buscar_conta(num)
        if conta is not None:
            valor = float(input("Valor do depósito: R$ "))
            if conta.depositar(valor):
                print("Depósito realizado")
            else:
                print("Valor inválido")
        else:
            print("Conta não encontrada")
    
    elif opcao == "4":
        num = int(input("Número da conta: "))
        conta = banco.buscar_conta(num)
        if conta is not None:
            valor = float(input("Valor do saque: R$ "))
            if conta.sacar(valor):
                print("Saque realizado")
            else:
                print("Saldo insuficiente ou valor inválido")
        else:
            print("Conta não encontrada")
    
    elif opcao == "5":
        num = int(input("Número da conta: "))
        conta = banco.buscar_conta(num)
        if conta is not None:
            print(f"Saldo: R$ {conta.verificar_saldo():.2f}")
        else:
            print("Conta não encontrada")
    
    elif opcao == "6":
        cpf = input("CPF do cliente: ")
        cliente = banco.buscar_cliente(cpf)
        if cliente is not None:
            print(f"Cliente: {cliente.nome}")
            for conta in cliente.contas:
                print(f"  Conta {conta.numero_conta}: R$ {conta.saldo:.2f}")
        else:
            print("Cliente não encontrado!")
    
    elif opcao == "7":
        print("\nClientes do banco:")
        for cliente in banco.clientes:
            print(f"\n{cliente.nome} - CPF: {cliente.cpf}")
            for conta in cliente.contas:
                print(f"  Conta {conta.numero_conta}: R$ {conta.saldo:.2f}")
    
    elif opcao == "8":
        print("Saindo do sistema.")
        break
    
    else:
        print("Opção inválida")