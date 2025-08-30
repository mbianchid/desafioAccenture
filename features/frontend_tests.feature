# language: pt
Funcionalidade: Testes de Frontend DemoQA
  Como um testador de automação
  Eu quero testar as funcionalidades do frontend do DemoQA
  Para garantir que todas as interações funcionam corretamente

  Cenário: Preenchimento completo do formulário Practice Form
    Dado que eu acesso o site DemoQA
    Quando eu navegar para a seção Forms
    E eu clicar no submenu Practice Form
    E eu preencher todo o formulário com valores aleatórios
    E eu fazer upload de um arquivo .txt
    E eu submeter o formulário
    Então um popup deve ser aberto após o submit
    E eu devo conseguir fechar o popup

  Cenário: Teste de Browser Windows
    Dado que eu acesso o site DemoQA
    Quando eu navegar para a seção Alerts, Frame & Windows
    E eu clicar no submenu Browser Windows
    E eu clicar no botão New Window
    Então uma nova janela deve ser aberta
    E eu devo validar a mensagem "This is a sample page"
    E eu devo conseguir fechar a nova janela

  Cenário: Gerenciamento de registros em Web Tables
    Dado que eu acesso o site DemoQA
    Quando eu navegar para a seção Elements
    E eu clicar no submenu Web Tables
    E eu criar um novo registro
    E eu editar o novo registro criado
    E eu deletar o novo registro criado
    Então o registro deve ser removido da tabela

  Cenário: Criação e deleção de múltiplos registros (Bônus)
    Dado que eu acesso o site DemoQA
    E eu navegar para a seção Elements
    E eu clicar no submenu Web Tables
    Quando eu criar 12 novos registros de forma dinâmica
    E eu deletar todos os novos registros criados
    Então a tabela deve voltar ao estado inicial

  Cenário: Teste de Progress Bar
    Dado que eu acesso o site DemoQA
    Quando eu navegar para a seção Widgets
    E eu clicar no submenu Progress Bar
    E eu clicar no botão Start
    E eu parar antes dos 25%
    Então o valor da progress bar deve ser menor ou igual a 25%
    Quando eu apertar Start novamente
    Então a progress bar deve chegar a 100%

  Cenário: Teste de Sortable com Drag and Drop
    Dado que eu acesso o site DemoQA
    Quando eu navegar para a seção Interactions
    E eu clicar no submenu Sortable
    E eu utilizar métodos de drag and drop para reorganizar itens
    Então os itens devem ser reordenados conforme esperado
