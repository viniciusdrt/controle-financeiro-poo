# Sistema de Controle Financeiro Pessoal

Projeto de Programação Orientada a Objetos de Amanda Barros, Enzo Gomes e Vinícius Almeida. A aplicação registra receitas e despesas e recupera o histórico em arquivos CSV.

## Como executar

Use o Python 3 com suporte a Tkinter. Na pasta do projeto, execute:

```sh
python src/interface.py
```

A versão em terminal também está disponível com `python src/main.py`. As duas versões compartilham os mesmos arquivos em `dados/`. Use uma interface por vez.

## Como usar

1. Abra **Categorias** para consultar as categorias e cadastrar uma nova com nome e descrição.
2. Na tela principal, clique em **+ Novo lançamento**. Escolha **Receita** ou **Despesa**, preencha os campos e clique em **Salvar lançamento**. O formulário fecha e o saldo e o histórico são atualizados.
3. Use o filtro para consultar uma categoria. Os cartões de saldo, receitas e despesas mostram os totais de todo o histórico.
4. Para excluir um lançamento, selecione a linha, clique em **Remover selecionado** e confirme. O programa grava as alterações em CSV e recupera os dados na próxima execução.

![Tela principal com dados de exemplo](docs/telas/resumo.png)

[Ver a tela Novo lançamento](docs/telas/novo-lancamento.png) · [Ver a tela Categorias](docs/telas/categorias.png)

## Relatório

[PDF para leitura](docs/Relatorio-Controle-Financeiro.pdf) · [Word editável](docs/Relatorio-Controle-Financeiro.docx) · [Texto no GitHub](docs/relatorio.md)

## Diagrama de classes do controle financeiro

![Diagrama UML das classes financeiras](docs/uml.png)

### Relações com a interface e a persistência

```mermaid
classDiagram
    class Transacao {
        <<abstract>>
        descricao
        valor
        data
        categoria
        calcularImpacto()*
    }
    class Receita {
        calcularImpacto()
    }
    class Despesa {
        calcularImpacto()
    }
    class Categoria {
        nome
        descricao
    }
    class ControleFinanceiro {
        adicionarCategoria()
        adicionarTransacao()
        removerTransacao()
        listarTransacoes()
        filtrarPorCategoria()
        calcularSaldo()
        calcularTotalReceitas()
        calcularTotalDespesas()
        calcularMediaDespesas()
        obterMaiorDespesa()
        verificarSituacao()
    }
    class Persistencia {
        carregarCategorias()
        salvarCategorias()
        carregarTransacoes()
        salvarTransacoes()
    }
    class InterfaceFinanceira {
        novo_lancamento()
        abrir_categorias()
        listar()
        atualizar()
        remover()
    }
    Transacao <|-- Receita
    Transacao <|-- Despesa
    Transacao "*" --> "1" Categoria
    ControleFinanceiro o-- "*" Transacao
    ControleFinanceiro o-- "*" Categoria
    ControleFinanceiro *-- Persistencia
    InterfaceFinanceira --> ControleFinanceiro
    Dialogo <|-- JanelaLancamento
    Dialogo <|-- JanelaCategorias
    Toplevel <|-- Dialogo
    InterfaceFinanceira ..> JanelaLancamento : abre
    InterfaceFinanceira ..> JanelaCategorias : abre
    class JanelaLancamento {
        salvar()
    }
    class JanelaCategorias {
        mostrar_descricao()
        adicionar()
    }
    Persistencia ..> Receita
    Persistencia ..> Despesa
    Persistencia ..> Categoria
```

A pasta `src/` contém o código em Python. A pasta `docs/` reúne o relatório e [o diagrama de classes](docs/uml.png). Os dados locais ficam em `dados/categorias.csv` e `dados/transacoes.csv`.
