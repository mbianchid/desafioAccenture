# Desafio Accenture - Automação de Testes

Este projeto implementa uma solução completa de automação de testes para o **Desafio Accenture**, utilizando 
**Python**, 
**Selenium**, 
**BDD Behave (Cucumber)** e 
**padrão Page Objects**.

## Visão Geral

O projeto está dividido em duas partes principais:

### Parte 1 - Testes de API
Automação completa do fluxo de APIs do DemoQA:
- Criar usuário
- Gerar token de acesso
- Verificar autorização
- Listar livros disponíveis
- Reservar 2 livros
- Consultar detalhes do usuário

### Parte 2 - Testes de Frontend
Automação de todas as funcionalidades web solicitadas:
- **Forms**: Preenchimento completo do Practice Form
- **Alerts & Windows**: Teste de janelas e alertas JavaScript
- **Elements**: Gerenciamento de registros em Web Tables
- **Widgets**: Teste de Progress Bar com controle preciso
- **Interactions**: Drag and Drop com Sortable
- **Bônus**: Criação e deleção dinâmica de 12 registros

## Arquitetura do Projeto

```
desafio_accenture/
├── api/                    
│   ├── api_client.py      
│   └── test_api_flow.py  
├── frontend/              
│   ├── test_forms.py     
│   ├── test_alerts_windows.py  
│   ├── test_elements.py  
│   ├── test_widgets.py   
│   └── test_interactions.py 
├── pages/       
│   ├── base_page.py   
│   ├── home_page.py  
│   ├── forms_page.py  
│   ├── alerts_windows_page.py 
│   ├── elements_page.py  
│   ├── widgets_page.py  
│   └── interactions_page.py 
├── features/   
│   ├── api_tests.feature 
│   ├── frontend_tests.feature 
│   └── environment.py   
├── steps/            
│   ├── api_steps.py    
│   └── frontend_steps.py
├── utils/            
│   ├── driver_manager.py 
│   └── test_data.py  
├── data/            
└── run_bdd_tests.py   
```

## EXECUCAO

### Pré-requisitos
- Python 3.8+
- Google Chrome instalado
- Git

### Instalação
#### Clonar o repositório
git clone https://github.com/mbianchid/desafioAccenture.git

#### Instalar dependências
pip install -r requirements.txt

### Execução dos Testes
```bash 
python run_tests.py
```

## Cenários de Teste Implementados

### API Tests (BDD)
- **Fluxo completo da API DemoQA**: Criação de usuário, geração de token, autorização, listagem de livros, reserva de livros e consulta de detalhes

### Frontend Tests (BDD)
- **Preenchimento completo do formulário Practice Form**: Todos os campos com dados aleatórios + upload de arquivo
- **Teste de Browser Windows**: Nova janela, validação de mensagem, fechamento
- **Gerenciamento de registros em Web Tables**: Criar, editar e deletar registros
- **Criação e deleção de múltiplos registros (Bônus)**: 12 registros criados dinamicamente
- **Teste de Progress Bar**: Start, parada antes de 25%, validação, continuação até 100%
- **Teste de Sortable com Drag and Drop**: Reorganização de itens em lista e grid

## Funcionalidades Implementadas

### Requisitos Atendidos

**Parte 1 - API:**
- [x] Criar usuário via API
- [x] Gerar token de acesso
- [x] Confirmar autorização
- [x] Listar livros disponíveis
- [x] Reservar 2 livros
- [x] Consultar detalhes do usuário com livros

**Parte 2 - Frontend:**
- [x] Forms: Preenchimento completo com upload de arquivo .txt
- [x] Alerts & Windows: Nova janela + validação de mensagem
- [x] Elements: CRUD completo em Web Tables
- [x] Widgets: Progress Bar com controle preciso (parar antes de 25%)
- [x] Interactions: Drag and Drop para reorganizar itens
- [x] **Bônus**: 12 registros criados e deletados dinamicamente

### Diferenciais Implementados

- **Padrão Page Objects**: Código organizado e reutilizável
- **BDD com Cucumber**: Cenários em linguagem natural (português)
- **Geração de dados aleatórios**: Testes mais robustos
- **Gerenciamento automático de WebDriver**: ChromeDriver atualizado automaticamente
- **Tratamento de erros**: Logs detalhados e mensagens claras
- **Arquitetura modular**: Fácil manutenção e extensão
- **Documentação completa**: README detalhado com instruções

## Tecnologias Utilizadas

- **Python 3.11**: Linguagem principal
- **Selenium 4.35.0**: Automação web
- **Behave 1.3.1**: BDD/Cucumber para Python
- **Requests 2.32.3**: Cliente HTTP para APIs
- **WebDriver Manager 4.0.2**: Gerenciamento automático de drivers
- **Pytest 8.4.1**: Framework de testes adicional

## Estrutura dos Testes

### Page Objects Pattern
Cada página/seção do site possui sua própria classe com:
- Localizadores dos elementos
- Métodos de interação
- Validações específicas
- Herança da classe base `BasePage`

### BDD com Behave
- **Features**: Cenários escritos em português
- **Steps**: Implementação dos passos em Python
- **Environment**: Configuração do ambiente de testes
- **Hooks**: Setup e teardown automáticos

### Geração de Dados
- Dados aleatórios para cada execução
- Emails, nomes, telefones únicos
- Arquivos de teste criados automaticamente
- Registros de tabela com dados variados

## Resultados Esperados

Ao executar os testes, você verá:

1. **Logs detalhados** de cada passo executado
2. **Validações automáticas** de todos os requisitos
3. **Relatório final** com status de cada cenário
4. **Evidências** de que todos os fluxos funcionam corretamente

## OBSERVACOES Observações Importantes

- Os testes criam dados únicos a cada execução
- Arquivos de upload são criados automaticamente na pasta `data/`
- O WebDriver é gerenciado automaticamente (não precisa baixar ChromeDriver)
- Todos os testes são independentes e podem ser executados separadamente
- O projeto segue as melhores práticas de automação de testes

## Conclusão

Este projeto demonstra uma implementação completa de automação de testes, atendendo a todos os requisitos do Desafio Accenture. A arquitetura modular e o uso de padrões reconhecidos garantem a manutenibilidade e escalabilidade da solução.

**Desenvolvido por Miguel Bianchi Dias**
