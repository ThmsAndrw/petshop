from menu import mostrarMenu
from lerDados import carregarDados

def caclularBanho(peso):
    return (peso * 2.5)

def main():
    opcao = mostrarMenu()
    cachorros = carregarDados()

    while opcao != 0:
        if opcao >= 1 and opcao <= 6:
            cachorrosLista = list(cachorros)
            print("Raça: ", cachorrosLista[opcao - 1])
            print("Peso: ", cachorros[cachorrosLista[opcao -1]])
            print("Valor do banho: R$ ", caclularBanho(cachorros[cachorrosLista[opcao - 1]]))
            opcao = mostrarMenu()
        else:
            print("Opção inválida, tente novamente.")
            opcao = mostrarMenu()
    
    print("Obrigado por usar nosso sistema, até mais!")
    
main()