#João Pedro G. Assis – R063AI0
#Willian Armelin S. Moraes – G9945J4
#PROGRAMAÇÃO ORIENTADA A OBJETO II

def cadastro_cliente():
    print("\n Cadastro clientes")
    nome = input("Nome Completo:")
    cpf = input("CPF (000.000.000-00):")
    email = input("E-mail:")
    telefone = input("Telefone ((00)12345-6789):")

    cliente = f"{nome},{cpf},{email},{telefone}\n"

    with open("clientes.txt","a") as arquivo:
        arquivo.write(cliente)

    print("Cliente cadastrado com sucesso!")

def listar_clientes():
    print("\nLista de Clientes:")
    try:
        with open("clientes.txt", "r") as arquivo:
            for linha in arquivo:
                nome,cpf,email,telefone = linha.strip().split(",")
                print(f"Nome:{nome} | CPF:{cpf} | E-mail:{email} | Telefone:{telefone}")
    except FileNotFoundError:
        print("Nenhum cliente cadastrado ainda.")

def menu():
    while True:
        print("\n===MENU===")
        print("1 - Cadastro")
        print("2 - Listar")
        print("3 - Sair")
        opcao = input("Escolha uma opção!")

        if opcao == "1":
            cadastro_cliente()
        elif opcao == "2":
            listar_clientes()
        elif opcao == "3":
            print("Encerrando Sistema!")
            break
        else:
            print("Opção Invalida, Tente Novamente!")


menu()
