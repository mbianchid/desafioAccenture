"""
Step definitions para testes de API
"""
import sys
import os

project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from behave import given, when, then

from api.api_client import DemoQAApiClient
from utils.test_data import TestDataGenerator
import random

@given(u'que eu tenho acesso à API do DemoQA')
def step_given_api_access(context):
    """Inicializar cliente da API"""
    print("Inicializando cliente API...")
    context.api_client = DemoQAApiClient()
    context.username = f"testuser_{TestDataGenerator.generate_random_string(8)}"
    context.password = f"Test@{TestDataGenerator.generate_random_string(8)}123"
    print(f"Cliente API inicializado para usuario: {context.username}")

@when(u'eu criar um novo usuário')
def step_when_create_user(context):
    """Criar novo usuário"""
    print("Criando usuario...")
    context.user_data = context.api_client.create_user(context.username, context.password)
    context.user_id = context.user_data['userID']
    assert 'userID' in context.user_data
    print(f"Usuario criado: {context.username}")

@when(u'eu gerar um token de acesso para o usuário')
def step_when_generate_token(context):
    """Gerar token de acesso"""
    print("Gerando token...")
    context.token_data = context.api_client.generate_token(context.username, context.password)
    assert 'token' in context.token_data
    assert context.token_data['status'] == 'Success'
    print("Token gerado com sucesso")

@when(u'eu verificar se o usuário está autorizado')
def step_when_check_authorization(context):
    """Verificar autorização do usuário"""
    print("Verificando autorizacao...")
    context.is_authorized = context.api_client.check_authorization(context.username, context.password)
    assert context.is_authorized == True
    print("Usuario autorizado")

@when(u'eu listar os livros disponíveis')
def step_when_list_books(context):
    """Listar livros disponíveis"""
    print("Listando livros...")
    context.books_data = context.api_client.list_books()
    context.books = context.books_data['books']
    assert len(context.books) > 0
    print(f"{len(context.books)} livros encontrados")

@when(u'eu reservar 2 livros para o usuário')
def step_when_reserve_books(context):
    """Reservar 2 livros para o usuário"""
    print("Reservando 2 livros...")
    selected_books = random.sample(context.books, min(2, len(context.books)))
    context.selected_book_isbns = [book['isbn'] for book in selected_books]
    
    context.reservation_response = context.api_client.add_books_to_user(
        context.user_id, 
        context.selected_book_isbns
    )
    
    assert 'books' in context.reservation_response
    print("2 livros reservados")

@when(u'eu consultar os detalhes do usuário')
def step_when_get_user_details(context):
    """Consultar detalhes do usuário"""
    print("Consultando detalhes...")
    context.user_details = context.api_client.get_user_details(context.user_id)
    assert 'userId' in context.user_details
    assert 'books' in context.user_details
    print("Detalhes do usuario obtidos")

@then(u'o usuário deve ter 2 livros reservados')
def step_then_user_has_books(context):
    """Verificar se usuário tem 2 livros reservados"""
    print("Verificando 2 livros...")
    reserved_books = context.user_details['books']
    assert len(reserved_books) == 2
    
    reserved_isbns = [book['isbn'] for book in reserved_books]
    for isbn in context.selected_book_isbns:
        assert isbn in reserved_isbns
    
    print("Usuario tem 2 livros reservados conforme esperado")

@then(u'o fluxo da API deve estar completo')
def step_then_api_flow_complete(context):
    """Verificar se o fluxo da API está completo"""
    print("Verificando fluxo completo...")
    assert hasattr(context, 'user_data')
    assert hasattr(context, 'token_data')
    assert hasattr(context, 'is_authorized')
    assert hasattr(context, 'books_data')
    assert hasattr(context, 'reservation_response')
    assert hasattr(context, 'user_details')
    
    print("Fluxo completo da API executado com sucesso")
    
    context.api_test_results = {
        'user_created': True,
        'token_generated': True,
        'user_authorized': context.is_authorized,
        'books_listed': len(context.books),
        'books_reserved': len(context.user_details['books']),
        'user_details_retrieved': True,
        'test_status': 'PASSED'
    }
