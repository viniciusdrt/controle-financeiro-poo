
import csv
from pathlib import Path
from datetime import date

from categoria import Categoria
from receita import Receita
from despesa import Despesa


class Persistencia:
    def __init__(self):
        self.pasta = Path(__file__).resolve().parent.parent / "dados"
        self.pasta.mkdir(exist_ok=True)

        self.arquivo_categorias = self.pasta / "categorias.csv"
        self.arquivo_transacoes = self.pasta / "transacoes.csv"

    def salvarCategorias(self, categorias):
        with open(self.arquivo_categorias, "w",
                  newline="", encoding="utf-8") as arquivo:
            escritor = csv.writer(arquivo)
            escritor.writerow(["nome", "descricao"])

            for categoria in categorias:
                escritor.writerow([categoria.nome, categoria.descricao])

    def carregarCategorias(self):
        categorias = []

        if not self.arquivo_categorias.exists():
            return categorias

        with open(self.arquivo_categorias, "r",
                  newline="", encoding="utf-8") as arquivo:
            leitor = csv.DictReader(arquivo)

            for linha in leitor:
                categoria = Categoria(linha["nome"], linha["descricao"])
                categorias.append(categoria)

        return categorias

    def salvarTransacoes(self, transacoes, categorias):
        linhas = []

        for transacao in transacoes:
            if isinstance(transacao, Receita):
                tipo = "Receita"
            elif isinstance(transacao, Despesa):
                tipo = "Despesa"
            else:
                raise ValueError("Tipo de transação inválido.")

            linhas.append([
                tipo,
                transacao.descricao,
                transacao.valor,
                transacao.data.isoformat(),
                categorias.index(transacao.categoria)
            ])

        with open(self.arquivo_transacoes, "w",
                  newline="", encoding="utf-8") as arquivo:
            escritor = csv.writer(arquivo)
            escritor.writerow([
                "tipo", "descricao", "valor", "data", "categoria_indice"
            ])
            escritor.writerows(linhas)

    def carregarTransacoes(self, categorias):
        transacoes = []

        if not self.arquivo_transacoes.exists():
            return transacoes

        with open(self.arquivo_transacoes, "r",
                  newline="", encoding="utf-8") as arquivo:
            leitor = csv.DictReader(arquivo)

            for linha in leitor:
                descricao = linha["descricao"]
                valor = float(linha["valor"])
                data = date.fromisoformat(linha["data"])

                indice = int(linha["categoria_indice"])
                if not 0 <= indice < len(categorias):
                    raise ValueError("Categoria da transação inválida.")

                categoria = categorias[indice]

                if linha["tipo"] == "Receita":
                    transacao = Receita(descricao, valor, data, categoria)
                elif linha["tipo"] == "Despesa":
                    transacao = Despesa(descricao, valor, data, categoria)
                else:
                    raise ValueError("Tipo de transação inválido.")

                transacoes.append(transacao)

        return transacoes
