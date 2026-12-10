
from receita import Receita
from despesa import Despesa


class ControleFinanceiro:
    def __init__(self):
        self._transacoes = []

    @property
    def transacoes(self):
        return self._transacoes

    def adicionarTransacao(self, transacao):
        self._transacoes.append(transacao)

    def removerTransacao(self, transacao):
        if transacao in self._transacoes:
            self._transacoes.remove(transacao)
            return True

        return False

    def listarTransacoes(self):
        return self._transacoes

    def filtrarPorCategoria(self, categoria):
        return [
            transacao
            for transacao in self._transacoes
            if transacao.categoria == categoria
        ]

    def calcularSaldo(self):
        return sum(
            transacao.calcularImpacto()
            for transacao in self._transacoes
        )

    def calcularTotalReceitas(self):
        return sum(
            transacao.valor
            for transacao in self._transacoes
            if isinstance(transacao, Receita)
        )

    def calcularTotalDespesas(self):
        return sum(
            transacao.valor
            for transacao in self._transacoes
            if isinstance(transacao, Despesa)
        )

    def calcularMediaDespesas(self):
        despesas = [
            transacao.valor
            for transacao in self._transacoes
            if isinstance(transacao, Despesa)
        ]

        if not despesas:
            return 0

        return sum(despesas) / len(despesas)

    def obterMaiorDespesa(self):
        despesas = [
            transacao
            for transacao in self._transacoes
            if isinstance(transacao, Despesa)
        ]

        if not despesas:
            return None

        return max(despesas, key=lambda transacao: transacao.valor)

    def verificarSituacao(self):
        if not self._transacoes:
            return "Nenhuma transação cadastrada"

        saldo = self.calcularSaldo()

        if saldo > 0:
            return "Saldo positivo"
        elif saldo < 0:
            return "Saldo negativo"
        else:
            return "Saldo equilibrado"
