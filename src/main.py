
from datetime import date

from categoria import Categoria
from receita import Receita
from despesa import Despesa
from controle_financeiro import ControleFinanceiro


def exibir_menu():
    print("\n===== CONTROLE FINANCEIRO =====")
    print("1 - Cadastrar receita")
    print("2 - Cadastrar despesa")
    print("3 - Listar transações")
    print("4 - Consultar saldo")
    print("5 - Cadastrar categoria")
    print("6 - Listar categorias")
    print("7 - Ver situação financeira")
    print("8 - Sair")
    print("9 - Remover transação")
    print("10 - Filtrar transações por categoria")
    print("11 - Consultar média das despesas")
    print("12 - Consultar maior despesa")
    print("13 - Consultar total de receitas")
    print("14 - Consultar total de despesas")


def selecionar_categoria(categorias):
    if not categorias:
        print("Cadastre uma categoria primeiro.")
        return None

    print("\nCategorias:")

    for i, categoria in enumerate(categorias, start=1):
        print(f"{i} - {categoria.nome}")

    try:
        escolha = int(input("Escolha a categoria: "))

        if escolha < 1 or escolha > len(categorias):
            print("Categoria inválida!")
            return None

        return categorias[escolha - 1]

    except ValueError:
        print("Digite um número válido!")
        return None


def listar_transacoes(controle):
    transacoes = controle.listarTransacoes()

    if not transacoes:
        print("Nenhuma transação cadastrada.")
        return

    print("\n===== TRANSAÇÕES =====")

    for i, transacao in enumerate(transacoes, start=1):
        print(
            f"{i} - {transacao.data} | "
            f"{transacao.descricao} | "
            f"R$ {transacao.valor:.2f} | "
            f"{transacao.categoria.nome}"
        )


def main():
    controle = ControleFinanceiro()
    categorias = controle.categorias

    while True:
        exibir_menu()

        opcao = input("\nEscolha uma opção: ")

        if opcao == "1":
            descricao = input("Descrição da receita: ")

            try:
                valor = float(input("Valor da receita: R$ "))
                categoria = selecionar_categoria(categorias)

                if categoria is None:
                    continue

                receita = Receita(
                    descricao,
                    valor,
                    date.today(),
                    categoria
                )

                controle.adicionarTransacao(receita)
                print("Receita cadastrada com sucesso!")

            except (ValueError, OSError) as erro:
                print(f"Erro: {erro}")

        elif opcao == "2":
            descricao = input("Descrição da despesa: ")

            try:
                valor = float(input("Valor da despesa: R$ "))
                categoria = selecionar_categoria(categorias)

                if categoria is None:
                    continue

                despesa = Despesa(
                    descricao,
                    valor,
                    date.today(),
                    categoria
                )

                controle.adicionarTransacao(despesa)
                print("Despesa cadastrada com sucesso!")

            except (ValueError, OSError) as erro:
                print(f"Erro: {erro}")

        elif opcao == "3":
            listar_transacoes(controle)

        elif opcao == "4":
            saldo = controle.calcularSaldo()
            print(f"\nSaldo atual: R$ {saldo:.2f}")

        elif opcao == "5":
            nome = input("Nome da categoria: ")
            descricao = input("Descrição da categoria: ")

            try:
                categoria = Categoria(nome, descricao)
                controle.adicionarCategoria(categoria)
                print("Categoria cadastrada com sucesso!")

            except (ValueError, AttributeError, OSError) as erro:
                print(f"Erro: {erro}")

        elif opcao == "6":
            if not categorias:
                print("Nenhuma categoria cadastrada.")
            else:
                print("\n===== CATEGORIAS =====")

                for categoria in categorias:
                    print(f"{categoria.nome} - {categoria.descricao}")

        elif opcao == "7":
            print(controle.verificarSituacao())

        elif opcao == "8":
            print("Encerrando o sistema...")
            break

        elif opcao == "9":
            listar_transacoes(controle)

            if not controle.listarTransacoes():
                continue

            try:
                escolha = int(input("\nDigite o número da transação que deseja remover: "))

                if escolha < 1 or escolha > len(controle.listarTransacoes()):
                    print("Transação inválida!")
                    continue

                transacao = controle.listarTransacoes()[escolha - 1]

                if controle.removerTransacao(transacao):
                    print("Transação removida com sucesso!")

            except ValueError:
                print("Digite um número válido!")

            except OSError as erro:
                print(f"Erro ao salvar os dados: {erro}")

        elif opcao == "10":
            categoria = selecionar_categoria(categorias)

            if categoria is None:
                continue

            transacoes = controle.filtrarPorCategoria(categoria)

            if not transacoes:
                print("Nenhuma transação encontrada nessa categoria.")
            else:
                print(f"\n===== TRANSAÇÕES: {categoria.nome} =====")

                for transacao in transacoes:
                    print(
                        f"{transacao.data} | "
                        f"{transacao.descricao} | "
                        f"R$ {transacao.valor:.2f}"
                    )

        elif opcao == "11":
            media = controle.calcularMediaDespesas()
            print(f"\nMédia das despesas: R$ {media:.2f}")

        elif opcao == "12":
            maior = controle.obterMaiorDespesa()

            if maior is None:
                print("Nenhuma despesa cadastrada.")
            else:
                print("\n===== MAIOR DESPESA =====")
                print(maior)

        elif opcao == "13":
            total = controle.calcularTotalReceitas()
            print(f"\nTotal de receitas: R$ {total:.2f}")

        elif opcao == "14":
            total = controle.calcularTotalDespesas()
            print(f"\nTotal de despesas: R$ {total:.2f}")

        else:
            print("Opção inválida!")


if __name__ == "__main__":
    main()
