from lerDados import carregarDados

def mostrarMenu():
    dados = carregarDados()
    cachorros = list(dados)
    count = 1
    print("===========PETSHOP===========\n")
    for cachorro in cachorros:
        print(count, " - ", cachorro)
        count += 1
    print("0  -  Sair")
    opcao = int(input("Digite sua opção: "))
    return(opcao)