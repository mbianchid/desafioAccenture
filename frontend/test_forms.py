"""
Teste para a seção Forms do DemoQA
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pages.home_page import HomePage
from pages.forms_page import FormsPage
from utils.driver_manager import DriverManager
from utils.test_data import TestDataGenerator
import time

class TestForms:
    """Classe de testes para Forms"""
    
    def __init__(self):
        self.driver_manager = DriverManager()
        self.driver = None
        self.home_page = None
        self.forms_page = None
    
    def setup(self):
        """Setup do teste"""
        self.driver = self.driver_manager.get_chrome_driver()
        self.home_page = HomePage(self.driver)
        self.forms_page = FormsPage(self.driver)
    
    def teardown(self):
        """Teardown do teste"""
        self.driver_manager.quit_driver()
    
    def test_practice_form_complete_flow(self):
        """
        Teste completo do formulário Practice Form:
        1. Acessar site
        2. Ir para Forms
        3. Clicar em Practice Form
        4. Preencher formulário completo
        5. Submeter
        6. Verificar modal
        7. Fechar modal
        """
        print("Iniciando teste completo do Practice Form...")
        
        try:
            print("\n Passo 1: Acessando site DemoQA")
            self.home_page.navigate_to_home()
            assert self.home_page.verify_home_page_loaded(), "Página inicial não carregou"
            
            print("\n Passo 2: Clicando no card Forms")
            self.home_page.click_forms_card()
            
            print("\n Passo 3: Clicando no menu Practice Form")
            self.forms_page.click_practice_form_menu()
            
            print("\n Passo 4: Gerando dados de teste")
            form_data = TestDataGenerator.generate_form_data()
            
            test_file_path = TestDataGenerator.create_test_file(
                "/home/ubuntu/desafio_accenture/data/test_upload.txt",
                "Este é um arquivo de teste criado automaticamente para o desafio Accenture."
            )
            form_data['picture_path'] = test_file_path
            
            print(f"Dados gerados:")
            for key, value in form_data.items():
                if key != 'picture_path':
                    print(f"   - {key}: {value}")
            
            print("\n Passo 5: Preenchendo formulário completo")
            self.forms_page.fill_complete_form(form_data)
            
            print("\n Passo 6: Submetendo formulário")
            self.forms_page.submit_form()
            
            print("\n Passo 7: Verificando modal de confirmação")
            time.sleep(2)
            modal_opened = self.forms_page.verify_modal_opened()
            assert modal_opened, "Modal de confirmação não foi aberto"
            
            print("\n Passo 8: Fechando modal")
            self.forms_page.close_modal()
            
            print("\nTeste do Practice Form concluído com sucesso!")
            return {
                'test_name': 'Practice Form Complete Flow',
                'status': 'PASSED',
                'form_data': form_data,
                'modal_opened': modal_opened
            }
            
        except Exception as e:
            print(f"\nErro no teste do Practice Form: {str(e)}")
            return {
                'test_name': 'Practice Form Complete Flow',
                'status': 'FAILED',
                'error': str(e)
            }

def run_forms_test():
    """Executar teste de Forms de forma standalone"""
    test_instance = TestForms()
    
    try:
        test_instance.setup()
        result = test_instance.test_practice_form_complete_flow()
        return result
    except Exception as e:
        print(f"Erro geral no teste: {str(e)}")
        return {
            'test_name': 'Practice Form Complete Flow',
            'status': 'FAILED',
            'error': str(e)
        }
    finally:
        test_instance.teardown()

if __name__ == "__main__":
    result = run_forms_test()
    print(f"\nResultado final: {result['status']}")
    if result['status'] == 'PASSED':
        print("TESTE DE FORMS CONCLUÍDO COM SUCESSO!")
    else:
        print("TESTE DE FORMS FALHOU!")
