from lerDados import carregarDados

def mostrarMenu():
    dados = carregarDados()
    cachorros = list(dados)
    print("===========PETSHOP===========\n")
    for i, cachorro in enumerate(cachorros, start=1):
        print(i, " - ", cachorro)
    print("0  -  Sair")
    opcao = int(input("Digite sua opção: "))
    return(opcao)