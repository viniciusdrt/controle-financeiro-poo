# Sistema de Controle Financeiro Pessoal

Amanda Barros, Enzo Gomes e Vinícius Almeida

## Descrição

Desenvolvemos uma aplicação em Python para registrar entradas e saídas de dinheiro e acompanhar o saldo pessoal. Na segunda etapa, acrescentamos uma interface gráfica em Tkinter, ampliamos as consultas financeiras e implementamos a gravação dos dados em arquivos CSV. Ao reabrir o programa, o usuário encontra as categorias e os lançamentos que cadastrou.

## Justificativa

Saber quanto sobrou no fim do mês é apenas uma parte do controle financeiro. Separar os gastos por categoria ajuda a responder perguntas como “quanto gastei com transporte?” e “qual foi a minha maior despesa?”. O tema também permite estudar um problema de modelagem. Por exemplo, uma receita e uma despesa têm os mesmos campos, mas afetam o saldo em sentidos opostos.

## Funcionalidades

**Cadastro.** O usuário cria categorias e registra receitas ou despesas com descrição, valor e categoria. O sistema atribui a data do lançamento e exige um valor maior que zero.

**Histórico.** A tabela exibe as transações e permite filtrar os registros por categoria. O usuário pode selecionar e remover um lançamento incorreto.

**Resumo financeiro.** O sistema apresenta os totais de receitas e despesas, o saldo e a situação financeira. Também calcula a média das despesas e identifica a maior delas.

## Interface gráfica e persistência de dados

Na janela principal, o usuário escolhe o tipo de transação, preenche os campos e aciona o botão de cadastro. A tabela e o resumo refletem a alteração. A janela usa as operações de ControleFinanceiro, que também atendem ao menu da versão em terminal.

A classe Persistencia grava as categorias em dados/categorias.csv e as movimentações em dados/transacoes.csv. Ao iniciar, o sistema lê primeiro as categorias e depois reconstrói cada receita ou despesa com a categoria correspondente. A remoção de uma transação também atualiza o arquivo.

## Temas abordados

**Abstração e herança.** A classe abstrata Transacao reúne descrição, valor, data e categoria. Receita e Despesa herdam esses atributos e implementam o método calcularImpacto().

**Polimorfismo.** ControleFinanceiro calcula o saldo somando o resultado de calcularImpacto() de cada lançamento. Para uma receita de R$ 100,00 e uma despesa de R$ 35,00, o mesmo método retorna, respectivamente, 100 e −35. O saldo é R$ 65,00.

**Encapsulamento e associação.** A propriedade valor valida o montante de cada transação. Cada lançamento referencia um objeto Categoria, que permite reunir, por exemplo, várias despesas de alimentação em uma consulta.

**Programação orientada a eventos.** Os botões acionam métodos da interface. Esses métodos leem os campos, chamam o controle financeiro e atualizam a janela. A leitura e a escrita dos arquivos ficam concentradas na classe Persistencia.

## Tecnologias e bibliotecas

O projeto usa Python 3, Git para controle de versão e GitHub para compartilhar código e documentação. O Visual Studio Code é o editor indicado pelo grupo.

A interface usa tkinter para a janela, tkinter.ttk para os componentes e tkinter.messagebox para avisos e confirmações. Os módulos csv e pathlib cuidam dos arquivos, datetime representa as datas e abc define a classe abstrata e seu método obrigatório. Todos fazem parte da biblioteca padrão do Python.

## Distribuição das tarefas

**Vinícius Almeida.** Implementou as classes Receita e Despesa, organizou o repositório e desenvolveu a interface Tkinter, integrando os formulários, a tabela e o resumo às operações existentes.

**Amanda Barros.** Trabalhou na classe Categoria e no menu da primeira etapa. Na segunda etapa, implementou a persistência em CSV e integrou a gravação e a recuperação dos dados ao controle financeiro.

**Enzo Gomes.** Participou da modelagem e do diagrama de classes. Na segunda etapa, ampliou os métodos do sistema com remoção de transações, filtro por categoria e consultas à média e à maior despesa.

## Repositório

O código-fonte está na pasta src e a documentação está na pasta docs. Para abrir a interface gráfica, execute python src/interface.py na raiz do projeto.

[github.com/viniciusdrt/controle-financeiro-poo](https://github.com/viniciusdrt/controle-financeiro-poo)
