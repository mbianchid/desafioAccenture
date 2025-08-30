"""
Teste completo do fluxo da API DemoQA
"""
import pytest
import random
import string
from api_client import DemoQAApiClient


class TestDemoQAApiFlow:
    """Classe de testes para o fluxo completo da API DemoQA"""
    
    def setup_method(self):
        """Setup executado antes de cada teste"""
        self.client = DemoQAApiClient()
        self.username = f"testuser_{self._generate_random_string(8)}"
        self.password = f"Test@{self._generate_random_string(8)}123"
    
    def _generate_random_string(self, length: int) -> str:
        """Gerar string aleatória"""
        return ''.join(random.choices(string.ascii_letters + string.digits, k=length))
    
    def test_complete_api_flow(self):
        """
        Teste do fluxo completo da API:
        1. Criar usuário
        2. Gerar token
        3. Verificar autorização
        4. Listar livros
        5. Reservar 2 livros
        6. Consultar detalhes do usuário
        """
        print(f"\nIniciando teste completo da API com usuário: {self.username}")
        
        print("\nPasso 1: Criando usuário...")
        user_data = self.client.create_user(self.username, self.password)
        assert 'userID' in user_data
        assert user_data['username'] == self.username
        user_id = user_data['userID']
        
        print("\n Passo 2: Gerando token de acesso...")
        token_data = self.client.generate_token(self.username, self.password)
        assert 'token' in token_data
        assert token_data['status'] == 'Success'
        assert token_data['result'] == 'User authorized successfully.'
        
        print("\nPasso 3: Verificando autorização...")
        is_authorized = self.client.check_authorization(self.username, self.password)
        assert is_authorized == True
        
        print("\n Passo 4: Listando livros disponíveis...")
        books_data = self.client.list_books()
        assert 'books' in books_data
        books = books_data['books']
        assert len(books) > 0
        
        selected_books = random.sample(books, min(2, len(books)))
        book_isbns = [book['isbn'] for book in selected_books]
        
        print(f"Livros selecionados para reserva:")
        for book in selected_books:
            print(f"   - {book['title']} (ISBN: {book['isbn']})")
        
        print("\nPasso 5: Reservando livros...")
        reservation_response = self.client.add_books_to_user(user_id, book_isbns)
        assert 'books' in reservation_response
        
        print("\n Passo 6: Consultando detalhes do usuário...")
        user_details = self.client.get_user_details(user_id)
        assert 'userId' in user_details
        assert 'username' in user_details
        assert 'books' in user_details
        assert len(user_details['books']) == 2
        
        reserved_isbns = [book['isbn'] for book in user_details['books']]
        for isbn in book_isbns:
            assert isbn in reserved_isbns
        
        print(f"\nTeste completo finalizado com sucesso!")
        print(f"   - Usuário: {user_details['username']}")
        print(f"   - ID: {user_details['userId']}")
        print(f"   - Livros reservados: {len(user_details['books'])}")
        
        return {
            'user_data': user_details,
            'reserved_books': user_details['books'],
            'test_status': 'SUCCESS'
        }

def run_api_test():
    """Executar o teste da API de forma standalone"""
    test_instance = TestDemoQAApiFlow()
    test_instance.setup_method()
    
    try:
        result = test_instance.test_complete_api_flow()
        print("\nTESTE DA API CONCLUÍDO COM SUCESSO!")
        return result
    except Exception as e:
        print(f"\nERRO NO TESTE DA API: {str(e)}")
        raise

if __name__ == "__main__":
    run_api_test()
