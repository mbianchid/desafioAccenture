"""
Teste para a seção Elements do DemoQA
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pages.home_page import HomePage
from pages.elements_page import ElementsPage
from utils.driver_manager import DriverManager
from utils.test_data import TestDataGenerator
import time

class TestElements:
    """Classe de testes para Elements"""
    
    def __init__(self):
        self.driver_manager = DriverManager()
        self.driver = None
        self.home_page = None
        self.elements_page = None
    
    def setup(self):
        """Setup do teste"""
        self.driver = self.driver_manager.get_chrome_driver()
        self.home_page = HomePage(self.driver)
        self.elements_page = ElementsPage(self.driver)
    
    def teardown(self):
        """Teardown do teste"""
        self.driver_manager.quit_driver()
    
    def test_web_tables_basic_flow(self):
        """
        Teste básico do Web Tables:
        1. Acessar site
        2. Ir para Elements
        3. Clicar em Web Tables
        4. Criar novo registro
        5. Editar registro criado
        6. Deletar registro criado
        """
        print("Iniciando teste básico de Web Tables...")
        
        try:
            print("\n Passo 1: Acessando site DemoQA")
            self.home_page.navigate_to_home()
            assert self.home_page.verify_home_page_loaded(), "Página inicial não carregou"
            
            print("\n Passo 2: Clicando no card Elements")
            self.home_page.click_elements_card()
            
            print("\n Passo 3: Clicando no menu Web Tables")
            self.elements_page.click_web_tables_menu()
            
            initial_count = self.elements_page.get_table_rows_count()
            
            print("\n Passo 4: Criando novo registro")
            test_record = TestDataGenerator.generate_table_record()
            self.elements_page.create_new_record(test_record)
            
            new_count = self.elements_page.get_table_rows_count()
            assert new_count == initial_count + 1, f"Registro não foi criado. Contagem: {new_count}"
            
            print("\n Passo 5: Editando registro criado")
            edited_record = TestDataGenerator.generate_table_record()
            edited_record['first_name'] = f"Edited_{edited_record['first_name']}"
            
            self.elements_page.edit_record(
                test_record['first_name'], 
                test_record['last_name'], 
                edited_record
            )
            
            print("\n Passo 6: Deletando registro")
            self.elements_page.delete_record(
                edited_record['first_name'], 
                edited_record['last_name']
            )
            
            final_count = self.elements_page.get_table_rows_count()
            assert final_count == initial_count, f"Registro não foi deletado. Contagem: {final_count}"
            
            print("\nTeste básico de Web Tables concluído com sucesso!")
            return {
                'test_name': 'Web Tables Basic Flow',
                'status': 'PASSED',
                'initial_count': initial_count,
                'final_count': final_count,
                'test_record': test_record,
                'edited_record': edited_record
            }
            
        except Exception as e:
            print(f"\nErro no teste básico de Web Tables: {str(e)}")
            return {
                'test_name': 'Web Tables Basic Flow',
                'status': 'FAILED',
                'error': str(e)
            }
    
    def test_web_tables_bonus_flow(self):
        """
        Teste bônus do Web Tables:
        1. Criar 12 novos registros dinamicamente
        2. Deletar todos os novos registros criados
        """
        print("Iniciando teste bônus de Web Tables (12 registros)...")
        
        try:
            initial_count = self.elements_page.get_table_rows_count()
            print(f"Registros iniciais: {initial_count}")
            
            print("\n Passo 1: Criando 12 novos registros dinamicamente")
            test_records = TestDataGenerator.generate_multiple_table_records(12)
            
            self.elements_page.create_multiple_records(test_records)
            
            after_creation_count = self.elements_page.get_table_rows_count()
            expected_count = initial_count + 12
            assert after_creation_count == expected_count, f"Nem todos os registros foram criados. Esperado: {expected_count}, Atual: {after_creation_count}"
            
            print(f"12 registros criados com sucesso. Total: {after_creation_count}")
            
            print("\n Passo 2: Deletando todos os novos registros")
            
            for record in test_records:
                self.elements_page.delete_record(record['first_name'], record['last_name'])
                time.sleep(0.5)
            
            final_count = self.elements_page.get_table_rows_count()
            assert final_count == initial_count, f"Nem todos os registros foram deletados. Esperado: {initial_count}, Atual: {final_count}"
            
            print(f"Todos os 12 registros foram deletados. Total final: {final_count}")
            
            print("\nTeste bônus de Web Tables concluído com sucesso!")
            return {
                'test_name': 'Web Tables Bonus Flow (12 records)',
                'status': 'PASSED',
                'initial_count': initial_count,
                'after_creation_count': after_creation_count,
                'final_count': final_count,
                'records_created': len(test_records),
                'test_records': test_records
            }
            
        except Exception as e:
            print(f"\nErro no teste bônus de Web Tables: {str(e)}")
            return {
                'test_name': 'Web Tables Bonus Flow (12 records)',
                'status': 'FAILED',
                'error': str(e)
            }
    
    def test_complete_elements_flow(self):
        """
        Teste completo de Elements (Web Tables)
        """
        print("Iniciando teste completo de Elements...")
        
        results = []
        
        basic_result = self.test_web_tables_basic_flow()
        results.append(basic_result)
        
        if basic_result['status'] == 'PASSED':
            bonus_result = self.test_web_tables_bonus_flow()
            results.append(bonus_result)
        else:
            print("Pulando teste bônus devido a falha no teste básico")
        
        all_passed = all(result['status'] == 'PASSED' for result in results)
        
        final_result = {
            'test_name': 'Complete Elements Flow',
            'status': 'PASSED' if all_passed else 'FAILED',
            'sub_tests': results
        }
        
        print(f"\nResultado consolidado: {final_result['status']}")
        return final_result

def run_elements_test():
    """Executar teste de Elements de forma standalone"""
    test_instance = TestElements()
    
    try:
        test_instance.setup()
        result = test_instance.test_complete_elements_flow()
        return result
    except Exception as e:
        print(f"Erro geral no teste: {str(e)}")
        return {
            'test_name': 'Complete Elements Flow',
            'status': 'FAILED',
            'error': str(e)
        }
    finally:
        test_instance.teardown()

if __name__ == "__main__":
    result = run_elements_test()
    print(f"\nResultado final: {result['status']}")
    if result['status'] == 'PASSED':
        print("TESTE DE ELEMENTS CONCLUÍDO COM SUCESSO!")
    else:
        print("TESTE DE ELEMENTS FALHOU!")
