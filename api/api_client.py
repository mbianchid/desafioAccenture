"""
Cliente base para interação com a API DemoQA
"""
import requests
import json
from typing import Dict, Any, Optional


class DemoQAApiClient:
    """Cliente para interação com a API DemoQA"""
    
    def __init__(self):
        self.base_url = "https://demoqa.com"
        self.session = requests.Session()
        self.session.headers.update({
            'Content-Type': 'application/json',
            'Accept': 'application/json'
        })
        self.user_id = None
        self.token = None
        self.username = None
        self.password = None
    
    def create_user(self, username: str, password: str) -> Dict[str, Any]:
        """
        Criar um novo usuário
        
        Args:
            username: Nome do usuário
            password: Senha do usuário
            
        Returns:
            Resposta da API com dados do usuário criado
        """
        url = f"{self.base_url}/Account/v1/User"
        payload = {
            "userName": username,
            "password": password
        }
        
        response = self.session.post(url, json=payload)
        
        if response.status_code == 201:
            user_data = response.json()
            self.user_id = user_data.get('userID')
            self.username = username
            self.password = password
            print(f"Usuario criado com sucesso: {username}")
            return user_data
        else:
            print(f"Erro ao criar usuario: {response.status_code} - {response.text}")
            response.raise_for_status()
    
    def generate_token(self, username: str, password: str) -> Dict[str, Any]:
        """
        Gerar token de acesso
        
        Args:
            username: Nome do usuário
            password: Senha do usuário
            
        Returns:
            Resposta da API com token gerado
        """
        url = f"{self.base_url}/Account/v1/GenerateToken"
        payload = {
            "userName": username,
            "password": password
        }
        
        response = self.session.post(url, json=payload)
        
        if response.status_code == 200:
            token_data = response.json()
            self.token = token_data.get('token')
            if self.token:
                self.session.headers.update({
                    'Authorization': f'Bearer {self.token}'
                })
            print(f"Token gerado com sucesso")
            return token_data
        else:
            print(f"Erro ao gerar token: {response.status_code} - {response.text}")
            response.raise_for_status()
    
    def check_authorization(self, username: str, password: str) -> bool:
        """
        Verificar se o usuário está autorizado
        
        Args:
            username: Nome do usuário
            password: Senha do usuário
            
        Returns:
            True se autorizado, False caso contrário
        """
        url = f"{self.base_url}/Account/v1/Authorized"
        payload = {
            "userName": username,
            "password": password
        }
        
        response = self.session.post(url, json=payload)
        
        if response.status_code == 200:
            is_authorized = response.json()
            print(f"Usuario autorizado: {is_authorized}")
            return is_authorized
        else:
            print(f"Erro ao verificar autorizacao: {response.status_code} - {response.text}")
            return False
    
    def list_books(self) -> Dict[str, Any]:
        """
        Listar todos os livros disponíveis
        
        Returns:
            Lista de livros disponíveis
        """
        url = f"{self.base_url}/BookStore/v1/Books"
        
        response = self.session.get(url)
        
        if response.status_code == 200:
            books_data = response.json()
            books = books_data.get('books', [])
            print(f"{len(books)} livros encontrados")
            return books_data
        else:
            print(f"Erro ao listar livros: {response.status_code} - {response.text}")
            response.raise_for_status()
    
    def add_books_to_user(self, user_id: str, book_isbns: list) -> Dict[str, Any]:
        """
        Adicionar livros ao usuário (reservar livros)
        
        Args:
            user_id: ID do usuário
            book_isbns: Lista de ISBNs dos livros a serem reservados
            
        Returns:
            Resposta da API
        """
        url = f"{self.base_url}/BookStore/v1/Books"
        payload = {
            "userId": user_id,
            "collectionOfIsbns": [{"isbn": isbn} for isbn in book_isbns]
        }
        
        response = self.session.post(url, json=payload)
        
        if response.status_code == 201:
            print(f"{len(book_isbns)} livros reservados com sucesso")
            return response.json()
        else:
            print(f"Erro ao reservar livros: {response.status_code} - {response.text}")
            response.raise_for_status()
    
    def get_user_details(self, user_id: str) -> Dict[str, Any]:
        """
        Obter detalhes do usuário com livros reservados
        
        Args:
            user_id: ID do usuário
            
        Returns:
            Detalhes do usuário com livros
        """
        url = f"{self.base_url}/Account/v1/User/{user_id}"
        
        response = self.session.get(url)
        
        if response.status_code == 200:
            user_details = response.json()
            books_count = len(user_details.get('books', []))
            print(f"Detalhes do usuario obtidos - {books_count} livros reservados")
            return user_details
        else:
            print(f"Erro ao obter detalhes do usuario: {response.status_code} - {response.text}")
            response.raise_for_status()
