from src.gerenciador_estoque import (
    cadastrar_produto,
    adicionar_estoque,
    remover_estoque,
    relatorio_estoque,
    relatorio_baixo_estoque,
    relatorio_movimentacoes,
    excluir_produto
)

def menu():
    while True:
        print("\n=== SISTEMA DE CONTROLE DE ESTOQUE ===")
        print("1 - Cadastrar Produto")
        print("2 - Adicionar ao Estoque")
        print("3 - Remover do Estoque")
        print("4 - Relatório de Estoque")
        print("5 - Produtos com Baixo Estoque")
        print("6 - Histórico de Movimentações")
        print("7 - Excluir Produto")
        print("0 - Sair")

        opcao = input("\nEscolha uma opção: ")

        if opcao == "1":
            cadastrar_produto()
        elif opcao == "2":
            adicionar_estoque()
        elif opcao == "3":
            remover_estoque()
        elif opcao == "4":
            relatorio_estoque()
        elif opcao == "5":
            relatorio_baixo_estoque()
        elif opcao == "6":
            relatorio_movimentacoes()
        elif opcao == "7":
            excluir_produto()
        elif opcao == "0":
            print("\nEncerrando o sistema... 👋\n")
            break
        else:
            print("\n❌ Opção inválida! Tente novamente.\n")


if __name__ == "__main__":
    menu()
