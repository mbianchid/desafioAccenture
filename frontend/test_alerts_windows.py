"""
Teste para a seção Alerts, Frame & Windows do DemoQA
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pages.home_page import HomePage
from pages.alerts_windows_page import AlertsWindowsPage
from utils.driver_manager import DriverManager
import time

class TestAlertsWindows:
    """Classe de testes para Alerts, Frame & Windows"""
    
    def __init__(self):
        self.driver_manager = DriverManager()
        self.driver = None
        self.home_page = None
        self.alerts_windows_page = None
    
    def setup(self):
        """Setup do teste"""
        self.driver = self.driver_manager.get_chrome_driver()
        self.home_page = HomePage(self.driver)
        self.alerts_windows_page = AlertsWindowsPage(self.driver)
    
    def teardown(self):
        """Teardown do teste"""
        self.driver_manager.quit_driver()
    
    def test_browser_windows_flow(self):
        """
        Teste do fluxo Browser Windows:
        1. Acessar site
        2. Ir para Alerts, Frame & Windows
        3. Clicar em Browser Windows
        4. Clicar em New Window
        5. Verificar nova janela
        6. Validar mensagem
        7. Fechar nova janela
        """
        print("Iniciando teste de Browser Windows...")
        
        try:
            print("\n Passo 1: Acessando site DemoQA")
            self.home_page.navigate_to_home()
            assert self.home_page.verify_home_page_loaded(), "Página inicial não carregou"
            
            print("\n Passo 2: Clicando no card Alerts, Frame & Windows")
            self.home_page.click_alerts_windows_card()
            
            print("\n Passo 3: Clicando no menu Browser Windows")
            self.alerts_windows_page.click_browser_windows_menu()
            
            print("\n Passo 4: Clicando no botão New Window")
            self.alerts_windows_page.click_new_window_button()
            
            print("\n Passo 5: Verificando se nova janela foi aberta")
            new_window_opened = self.alerts_windows_page.verify_new_window_opened()
            assert new_window_opened, "Nova janela não foi aberta"
            
            print("\n Passo 6: Validando mensagem na nova janela")
            message_verified = self.alerts_windows_page.verify_sample_page_message()
            assert message_verified, "Mensagem 'This is a sample page' não encontrada"
            
            print("\n Passo 7: Fechando nova janela e retornando")
            self.alerts_windows_page.close_new_window_and_return()
            
            print("\nTeste de Browser Windows concluído com sucesso!")
            return {
                'test_name': 'Browser Windows Flow',
                'status': 'PASSED',
                'new_window_opened': new_window_opened,
                'message_verified': message_verified
            }
            
        except Exception as e:
            print(f"\nErro no teste de Browser Windows: {str(e)}")
            return {
                'test_name': 'Browser Windows Flow',
                'status': 'FAILED',
                'error': str(e)
            }
    
    def test_alerts_flow(self):
        """
        Teste do fluxo de Alerts:
        1. Ir para Alerts
        2. Testar alert simples
        3. Testar confirm
        4. Testar prompt
        """
        print("Iniciando teste de Alerts...")
        
        try:
            print("\n Passo 1: Clicando no menu Alerts")
            self.alerts_windows_page.click_alerts_menu()
            
            print("\n Passo 2: Testando alert simples")
            self.alerts_windows_page.click_alert_button()
            alert_handled = self.alerts_windows_page.handle_simple_alert()
            assert alert_handled, "Alert simples não foi tratado"
            
            print("\n Passo 3: Testando confirm dialog")
            self.alerts_windows_page.click_confirm_button()
            confirm_handled = self.alerts_windows_page.handle_confirm_alert(accept=True)
            assert confirm_handled, "Confirm dialog não foi tratado"
            
            print("\n Passo 4: Testando prompt dialog")
            self.alerts_windows_page.click_prompt_button()
            prompt_handled = self.alerts_windows_page.handle_prompt_alert("Teste Accenture")
            assert prompt_handled, "Prompt dialog não foi tratado"
            
            print("\nTeste de Alerts concluído com sucesso!")
            return {
                'test_name': 'Alerts Flow',
                'status': 'PASSED',
                'alert_handled': alert_handled,
                'confirm_handled': confirm_handled,
                'prompt_handled': prompt_handled
            }
            
        except Exception as e:
            print(f"\nErro no teste de Alerts: {str(e)}")
            return {
                'test_name': 'Alerts Flow',
                'status': 'FAILED',
                'error': str(e)
            }
    
    def test_complete_alerts_windows_flow(self):
        """
        Teste completo de Alerts, Frame & Windows
        """
        print("Iniciando teste completo de Alerts, Frame & Windows...")
        
        results = []
        
        browser_result = self.test_browser_windows_flow()
        results.append(browser_result)
        
        alerts_result = self.test_alerts_flow()
        results.append(alerts_result)
        
        all_passed = all(result['status'] == 'PASSED' for result in results)
        
        final_result = {
            'test_name': 'Complete Alerts Windows Flow',
            'status': 'PASSED' if all_passed else 'FAILED',
            'sub_tests': results
        }
        
        print(f"\nResultado consolidado: {final_result['status']}")
        return final_result

def run_alerts_windows_test():
    """Executar teste de Alerts Windows de forma standalone"""
    test_instance = TestAlertsWindows()
    
    try:
        test_instance.setup()
        result = test_instance.test_complete_alerts_windows_flow()
        return result
    except Exception as e:
        print(f"Erro geral no teste: {str(e)}")
        return {
            'test_name': 'Complete Alerts Windows Flow',
            'status': 'FAILED',
            'error': str(e)
        }
    finally:
        test_instance.teardown()

if __name__ == "__main__":
    result = run_alerts_windows_test()
    print(f"\nResultado final: {result['status']}")
    if result['status'] == 'PASSED':
        print("TESTE DE ALERTS & WINDOWS CONCLUÍDO COM SUCESSO!")
    else:
        print("TESTE DE ALERTS & WINDOWS FALHOU!")
