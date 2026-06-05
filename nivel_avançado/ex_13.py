print(" Registro de logs")
import datetime

nome_arquivo = "registro_logs.txt"

print(f"As mensagens serão salvas no arquivo: {nome_arquivo}")

while True:
    
    print("Nova mensagem de log:")
    
    print("Tipos de log disponíveis:")
    print("1- INFO (informação)")
    print("2- WARNING (atenção)")
    print("3- ERROR (erro)")
    
    tipo_opcao = input("Escolha o tipo (1/2/3): ")
    
    if tipo_opcao == "1":
        tipo = "INFO"
    elif tipo_opcao == "2":
        tipo = "WARNING"
    elif tipo_opcao == "3":
        tipo = "ERROR"
    else:
        print("Opção inválida. Usando INFO como padrão.")
        tipo = "INFO"
    
    mensagem = input("Digite a mensagem de log: ")
    
    agora = datetime.datetime.now()
    
    timestamp = agora.strftime("%Y-%m-%d %H:%M:%S")

    linha_log = f"{timestamp} - {tipo} - {mensagem}"
    

    arquivo = open(nome_arquivo, 'a')
    arquivo.write(linha_log + "\n")  
    arquivo.close()

    print("Mensagem salva com sucesso")
    print(f"   {linha_log}")
    

    print("\n" + "-" * 40)
    continuar = input("Deseja registrar outra mensagem? (S/N): ")
    
    if continuar == "N" or continuar == "n":
        print("\nEncerrando programa...")
        break
    elif continuar == "S" or continuar == "s":
        continue  # Continua o loop
    else:
        print("Resposta inválida. Encerrando...")
        break


print(f"Todas as mensagens foram salvas em: {nome_arquivo}")

