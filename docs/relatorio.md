# Sistema de Controle Financeiro Pessoal

Amanda Barros, Enzo Gomes e Vinícius Almeida

[Relatório em PDF](Relatorio-Controle-Financeiro.pdf) · [Versão editável em Word](Relatorio-Controle-Financeiro.docx)

## Descrição

Desenvolvemos uma aplicação em Python para registrar entradas e saídas de dinheiro e acompanhar o saldo pessoal. Na segunda etapa, acrescentamos uma interface gráfica em Tkinter, ampliamos as consultas financeiras e implementamos a gravação dos dados em arquivos CSV. Ao reabrir o programa, o usuário encontra as categorias e os lançamentos que cadastrou.

## Justificativa

Saber quanto sobrou no fim do mês é apenas uma parte do controle financeiro. Separar os gastos por categoria ajuda a responder perguntas como “quanto gastei com transporte?” e “qual foi a minha maior despesa?”. O tema também permite estudar um problema de modelagem. Por exemplo, uma receita e uma despesa têm os mesmos campos, mas afetam o saldo em sentidos opostos.

## Funcionalidades

**Cadastro.** O usuário cria categorias e registra receitas ou despesas com descrição, valor e categoria. O sistema atribui a data do lançamento e exige um valor maior que zero.

**Histórico.** A tabela exibe as transações e permite filtrar os registros por categoria. O usuário pode selecionar e remover um lançamento incorreto.

**Resumo financeiro.** O sistema apresenta os totais de receitas e despesas, o saldo e a situação financeira. Também calcula a média das despesas e identifica a maior delas.

## Interface gráfica e persistência de dados

A tela principal destaca saldo, receitas e despesas e reúne o histórico. O botão Novo lançamento abre o formulário de receita ou despesa. Ao salvar, o formulário fecha e o histórico e o saldo são atualizados. O botão Categorias abre a terceira tela, onde é possível consultar a descrição de cada categoria e cadastrar outra.

A classe Persistencia grava as categorias em dados/categorias.csv e as movimentações em dados/transacoes.csv. Ao iniciar, o sistema lê primeiro as categorias e depois reconstrói cada receita ou despesa com a categoria correspondente. A remoção de uma transação também atualiza o arquivo.

## Temas abordados

**Abstração e herança.** A classe abstrata Transacao reúne descrição, valor, data e categoria. Receita e Despesa herdam esses atributos e implementam o método calcularImpacto().

**Polimorfismo.** ControleFinanceiro calcula o saldo somando o resultado de calcularImpacto() de cada lançamento. Para uma receita de R$ 100,00 e uma despesa de R$ 35,00, o mesmo método retorna, respectivamente, 100 e −35. O saldo é R$ 65,00.

**Encapsulamento e associação.** A propriedade valor valida o montante de cada transação. Cada lançamento referencia um objeto Categoria, que permite reunir, por exemplo, várias despesas de alimentação em uma consulta.

**Programação orientada a eventos.** Os botões acionam métodos da interface. Esses métodos leem os campos, chamam o controle financeiro e atualizam a janela. A leitura e a escrita dos arquivos ficam concentradas na classe Persistencia.

## Tecnologias e bibliotecas

O projeto usa Python 3, Git para controle de versão e GitHub para compartilhar código e documentação. O Visual Studio Code é o editor indicado pelo grupo.

A interface usa tkinter e tkinter.messagebox. Tk cria a janela principal e Toplevel abre os dois formulários. Frame organiza os campos, Listbox apresenta as categorias e Canvas permite rolar o histórico. Os módulos csv e pathlib cuidam dos arquivos, datetime representa as datas e abc define a classe abstrata e seu método obrigatório. Todos fazem parte da biblioteca padrão do Python.

## Distribuição das tarefas

**Vinícius Almeida.** Implementou as classes Receita e Despesa, organizou o repositório e desenvolveu a interface Tkinter, integrando as três telas às operações de cadastro, consulta e gravação.

**Amanda Barros.** Trabalhou na classe Categoria e no menu da primeira etapa. Na segunda etapa, implementou a persistência em CSV e integrou a gravação e a recuperação dos dados ao controle financeiro.

**Enzo Gomes.** Participou da modelagem e do diagrama de classes. Na segunda etapa, ampliou os métodos do sistema com remoção de transações, filtro por categoria e consultas à média e à maior despesa.

## Repositório

O código-fonte está na pasta src e a documentação está na pasta docs. Para abrir a interface gráfica, execute python src/interface.py na raiz do projeto.

[github.com/viniciusdrt/controle-financeiro-poo](https://github.com/viniciusdrt/controle-financeiro-poo)

## Telas da aplicação

As capturas mostram o programa em execução com dados fictícios. No exemplo, o histórico reúne seis lançamentos e o saldo é de R$ 1.263,20.

![Resumo e histórico](telas/resumo.png)

![Figura 2. Cadastro de lançamento](telas/novo-lancamento.png)

![Figura 3. Consulta e cadastro de categorias](telas/categorias.png)
