from datetime import date
from math import isfinite
import tkinter as tk
from tkinter import messagebox

from categoria import Categoria
from controle_financeiro import ControleFinanceiro
from despesa import Despesa
from receita import Receita


FUNDO = "#F5F7F6"
BRANCO = "#FFFFFF"
TEXTO = "#20342B"
SECUNDARIO = "#465B50"
VERDE = "#107C41"
VERDE_ESCURO = "#185C37"
VERDE_CLARO = "#E2F0D9"
GRADE = "#D4DFD8"
CABECALHO = "#E7EFE9"
VERMELHO = "#9C272A"
ROSA = "#FCE8E6"


def moeda(valor):
    return f"R$ {valor:,.2f}".translate(str.maketrans(",.", ".,"))


def rotulo(pai, texto, tamanho=11, cor=TEXTO, negrito=False, **opcoes):
    return tk.Label(
        pai, text=texto, bg=pai["bg"], fg=cor, anchor="w", bd=0,
        font=("Segoe UI", tamanho, "bold" if negrito else "normal"), **opcoes,
    )


def botao(pai, texto, comando, principal=False):
    return tk.Button(
        pai, text=texto, command=comando, bg=VERDE if principal else CABECALHO,
        fg=BRANCO if principal else TEXTO, activebackground=VERDE_ESCURO,
        activeforeground=BRANCO, relief="flat", bd=0, cursor="hand2",
        font=("Segoe UI", 10, "bold"), padx=16, pady=8,
    )


def campo(pai, titulo, largura=24):
    rotulo(pai, titulo, 10, SECUNDARIO, True).pack(fill="x", pady=(8, 5))
    entrada = tk.Entry(
        pai, width=largura, font=("Segoe UI", 12), bg=BRANCO, fg=TEXTO,
        relief="flat", highlightthickness=1, highlightbackground="#A9BBB1",
        highlightcolor=VERDE,
    )
    entrada.pack(fill="x", ipady=6)
    return entrada


def seletor(pai, opcoes, indice, comando=None):
    # Cada item guarda o índice. Categorias antigas podem ter nomes iguais.
    menu = tk.Menubutton(
        pai, bg=CABECALHO, fg=TEXTO, activebackground=VERDE_CLARO, anchor="w",
        indicatoron=True, relief="flat", font=("Segoe UI", 10), padx=8, pady=5,
    )
    itens = tk.Menu(menu, tearoff=False, font=("Segoe UI", 10))
    menu.config(menu=itens)

    def escolher(posicao):
        indice.set(posicao)
        menu.config(text=opcoes[posicao])
        if comando:
            comando()

    for i, nome in enumerate(opcoes):
        itens.add_command(label=nome, command=lambda posicao=i: escolher(posicao))
    menu.config(text=opcoes[indice.get()])
    return menu


class Dialogo(tk.Toplevel):
    def __init__(self, pai, titulo):
        super().__init__(pai)
        self.title(titulo)
        self.configure(bg=BRANCO)
        self.transient(pai)
        self.grab_set()
        self.bind("<Escape>", lambda evento: self.destroy())
        self.corpo = tk.Frame(self, bg=BRANCO, padx=26, pady=22)
        self.corpo.pack(fill="both", expand=True)
        rotulo(self.corpo, titulo, 20, negrito=True).pack(fill="x", pady=(0, 14))

    def rodape(self, texto, comando):
        barra = tk.Frame(self.corpo, bg=BRANCO)
        barra.pack(fill="x", pady=(20, 0))
        botao(barra, texto, comando, True).pack(side="right")
        botao(barra, "Fechar", self.destroy).pack(side="right", padx=8)
        self.update_idletasks()
        self.minsize(max(435, self.winfo_reqwidth()), self.winfo_reqheight())


