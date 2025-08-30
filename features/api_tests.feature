# language: pt
Funcionalidade: Testes de API DemoQA
  Como um testador de automação
  Eu quero testar as APIs do DemoQA
  Para garantir que o fluxo completo funciona corretamente

  Cenário: Fluxo completo da API DemoQA
    Dado que eu tenho acesso à API do DemoQA
    Quando eu criar um novo usuário
    E eu gerar um token de acesso para o usuário
    E eu verificar se o usuário está autorizado
    E eu listar os livros disponíveis
    E eu reservar 2 livros para o usuário
    E eu consultar os detalhes do usuário
    Então o usuário deve ter 2 livros reservados
    E o fluxo da API deve estar completo

