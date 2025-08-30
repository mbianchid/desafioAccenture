"""
Teste para a seção Widgets do DemoQA
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pages.home_page import HomePage
from pages.widgets_page import WidgetsPage
from utils.driver_manager import DriverManager
import time

class TestWidgets:
    """Classe de testes para Widgets"""
    
    def __init__(self):
        self.driver_manager = DriverManager()
        self.driver = None
        self.home_page = None
        self.widgets_page = None
    
    def setup(self):
        """Setup do teste"""
        self.driver = self.driver_manager.get_chrome_driver()
        self.home_page = HomePage(self.driver)
        self.widgets_page = WidgetsPage(self.driver)
    
    def teardown(self):
        """Teardown do teste"""
        self.driver_manager.quit_driver()
    
    def test_progress_bar_flow(self):
        """
        Teste do fluxo Progress Bar:
        1. Acessar site
        2. Ir para Widgets
        3. Clicar em Progress Bar
        4. Clicar em Start
        5. Parar antes dos 25%
        6. Validar que valor é <= 25%
        7. Apertar Start novamente e deixar chegar a 100%
        """
        print("Iniciando teste de Progress Bar...")
        
        try:
            print("\n Passo 1: Acessando site DemoQA")
            self.home_page.navigate_to_home()
            assert self.home_page.verify_home_page_loaded(), "Página inicial não carregou"
            
            print("\n Passo 2: Clicando no card Widgets")
            self.home_page.click_widgets_card()
            
            print("\n Passo 3: Clicando no menu Progress Bar")
            self.widgets_page.click_progress_bar_menu()
            
            print("\n Passos 4-7: Executando teste completo da Progress Bar")
            results = self.widgets_page.complete_progress_bar_test(stop_before=25)
            
            assert results['first_run_stopped_before'], "Primeira execução não parou antes de 25%"
            assert results['validation_passed'], "Validação de valor <= 25% falhou"
            assert results['second_run_completed'], "Segunda execução não completou até 100%"
            assert results['final_value'] == 100, f"Valor final não é 100%: {results['final_value']}%"
            
            print("\nTeste de Progress Bar concluído com sucesso!")
            return {
                'test_name': 'Progress Bar Flow',
                'status': 'PASSED',
                'results': results
            }
            
        except Exception as e:
            print(f"\nErro no teste de Progress Bar: {str(e)}")
            return {
                'test_name': 'Progress Bar Flow',
                'status': 'FAILED',
                'error': str(e)
            }

def run_widgets_test():
    """Executar teste de Widgets de forma standalone"""
    test_instance = TestWidgets()
    
    try:
        test_instance.setup()
        result = test_instance.test_progress_bar_flow()
        return result
    except Exception as e:
        print(f"Erro geral no teste: {str(e)}")
        return {
            'test_name': 'Progress Bar Flow',
            'status': 'FAILED',
            'error': str(e)
        }
    finally:
        test_instance.teardown()

if __name__ == "__main__":
    result = run_widgets_test()
    print(f"\nResultado final: {result['status']}")
    if result['status'] == 'PASSED':
        print("TESTE DE WIDGETS CONCLUÍDO COM SUCESSO!")
    else:
        print("TESTE DE WIDGETS FALHOU!")
