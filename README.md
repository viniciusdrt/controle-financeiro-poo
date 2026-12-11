# Sistema de Controle Financeiro Pessoal

Projeto de Programação Orientada a Objetos de Amanda Barros, Enzo Gomes e Vinícius Almeida. A aplicação registra receitas e despesas e recupera o histórico em arquivos CSV.

## Como executar

Use o Python 3 com suporte a Tkinter. Na pasta do projeto, execute:

```sh
python src/interface.py
```

A versão em terminal também está disponível com `python src/main.py`. As duas versões compartilham os mesmos arquivos em `dados/`. Use uma interface por vez.

## Como usar

1. Informe o nome de uma categoria e clique em **Adicionar categoria**.
2. Escolha **Receita** ou **Despesa**, preencha descrição e valor, selecione a categoria e clique em **Registrar**.
3. Consulte os totais, o saldo, a média e a maior despesa no topo da janela. O filtro por categoria se aplica à tabela do histórico.
4. Para excluir um lançamento, selecione a linha e clique em **Remover selecionado**. A aplicação salva cada alteração e recupera os registros na próxima execução.

## Relatório

[PDF para leitura](docs/Relatorio-Controle-Financeiro.pdf) · [Word editável](docs/Relatorio-Controle-Financeiro.docx) · [Texto no GitHub](docs/relatorio.md)

## Diagrama de classes da segunda etapa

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
        registrar()
        adicionar_categoria()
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
    Persistencia ..> Receita
    Persistencia ..> Despesa
    Persistencia ..> Categoria
```

A pasta `src/` contém o código em Python. A pasta `docs/` reúne o relatório e [o diagrama da primeira etapa](docs/uml.png). Os dados locais ficam em `dados/categorias.csv` e `dados/transacoes.csv`.