class JanelaLancamento(Dialogo):
    def __init__(self, app):
        super().__init__(app.janela, "Novo lançamento")
        self.app = app
        self.tipo = tk.StringVar(self, "Despesa")
        self.categoria = tk.IntVar(self, 0)
        rotulo(self.corpo, "Tipo de lançamento", 10, SECUNDARIO, True).pack(fill="x")
        tipos = tk.Frame(self.corpo, bg=BRANCO)
        tipos.pack(fill="x")
        for nome in ("Receita", "Despesa"):
            tk.Radiobutton(
                tipos, text=nome, value=nome, variable=self.tipo, bg=BRANCO,
                fg=TEXTO, selectcolor=VERDE_CLARO, activebackground=BRANCO,
                font=("Segoe UI", 11),
            ).pack(side="left", padx=(0, 18))

        self.descricao = campo(self.corpo, "Descrição")
        linha = tk.Frame(self.corpo, bg=BRANCO)
        linha.pack(fill="x", pady=(4, 0))
        esquerda = tk.Frame(linha, bg=BRANCO)
        esquerda.pack(side="left", fill="x", expand=True, padx=(0, 12))
        self.valor = campo(esquerda, "Valor (R$)", 12)
        direita = tk.Frame(linha, bg=BRANCO)
        direita.pack(side="left", fill="x", expand=True)
        rotulo(direita, "Categoria", 10, SECUNDARIO, True).pack(fill="x", pady=(8, 5))
        nomes = [c.nome for c in app.controle.categorias]
        seletor(direita, nomes, self.categoria).pack(fill="x")
        self.rodape("Salvar lançamento", self.salvar)
        self.descricao.focus_set()

    def salvar(self):
        descricao = self.descricao.get().strip()
        entrada = self.valor.get().strip()
        if "," in entrada:
            entrada = entrada.replace(".", "").replace(",", ".")
        try:
            valor = float(entrada)
        except ValueError:
            messagebox.showerror("Novo lançamento", "Informe um valor como 12,50.", parent=self)
            return
        try:
            if not descricao:
                raise ValueError("Informe a descrição do lançamento.")
            if not isfinite(valor):
                raise ValueError("Informe um valor finito.")
            categoria = self.app.controle.categorias[self.categoria.get()]
            classe = Receita if self.tipo.get() == "Receita" else Despesa
            self.app.controle.adicionarTransacao(classe(descricao, valor, date.today(), categoria))
        except (ValueError, OSError) as erro:
            messagebox.showerror("Novo lançamento", str(erro), parent=self)
            return
        self.app.filtro.set(0)
        self.app.atualizar()
        self.destroy()


class JanelaCategorias(Dialogo):
    def __init__(self, app):
        super().__init__(app.janela, "Categorias")
        self.app = app
        rotulo(self.corpo, "Categorias cadastradas", 10, SECUNDARIO, True).pack(fill="x", pady=(0, 5))
        area = tk.Frame(self.corpo, bg=BRANCO)
        area.pack(fill="x")
        self.lista = tk.Listbox(
            area, height=4, font=("Segoe UI", 12), bg=FUNDO, fg=TEXTO,
            selectbackground=VERDE_CLARO, selectforeground=TEXTO, activestyle="none",
            exportselection=False, bd=0, highlightthickness=1, highlightbackground=GRADE,
        )
        rolagem = tk.Scrollbar(area, command=self.lista.yview)
        self.lista.configure(yscrollcommand=rolagem.set)
        rolagem.pack(side="right", fill="y")
        self.lista.pack(fill="x", expand=True)
        for categoria in app.controle.categorias:
            self.lista.insert("end", categoria.nome)
        self.detalhe = rotulo(self.corpo, "", 10, SECUNDARIO, wraplength=380, justify="left")
        self.detalhe.pack(fill="x", pady=(4, 10))
        self.lista.bind("<<ListboxSelect>>", self.mostrar_descricao)
        self.lista.selection_set(0)
        self.mostrar_descricao()
        tk.Frame(self.corpo, bg=GRADE, height=1).pack(fill="x")
        rotulo(self.corpo, "Nova categoria", 14, negrito=True).pack(fill="x", pady=(10, 0))
        self.nome = campo(self.corpo, "Nome")
        self.descricao = campo(self.corpo, "Descrição")
        self.rodape("Adicionar categoria", self.adicionar)
        self.nome.focus_set()

    def mostrar_descricao(self, evento=None):
        selecao = self.lista.curselection()
        if selecao:
            self.detalhe.config(text=self.app.controle.categorias[selecao[0]].descricao)

    def adicionar(self):
        nome = self.nome.get().strip()
        try:
            if any(c.nome.casefold() == nome.casefold() for c in self.app.controle.categorias):
                raise ValueError("Já existe uma categoria com esse nome.")
            categoria = Categoria(nome, self.descricao.get().strip())
            self.app.controle.adicionarCategoria(categoria)
        except (ValueError, OSError) as erro:
            messagebox.showerror("Categorias", str(erro), parent=self)
            return
        self.lista.insert("end", nome)
        self.lista.selection_clear(0, "end")
        self.lista.selection_set("end")
        self.lista.see("end")
        self.mostrar_descricao()
        self.nome.delete(0, "end")
        self.descricao.delete(0, "end")
        self.app.atualizar_filtro()


