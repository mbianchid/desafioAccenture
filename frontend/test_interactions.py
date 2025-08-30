"""
Teste para a seção Interactions do DemoQA
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pages.home_page import HomePage
from pages.interactions_page import InteractionsPage
from utils.driver_manager import DriverManager
import time

class TestInteractions:
    """Classe de testes para Interactions"""
    
    def __init__(self):
        self.driver_manager = DriverManager()
        self.driver = None
        self.home_page = None
        self.interactions_page = None
    
    def setup(self):
        """Setup do teste"""
        self.driver = self.driver_manager.get_chrome_driver()
        self.home_page = HomePage(self.driver)
        self.interactions_page = InteractionsPage(self.driver)
    
    def teardown(self):
        """Teardown do teste"""
        self.driver_manager.quit_driver()
    
    def test_sortable_flow(self):
        """
        Teste do fluxo Sortable:
        1. Acessar site
        2. Ir para Interactions
        3. Clicar em Sortable
        4. Utilizar drag and drop para reorganizar itens
        5. Testar tanto lista quanto grid
        """
        print("Iniciando teste de Sortable...")
        
        try:
            print("\n Passo 1: Acessando site DemoQA")
            self.home_page.navigate_to_home()
            assert self.home_page.verify_home_page_loaded(), "Página inicial não carregou"
            
            print("\n Passo 2: Clicando no card Interactions")
            self.home_page.click_interactions_card()
            
            print("\n Passo 3: Clicando no menu Sortable")
            self.interactions_page.click_sortable_menu()
            
            print("\n Passos 4-5: Executando teste completo de Sortable")
            results = self.interactions_page.perform_sortable_test()
            
            assert results['list_test']['success'], "Teste da lista sortable falhou"
            assert results['grid_test']['success'], "Teste do grid sortable falhou"
            
            print("\nTeste de Sortable concluído com sucesso!")
            return {
                'test_name': 'Sortable Flow',
                'status': 'PASSED',
                'results': results
            }
            
        except Exception as e:
            print(f"\nErro no teste de Sortable: {str(e)}")
            return {
                'test_name': 'Sortable Flow',
                'status': 'FAILED',
                'error': str(e)
            }

def run_interactions_test():
    """Executar teste de Interactions de forma standalone"""
    test_instance = TestInteractions()
    
    try:
        test_instance.setup()
        result = test_instance.test_sortable_flow()
        return result
    except Exception as e:
        print(f"Erro geral no teste: {str(e)}")
        return {
            'test_name': 'Sortable Flow',
            'status': 'FAILED',
            'error': str(e)
        }
    finally:
        test_instance.teardown()

if __name__ == "__main__":
    result = run_interactions_test()
    print(f"\nResultado final: {result['status']}")
    if result['status'] == 'PASSED':
        print("TESTE DE INTERACTIONS CONCLUÍDO COM SUCESSO!")
    else:
        print("TESTE DE INTERACTIONS FALHOU!")
