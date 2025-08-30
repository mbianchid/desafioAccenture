"""
Page Object para a seção Elements do DemoQA
"""
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import time

class ElementsPage(BasePage):
    """Page Object para a seção Elements"""
    
    TEXT_BOX_MENU = (By.XPATH, "//span[text()='Text Box']")
    CHECK_BOX_MENU = (By.XPATH, "//span[text()='Check Box']")
    RADIO_BUTTON_MENU = (By.XPATH, "//span[text()='Radio Button']")
    WEB_TABLES_MENU = (By.XPATH, "//span[text()='Web Tables']")
    BUTTONS_MENU = (By.XPATH, "//span[text()='Buttons']")
    LINKS_MENU = (By.XPATH, "//span[text()='Links']")
    BROKEN_LINKS_MENU = (By.XPATH, "//span[text()='Broken Links - Images']")
    UPLOAD_DOWNLOAD_MENU = (By.XPATH, "//span[text()='Upload and Download']")
    DYNAMIC_PROPERTIES_MENU = (By.XPATH, "//span[text()='Dynamic Properties']")
    
    ADD_BUTTON = (By.ID, "addNewRecordButton")
    SEARCH_BOX = (By.ID, "searchBox")
    
    REGISTRATION_FORM = (By.ID, "registration-form-modal")
    FIRST_NAME_INPUT = (By.ID, "firstName")
    LAST_NAME_INPUT = (By.ID, "lastName")
    EMAIL_INPUT = (By.ID, "userEmail")
    AGE_INPUT = (By.ID, "age")
    SALARY_INPUT = (By.ID, "salary")
    DEPARTMENT_INPUT = (By.ID, "department")
    SUBMIT_BUTTON = (By.ID, "submit")
    CLOSE_BUTTON = (By.CLASS_NAME, "close")
    
    TABLE_ROWS = (By.XPATH, "//div[@class='rt-tr-group']")
    TABLE_HEADERS = (By.XPATH, "//div[@class='rt-thead -header']//div[@class='rt-th']")
    
    EDIT_BUTTONS = (By.XPATH, "//span[@title='Edit']")
    DELETE_BUTTONS = (By.XPATH, "//span[@title='Delete']")
    
    def __init__(self, driver):
        super().__init__(driver)
    
    def click_web_tables_menu(self):
        """Clicar no menu Web Tables"""
        self.click_element(self.WEB_TABLES_MENU)
        print("Clicado no menu Web Tables")
    
    def click_add_button(self):
        """Clicar no botão Add para adicionar novo registro"""
        self.click_element(self.ADD_BUTTON)
        print("Clicado no botão Add")
    
    def fill_registration_form(self, record_data: dict):
        """
        Preencher formulário de registro
        
        Args:
            record_data: Dicionário com dados do registro
        """
        print("Preenchendo formulário de registro...")
        
        self.input_text(self.FIRST_NAME_INPUT, record_data['first_name'])
        self.input_text(self.LAST_NAME_INPUT, record_data['last_name'])
        self.input_text(self.EMAIL_INPUT, record_data['email'])
        self.input_text(self.AGE_INPUT, str(record_data['age']))
        self.input_text(self.SALARY_INPUT, str(record_data['salary']))
        self.input_text(self.DEPARTMENT_INPUT, record_data['department'])
        
        print(f"Formulário preenchido para: {record_data['first_name']} {record_data['last_name']}")
    
    def submit_registration_form(self):
        """Submeter formulário de registro"""
        self.click_element(self.SUBMIT_BUTTON)
        print("Formulário de registro submetido")
    
    def close_registration_form(self):
        """Fechar formulário de registro"""
        self.click_element(self.CLOSE_BUTTON)
        print("Formulário de registro fechado")
    
    def create_new_record(self, record_data: dict):
        """
        Criar novo registro completo
        
        Args:
            record_data: Dicionário com dados do registro
        """
        self.click_add_button()
        time.sleep(1)
        self.fill_registration_form(record_data)
        self.submit_registration_form()
        time.sleep(1)
        print(f"Novo registro criado: {record_data['first_name']} {record_data['last_name']}")
    
    def get_table_rows_count(self) -> int:
        """
        Obter número de linhas na tabela (excluindo linhas vazias)
        
        Returns:
            Número de linhas com dados
        """
        rows = self.find_elements(self.TABLE_ROWS)
        data_rows = []
        for row in rows:
            if row.text.strip():
                data_rows.append(row)
        
        count = len(data_rows)
        print(f"Número de registros na tabela: {count}")
        return count
    
    def search_record(self, search_term: str):
        """
        Buscar registro na tabela
        
        Args:
            search_term: Termo de busca
        """
        self.input_text(self.SEARCH_BOX, search_term)
        time.sleep(1)
        print(f"Buscando por: {search_term}")
    
    def clear_search(self):
        """Limpar campo de busca"""
        self.input_text(self.SEARCH_BOX, "", clear_first=True)
        time.sleep(1)
        print("Campo de busca limpo")
    
    def find_record_row(self, first_name: str, last_name: str) -> int:
        """
        Encontrar linha de um registro específico
        
        Args:
            first_name: Primeiro nome
            last_name: Último nome
            
        Returns:
            Índice da linha (0-based) ou -1 se não encontrado
        """
        rows = self.find_elements(self.TABLE_ROWS)
        
        for i, row in enumerate(rows):
            row_text = row.text
            if first_name in row_text and last_name in row_text:
                print(f"Registro encontrado na linha {i}: {first_name} {last_name}")
                return i
        
        print(f"Registro não encontrado: {first_name} {last_name}")
        return -1
    
    def edit_record_by_index(self, row_index: int):
        """
        Editar registro por índice da linha
        
        Args:
            row_index: Índice da linha (0-based)
        """
        edit_buttons = self.find_elements(self.EDIT_BUTTONS)
        if row_index < len(edit_buttons):
            edit_buttons[row_index].click()
            time.sleep(1)
            print(f"Clicado em editar para linha {row_index}")
        else:
            print(f"Botão de editar não encontrado para linha {row_index}")
    
    def delete_record_by_index(self, row_index: int):
        """
        Deletar registro por índice da linha
        
        Args:
            row_index: Índice da linha (0-based)
        """
        delete_buttons = self.find_elements(self.DELETE_BUTTONS)
        if row_index < len(delete_buttons):
            delete_buttons[row_index].click()
            time.sleep(1)
            print(f"Registro deletado da linha {row_index}")
        else:
            print(f"Botão de deletar não encontrado para linha {row_index}")
    
    def edit_record(self, first_name: str, last_name: str, new_data: dict):
        """
        Editar um registro específico
        
        Args:
            first_name: Primeiro nome do registro a ser editado
            last_name: Último nome do registro a ser editado
            new_data: Novos dados para o registro
        """
        self.search_record(f"{first_name} {last_name}")
        
        row_index = self.find_record_row(first_name, last_name)
        
        if row_index >= 0:
            self.edit_record_by_index(row_index)
            
            self.fill_registration_form(new_data)
            self.submit_registration_form()
            
            print(f"Registro editado: {first_name} {last_name}")
        else:
            print(f"Não foi possível editar o registro: {first_name} {last_name}")
        
        self.clear_search()
    
    def delete_record(self, first_name: str, last_name: str):
        """
        Deletar um registro específico
        
        Args:
            first_name: Primeiro nome do registro a ser deletado
            last_name: Último nome do registro a ser deletado
        """
        self.search_record(f"{first_name} {last_name}")
        
        row_index = self.find_record_row(first_name, last_name)
        
        if row_index >= 0:
            self.delete_record_by_index(row_index)
            print(f"Registro deletado: {first_name} {last_name}")
        else:
            print(f"Não foi possível deletar o registro: {first_name} {last_name}")
        
        self.clear_search()
    
    def delete_all_records(self):
        """Deletar todos os registros da tabela"""
        print("Iniciando deleção de todos os registros...")
        
        while True:
            delete_buttons = self.find_elements(self.DELETE_BUTTONS)

            if not delete_buttons:
                break

            delete_buttons[0].click()
            time.sleep(0.5)

        print("Todos os registros foram deletados")
    
    def create_multiple_records(self, records_list: list):
        """
        Criar múltiplos registros
        
        Args:
            records_list: Lista de dicionários com dados dos registros
        """
        print(f"Criando {len(records_list)} registros...")
        
        for i, record_data in enumerate(records_list, 1):
            self.create_new_record(record_data)
            print(f"Registro {i}/{len(records_list)} criado")
        
        print(f"Todos os {len(records_list)} registros foram criados com sucesso!")
