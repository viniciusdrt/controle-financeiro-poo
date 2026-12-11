from datetime import date
from math import isfinite
import tkinter as tk
from tkinter import messagebox, ttk

from categoria import Categoria
from controle_financeiro import ControleFinanceiro
from despesa import Despesa
from receita import Receita


def moeda(valor):
    numero = f"{valor:,.2f}".translate(str.maketrans(",.", ".,"))
    return f"R$ {numero}"


class InterfaceFinanceira:
    def __init__(self, janela, controle):
        self.janela = janela
        self.controle = controle
        janela.title("Controle financeiro pessoal")
        janela.minsize(760, 520)
        base = ttk.Frame(janela, padding=16)
        base.pack(fill="both", expand=True)
        self.resumo = ttk.Label(base, font=("TkDefaultFont", 12, "bold"))
        self.resumo.pack(anchor="w", pady=(0, 3))
        self.detalhes = ttk.Label(base)
        self.detalhes.pack(anchor="w", pady=(0, 12))

        cadastro = ttk.LabelFrame(base, text="Novo lançamento", padding=10)
        cadastro.pack(fill="x")
        for coluna, titulo in enumerate(("Tipo", "Descrição", "Valor (R$)", "Categoria")):
            ttk.Label(cadastro, text=titulo).grid(row=0, column=coluna, sticky="w")
        self.tipo = ttk.Combobox(cadastro, values=("Receita", "Despesa"), state="readonly", width=9)
        self.tipo.current(0)
        self.descricao = ttk.Entry(cadastro)
        self.valor = ttk.Entry(cadastro, width=11)
        self.categoria = ttk.Combobox(cadastro, state="readonly", width=17)
        for coluna, campo in enumerate((self.tipo, self.descricao, self.valor, self.categoria)):
            campo.grid(row=1, column=coluna, sticky="ew", padx=(0, 6))
        cadastro.columnconfigure(1, weight=1)
        ttk.Button(cadastro, text="Registrar", command=self.registrar).grid(row=1, column=4)

        cat = ttk.LabelFrame(base, text="Nova categoria", padding=10)
        cat.pack(fill="x", pady=8)
        ttk.Label(cat, text="Nome").grid(row=0, column=0)
        self.nome_cat = ttk.Entry(cat, width=17)
        self.nome_cat.grid(row=0, column=1, padx=6)
        ttk.Label(cat, text="Descrição").grid(row=0, column=2)
        self.desc_cat = ttk.Entry(cat)
        self.desc_cat.grid(row=0, column=3, padx=6, sticky="ew")
        cat.columnconfigure(3, weight=1)
        ttk.Button(cat, text="Adicionar categoria", command=self.adicionar_categoria).grid(row=0, column=4)

        barra = ttk.Frame(base)
        barra.pack(fill="x", pady=6)
        ttk.Label(barra, text="Histórico por categoria").pack(side="left")
        self.filtro = ttk.Combobox(barra, state="readonly")
        self.filtro.pack(side="left", padx=8)
        self.filtro.bind("<<ComboboxSelected>>", self.listar)
        ttk.Button(barra, text="Remover selecionado", command=self.remover).pack(side="right")

        area = ttk.Frame(base)
        area.pack(fill="both", expand=True)
        colunas = ("Data", "Tipo", "Descrição", "Categoria", "Valor")
        self.tabela = ttk.Treeview(area, columns=colunas, show="headings", selectmode="browse")
        for coluna, largura in zip(colunas, (90, 85, 220, 130, 95)):
            self.tabela.heading(coluna, text=coluna)
            self.tabela.column(coluna, width=largura, anchor="e" if coluna == "Valor" else "w")
        rolagem = ttk.Scrollbar(area, orient="vertical", command=self.tabela.yview)
        self.tabela.configure(yscrollcommand=rolagem.set)
        rolagem.pack(side="right", fill="y")
        self.tabela.pack(fill="both", expand=True)
        self.atualizar_categorias()
        self.filtro.current(0)
        self.atualizar()

    def atualizar_categorias(self):
        nomes = [c.nome for c in self.controle.categorias]
        self.categoria["values"] = nomes
        self.filtro["values"] = ["Todas as categorias"] + nomes
        if nomes and self.categoria.current() < 0:
            self.categoria.current(0)

    def adicionar_categoria(self):
        try:
            categoria = Categoria(self.nome_cat.get().strip(), self.desc_cat.get().strip())
            self.controle.adicionarCategoria(categoria)
        except (ValueError, OSError) as erro:
            messagebox.showerror("Cadastro de categoria", str(erro), parent=self.janela)
            return
        self.atualizar_categorias()
        self.categoria.current(len(self.controle.categorias) - 1)
        self.nome_cat.delete(0, tk.END)
        self.desc_cat.delete(0, tk.END)

    def registrar(self):
        try:
            indice = self.categoria.current()
            if indice < 0:
                raise ValueError("Cadastre e selecione uma categoria.")
            descricao = self.descricao.get().strip()
            if not descricao:
                raise ValueError("Informe uma descrição para o lançamento.")
            entrada = self.valor.get().strip()
            if "," in entrada:
                entrada = entrada.replace(".", "").replace(",", ".")
            try:
                valor = float(entrada)
            except ValueError:
                raise ValueError("Informe um valor numérico, por exemplo 25,50.") from None
            if not isfinite(valor):
                raise ValueError("Informe um valor finito.")
            classe = Receita if self.tipo.get() == "Receita" else Despesa
            transacao = classe(descricao, valor, date.today(), self.controle.categorias[indice])
            self.controle.adicionarTransacao(transacao)
        except (ValueError, OSError) as erro:
            messagebox.showerror("Cadastro de lançamento", str(erro), parent=self.janela)
            return
        self.descricao.delete(0, tk.END)
        self.valor.delete(0, tk.END)
        self.filtro.current(0)
        self.atualizar()

    def listar(self, evento=None):
        indice = self.filtro.current()
        self.visiveis = self.controle.listarTransacoes() if indice <= 0 else (
            self.controle.filtrarPorCategoria(self.controle.categorias[indice - 1])
        )
        self.tabela.delete(*self.tabela.get_children())
        for i, registro in enumerate(self.visiveis):
            self.tabela.insert("", "end", iid=str(i), values=(
                registro.data.strftime("%d/%m/%Y"), type(registro).__name__,
                registro.descricao, registro.categoria.nome, moeda(registro.valor),
            ))

    def atualizar(self):
        self.listar()
        c = self.controle
        self.resumo.configure(text=(
            f"Receitas  {moeda(c.calcularTotalReceitas())}     "
            f"Despesas  {moeda(c.calcularTotalDespesas())}     Saldo  {moeda(c.calcularSaldo())}"
        ))
        maior = c.obterMaiorDespesa()
        maior_texto = f"{maior.descricao} ({moeda(maior.valor)})" if maior else "—"
        self.detalhes.configure(wraplength=715, text=(
            f"{c.verificarSituacao()}   •   Média das despesas: {moeda(c.calcularMediaDespesas())}"
            f"   •   Maior despesa: {maior_texto}"
        ))

    def remover(self):
        selecao = self.tabela.selection()
        if not selecao:
            messagebox.showinfo("Remover lançamento", "Selecione uma linha do histórico.", parent=self.janela)
            return
        registro = self.visiveis[int(selecao[0])]
        if messagebox.askyesno("Remover lançamento", f"Remover {registro.descricao}?", parent=self.janela):
            try:
                self.controle.removerTransacao(registro)
            except OSError as erro:
                messagebox.showerror("Remoção", str(erro), parent=self.janela)
                return
            self.atualizar()


if __name__ == "__main__":
    janela = tk.Tk()
    try:
        InterfaceFinanceira(janela, ControleFinanceiro())
    except (OSError, ValueError, KeyError) as erro:
        messagebox.showerror("Erro ao abrir os dados", str(erro), parent=janela)
        janela.destroy()
    else:
        janela.mainloop()
