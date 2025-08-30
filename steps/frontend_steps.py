"""
Step definitions para testes de frontend
"""
import sys
import os

project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

try:
    from behave import given, when, then
    print("Behave imports OK")
except ImportError as e:
    print(f"Erro ao importar behave: {e}")
    raise

try:
    from pages.home_page import HomePage
    from pages.forms_page import FormsPage
    from utils.driver_manager import DriverManager
    from utils.test_data import TestDataGenerator
    print("Project imports OK")
except ImportError as e:
    print(f"Erro ao importar modulos do projeto: {e}")
    raise

import time

@given('que eu acesso o site DemoQA')
def step_access_demoqa(context):
    """Acessar o site DemoQA"""
    print("Acessando site DemoQA...")
    try:
        context.driver_manager = DriverManager()
        context.driver = context.driver_manager.get_chrome_driver()
        context.home_page = HomePage(context.driver)
        
        context.home_page.navigate_to_home()
        
        if context.home_page.verify_home_page_loaded():
            context.site_loaded = True
            print("Site DemoQA carregado com sucesso")
        else:
            context.site_loaded = False
            print("Erro: Site DemoQA nao carregou")
    except Exception as e:
        context.site_loaded = False
        context.error_message = str(e)
        print(f"Erro ao acessar site: {e}")

@when('eu navegar para a seção Forms')
def step_navigate_to_forms(context):
    """Navegar para seção Forms"""
    print("Navegando para Forms...")
    try:
        context.home_page.click_forms_card()
        context.forms_page = FormsPage(context.driver)
        context.forms_section_loaded = True
        print("Navegado para secao Forms")
    except Exception as e:
        context.forms_section_loaded = False
        context.error_message = str(e)
        print(f"Erro ao navegar para Forms: {e}")

@when('eu clicar no submenu Practice Form')
def step_click_practice_form(context):
    """Clicar no submenu Practice Form"""
    print("Clicando em Practice Form...")
    try:
        context.forms_page.click_practice_form_menu()
        context.practice_form_loaded = True
        print("Clicado no submenu Practice Form")
    except Exception as e:
        context.practice_form_loaded = False
        context.error_message = str(e)
        print(f"Erro ao clicar em Practice Form: {e}")

@when('eu preencher todo o formulário com valores aleatórios')
def step_fill_form(context):
    """Preencher formulário com valores aleatórios"""
    print("Preenchendo formulario...")
    try:
        context.form_data = TestDataGenerator.generate_form_data()
        context.forms_page.fill_complete_form(context.form_data)
        context.form_filled = True
        print("Formulario preenchido com dados aleatorios")
    except Exception as e:
        context.form_filled = False
        context.error_message = str(e)
        print(f"Erro ao preencher formulario: {e}")

@when('eu fazer upload de um arquivo .txt')
def step_upload_file(context):
    """Fazer upload de arquivo .txt"""
    print("Fazendo upload...")
    try:
        test_file_path = TestDataGenerator.create_test_file(
            os.path.join(project_root, "data", "test_upload_bdd.txt"),
            "Arquivo de teste criado para BDD do Desafio Accenture."
        )
        context.forms_page.upload_picture(test_file_path)
        context.file_uploaded = True
        print("Upload de arquivo .txt realizado")
    except Exception as e:
        context.file_uploaded = False
        context.error_message = str(e)
        print(f"Erro no upload: {e}")

@when('eu submeter o formulário')
def step_submit_form(context):
    """Submeter o formulário"""
    print("Submetendo formulario...")
    try:
        context.forms_page.submit_form()
        time.sleep(3)
        context.form_submitted = True
        print("Formulario submetido")
    except Exception as e:
        context.form_submitted = False
        context.error_message = str(e)
        print(f"Erro ao submeter formulario: {e}")

@then('um popup deve ser aberto após o submit')
def step_verify_popup_opened(context):
    """Verificar se popup foi aberto"""
    print("Verificando popup...")
    assert hasattr(context, 'form_submitted') and context.form_submitted, "Formulario nao foi submetido"
    
    popup_opened = context.forms_page.verify_modal_opened()
    assert popup_opened, "Popup nao foi aberto apos submit"
    
    context.popup_opened = True
    print("Popup aberto com sucesso apos submit")

@then('eu devo conseguir fechar o popup')
def step_close_popup(context):
    """Fechar o popup"""
    print("Fechando popup...")
    assert hasattr(context, 'popup_opened') and context.popup_opened, "Popup nao foi aberto"
    
    try:
        context.forms_page.close_modal()
        context.popup_closed = True
        print("Popup fechado com sucesso")
    except Exception as e:
        context.popup_closed = False
        raise AssertionError(f"Erro ao fechar popup: {e}")

def cleanup_driver(context):
    """Limpar recursos do WebDriver"""
    try:
        if hasattr(context, 'driver') and context.driver:
            context.driver_manager.quit_driver()
            print("WebDriver fechado")
    except Exception as e:
        print(f"Erro ao fechar WebDriver: {e}")

if __name__ == "__main__":
    print("Testando imports do frontend_steps_simple...")
    print("Imports OK!")
