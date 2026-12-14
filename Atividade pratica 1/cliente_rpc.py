import xmlrpc.client

ENDERECO = "127.0.0.1"
PORTA= "8000"

cliente = xmlrpc.client.ServerProxy(f"http://{ENDERECO}:{PORTA}")


while True:

    print("--- Realizando operações matemáticas elementares com RPC")
    print("1 - Somar")
    print("2 - Multiplicar")
    print("3 - Subtrair")
    print("4 - Divisão")
    print("0 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "0":
        print("Encerrando cliente...")
        break

    if opcao == "1" or opcao == "2" or opcao == "3" or opcao :

        try:
            a = float(input("Digite o primeiro número: "))
            b = float(input("Digite o segundo número: "))

            if opcao == "1":
                resultado = cliente.somar(a, b)
            elif opcao == "2":
                resultado = cliente.multiplicar(a, b)
            elif opcao == "3":
                resultado = cliente.subtracao(a, b)
            elif opcao == "4":
                resultado = cliente.divisao(a, b)

            print(f"Resultado: {resultado}")
            _ = input("Pressione uma tecla para continuar...")
            print("\n\n\n\n")

        except Exception as erro:
            print("Erro ao comunicar com o servidor:")
            print(erro)

    else:
        print("Opção inválida.")