class InterfaceFinanceira:
    colunas = ("Data", "Tipo", "Descrição", "Categoria", "Valor")
    pesos = (14, 15, 32, 23, 16)

    def __init__(self, janela, controle):
        self.janela = janela
        self.controle = controle
        self.filtro = tk.IntVar(janela, 0)
        janela.title("Controle financeiro pessoal")
        janela.configure(bg=FUNDO)
        janela.geometry("930x565")
        janela.minsize(750, 475)
        base = tk.Frame(janela, bg=FUNDO, padx=26, pady=20)
        base.pack(fill="both", expand=True)

        topo = tk.Frame(base, bg=FUNDO)
        topo.pack(fill="x", pady=(0, 15))
        rotulo(topo, "Controle financeiro", 21, negrito=True).pack(side="left")
        botao(topo, "+  Novo lançamento", self.novo_lancamento, True).pack(side="right")
        botao(topo, "Categorias", self.abrir_categorias).pack(side="right", padx=8)

        resumo = tk.Frame(base, bg=FUNDO)
        resumo.pack(fill="x")
        self.totais = []
        for i, (titulo, fundo, cor) in enumerate((
            ("Saldo atual", VERDE_ESCURO, BRANCO),
            ("Receitas", VERDE_CLARO, VERDE_ESCURO),
            ("Despesas", ROSA, VERMELHO),
        )):
            resumo.columnconfigure(i, weight=1, uniform="cartao")
            cartao = tk.Frame(resumo, bg=fundo, padx=16, pady=12)
            cartao.grid(row=0, column=i, sticky="nsew", padx=(0, 8 if i < 2 else 0))
            rotulo(cartao, titulo, 10, cor, True).pack(fill="x")
            valor = rotulo(cartao, "", 23, cor, True)
            valor.pack(fill="x")
            self.totais.append(valor)
        self.detalhes = rotulo(base, "", 10, SECUNDARIO, wraplength=700, justify="left")
        self.detalhes.pack(fill="x", pady=(9, 15))

        barra = tk.Frame(base, bg=FUNDO)
        barra.pack(fill="x", pady=(0, 8))
        rotulo(barra, "Histórico de lançamentos", 15, negrito=True).pack(side="left")
        self.area_filtro = tk.Frame(barra, bg=FUNDO)
        self.area_filtro.pack(side="right")
        rodape = tk.Frame(base, bg=FUNDO)
        rodape.pack(side="bottom", fill="x", pady=(8, 0))
        self.contagem = rotulo(rodape, "", 10, SECUNDARIO)
        self.contagem.pack(side="left")
        self.excluir = botao(rodape, "Remover selecionado", self.remover)
        self.excluir.pack(side="right")

        tabela = tk.Frame(base, bg=BRANCO)
        tabela.pack(fill="both", expand=True)
        tabela.rowconfigure(1, weight=1)
        tabela.columnconfigure(0, weight=1)
        cabecalho = tk.Frame(tabela, bg=CABECALHO)
        cabecalho.grid(row=0, column=0, sticky="ew")
        self.canvas = tk.Canvas(tabela, bg=BRANCO, bd=0, highlightthickness=0)
        self.canvas.grid(row=1, column=0, sticky="nsew")
        rolagem = tk.Scrollbar(tabela, command=self.canvas.yview)
        self.canvas.config(yscrollcommand=rolagem.set)
        rolagem.grid(row=1, column=1, sticky="ns")
        self.linhas = tk.Frame(self.canvas, bg=BRANCO)
        painel = self.canvas.create_window(0, 0, window=self.linhas, anchor="nw")
        self.canvas.bind("<Configure>", lambda e: self.canvas.itemconfigure(painel, width=e.width))
        self.linhas.bind("<Configure>", lambda e: self.canvas.config(scrollregion=self.canvas.bbox("all")))
        janela.bind("<MouseWheel>", self.rolar)
        for coluna, titulo in enumerate(self.colunas):
            for quadro in (cabecalho, self.linhas):
                quadro.columnconfigure(coluna, weight=self.pesos[coluna], uniform="coluna")
            texto = rotulo(cabecalho, titulo, 10, SECUNDARIO, True, width=1, padx=8, pady=7)
            texto.config(anchor="e" if titulo == "Valor" else "w")
            texto.grid(row=0, column=coluna, sticky="ew")
        self.atualizar()

    def rolar(self, evento):
        if evento.widget == self.canvas or str(evento.widget).startswith(str(self.linhas)):
            self.canvas.yview_scroll(-1 if evento.delta > 0 else 1, "units")

    def abrir_categorias(self):
        return JanelaCategorias(self)

    def novo_lancamento(self):
        if not self.controle.categorias:
            messagebox.showinfo("Primeiro lançamento", "Cadastre uma categoria para começar.", parent=self.janela)
            return self.abrir_categorias()
        return JanelaLancamento(self)

    def atualizar_filtro(self):
        for widget in self.area_filtro.winfo_children():
            widget.destroy()
        nomes = ["Todas as categorias"] + [c.nome for c in self.controle.categorias]
        seletor(self.area_filtro, nomes, self.filtro, self.listar).pack()

    def atualizar(self):
        valores = (self.controle.calcularSaldo(), self.controle.calcularTotalReceitas(),
                   self.controle.calcularTotalDespesas())
        for rotulo_valor, valor in zip(self.totais, valores):
            rotulo_valor.config(text=moeda(valor))
        maior = self.controle.obterMaiorDespesa()
        partes = [self.controle.verificarSituacao(), "Média das despesas   " + moeda(self.controle.calcularMediaDespesas())]
        if maior:
            partes.append(f"Maior despesa   {maior.descricao} ({moeda(maior.valor)})")
        self.detalhes.config(text="     •     ".join(partes))
        self.atualizar_filtro()
        self.listar()

    def listar(self):
        for widget in self.linhas.winfo_children():
            widget.destroy()
        self.selecionada = None
        self.celulas = {}
        self.excluir.config(state="disabled")
        indice = self.filtro.get()
        registros = self.controle.listarTransacoes()
        if indice:
            registros = self.controle.filtrarPorCategoria(self.controle.categorias[indice - 1])
        for i, registro in enumerate(reversed(registros)):
            tipo = type(registro).__name__
            valores = (registro.data.strftime("%d/%m/%Y"), tipo, registro.descricao,
                       registro.categoria.nome, moeda(registro.valor))
            self.celulas[registro] = []
            for j, valor in enumerate(valores):
                cor = TEXTO
                if j == 1:
                    cor = VERDE_ESCURO if isinstance(registro, Receita) else VERMELHO
                celula = rotulo(self.linhas, valor, 10, cor, j == 4, width=1, padx=8, pady=7)
                celula.config(anchor="e" if j == 4 else "w")
                celula.grid(row=2*i, column=j, sticky="ew")
                celula.bind("<Button-1>", lambda e, t=registro: self.selecionar(t))
                self.celulas[registro].append(celula)
            tk.Frame(self.linhas, bg=GRADE, height=1).grid(row=2*i+1, columnspan=5, sticky="ew")
        if not registros:
            rotulo(self.linhas, "Nenhum lançamento para exibir.", 11, SECUNDARIO, padx=10, pady=16).grid(
                row=0, columnspan=5, sticky="ew")
        n = len(registros)
        self.contagem.config(text=f"{n} lançamento" if n == 1 else f"{n} lançamentos")
        self.canvas.yview_moveto(0)

    def selecionar(self, transacao):
        if self.selecionada is not None:
            for celula in self.celulas[self.selecionada]:
                celula.config(bg=BRANCO)
        self.selecionada = transacao
        for celula in self.celulas[transacao]:
            celula.config(bg=VERDE_CLARO)
        self.excluir.config(state="normal")

    def remover(self):
        transacao = self.selecionada
        if transacao is None or not messagebox.askyesno(
            "Remover lançamento", f"Remover {transacao.descricao}?", parent=self.janela
        ):
            return
        try:
            self.controle.removerTransacao(transacao)
        except OSError as erro:
            messagebox.showerror("Remover lançamento", str(erro), parent=self.janela)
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
