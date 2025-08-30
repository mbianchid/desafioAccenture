"""
Gerador de dados de teste para os cenários
"""
import random
import string
from datetime import datetime, timedelta

class TestDataGenerator:
    """Gerador de dados de teste aleatórios"""
    
    @staticmethod
    def generate_random_string(length: int = 8) -> str:
        """Gerar string aleatória"""
        return ''.join(random.choices(string.ascii_letters, k=length))
    
    @staticmethod
    def generate_random_number(min_val: int = 1000, max_val: int = 9999) -> int:
        """Gerar número aleatório"""
        return random.randint(min_val, max_val)
    
    @staticmethod
    def generate_email(name: str = None) -> str:
        """Gerar email aleatório"""
        if not name:
            name = TestDataGenerator.generate_random_string(8).lower()
        domain = random.choice(['gmail.com', 'yahoo.com', 'hotmail.com', 'test.com'])
        return f"{name}@{domain}"
    
    @staticmethod
    def generate_phone() -> str:
        """Gerar número de telefone"""
        return f"{random.randint(10, 99)}{random.randint(10000000, 99999999)}"
    
    @staticmethod
    def generate_form_data() -> dict:
        """
        Gerar dados completos para formulário
        
        Returns:
            Dicionário com dados do formulário
        """
        first_name = TestDataGenerator.generate_random_string(6).capitalize()
        last_name = TestDataGenerator.generate_random_string(8).capitalize()
        
        return {
            'first_name': first_name,
            'last_name': last_name,
            'email': TestDataGenerator.generate_email(first_name.lower()),
            'gender': random.choice(['Male', 'Female', 'Other']),
            'mobile': TestDataGenerator.generate_phone(),
            'date_of_birth': TestDataGenerator.generate_date_of_birth(),
            'subjects': random.sample(['Math', 'Physics', 'Chemistry', 'Biology', 'English'], 2),
            'hobbies': random.sample(['Sports', 'Reading', 'Music'], random.randint(1, 2)),
            'current_address': f"{TestDataGenerator.generate_random_string(10)} Street, {TestDataGenerator.generate_random_string(8)} City",
            'state': 'NCR',
            'city': 'Delhi'
        }
    
    @staticmethod
    def generate_date_of_birth() -> str:
        """
        Gerar data de nascimento aleatória
        
        Returns:
            Data no formato DD MMM YYYY
        """
        today = datetime.now()
        start_date = today - timedelta(days=60*365)
        end_date = today - timedelta(days=18*365)
        
        random_date = start_date + timedelta(
            days=random.randint(0, (end_date - start_date).days)
        )
        
        months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
                 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
        
        return f"{random_date.day:02d} {months[random_date.month-1]} {random_date.year}"
    
    @staticmethod
    def generate_table_record() -> dict:
        """
        Gerar dados para registro de tabela
        
        Returns:
            Dicionário com dados do registro
        """
        first_name = TestDataGenerator.generate_random_string(6).capitalize()
        last_name = TestDataGenerator.generate_random_string(8).capitalize()
        
        return {
            'first_name': first_name,
            'last_name': last_name,
            'email': TestDataGenerator.generate_email(first_name.lower()),
            'age': random.randint(18, 65),
            'salary': random.randint(30000, 150000),
            'department': random.choice(['Engineering', 'Marketing', 'Sales', 'HR', 'Finance', 'Operations'])
        }
    
    @staticmethod
    def generate_multiple_table_records(count: int = 12) -> list:
        """
        Gerar múltiplos registros para tabela
        
        Args:
            count: Número de registros a gerar
            
        Returns:
            Lista de dicionários com dados dos registros
        """
        records = []
        for i in range(count):
            record = TestDataGenerator.generate_table_record()
            record['id'] = i + 1
            records.append(record)
        
        return records
    
    @staticmethod
    def create_test_file(file_path: str, content: str = "Este é um arquivo de teste para upload.") -> str:
        """
        Criar arquivo de teste para upload
        
        Args:
            file_path: Caminho onde criar o arquivo
            content: Conteúdo do arquivo
            
        Returns:
            Caminho absoluto do arquivo criado
        """
        import os
        
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        
        abs_path = os.path.abspath(file_path)
        print(f"Arquivo de teste criado: {abs_path}")
        return abs_path
