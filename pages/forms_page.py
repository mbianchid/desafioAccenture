"""
Page Object para a seção Forms do DemoQA
"""
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from pages.base_page import BasePage
import os

class FormsPage(BasePage):
    """Page Object para a seção Forms"""
    
    PRACTICE_FORM_MENU = (By.XPATH, "//span[text()='Practice Form']")
    
    FIRST_NAME_INPUT = (By.ID, "firstName")
    LAST_NAME_INPUT = (By.ID, "lastName")
    EMAIL_INPUT = (By.ID, "userEmail")
    
    MALE_RADIO = (By.XPATH, "//label[@for='gender-radio-1']")
    FEMALE_RADIO = (By.XPATH, "//label[@for='gender-radio-2']")
    OTHER_RADIO = (By.XPATH, "//label[@for='gender-radio-3']")
    
    MOBILE_INPUT = (By.ID, "userNumber")
    
    DATE_OF_BIRTH_INPUT = (By.ID, "dateOfBirthInput")
    
    SUBJECTS_INPUT = (By.ID, "subjectsInput")
    
    SPORTS_CHECKBOX = (By.XPATH, "//label[@for='hobbies-checkbox-1']")
    READING_CHECKBOX = (By.XPATH, "//label[@for='hobbies-checkbox-2']")
    MUSIC_CHECKBOX = (By.XPATH, "//label[@for='hobbies-checkbox-3']")
    
    UPLOAD_PICTURE = (By.ID, "uploadPicture")
    
    CURRENT_ADDRESS = (By.ID, "currentAddress")
    
    STATE_DROPDOWN = (By.ID, "state")
    CITY_DROPDOWN = (By.ID, "city")
    
    SUBMIT_BUTTON = (By.ID, "submit")
    
    MODAL_DIALOG = (By.CLASS_NAME, "modal-dialog")
    MODAL_TITLE = (By.ID, "example-modal-sizes-title-lg")
    CLOSE_MODAL_BUTTON = (By.ID, "closeLargeModal")
    
    def __init__(self, driver):
        super().__init__(driver)
    
    def click_practice_form_menu(self):
        """Clicar no menu Practice Form"""
        self.click_element(self.PRACTICE_FORM_MENU)
        print("Clicado no menu Practice Form")
    
    def fill_first_name(self, first_name: str):
        """Preencher campo First Name"""
        self.input_text(self.FIRST_NAME_INPUT, first_name)
        print(f"Preenchido First Name: {first_name}")
    
    def fill_last_name(self, last_name: str):
        """Preencher campo Last Name"""
        self.input_text(self.LAST_NAME_INPUT, last_name)
        print(f"Preenchido Last Name: {last_name}")
    
    def fill_email(self, email: str):
        """Preencher campo Email"""
        self.input_text(self.EMAIL_INPUT, email)
        print(f"Preenchido Email: {email}")
    
    def select_gender(self, gender: str):
        """
        Selecionar gênero
        
        Args:
            gender: 'Male', 'Female' ou 'Other'
        """
        gender_map = {
            'Male': self.MALE_RADIO,
            'Female': self.FEMALE_RADIO,
            'Other': self.OTHER_RADIO
        }
        
        if gender in gender_map:
            self.click_element(gender_map[gender])
            print(f"Selecionado gênero: {gender}")
        else:
            raise ValueError(f"Gênero inválido: {gender}")
    
    def fill_mobile(self, mobile: str):
        """Preencher campo Mobile"""
        self.input_text(self.MOBILE_INPUT, mobile)
        print(f"Preenchido Mobile: {mobile}")
    
    def fill_date_of_birth(self, date: str):
        """
        Preencher data de nascimento
        
        Args:
            date: Data no formato DD MMM YYYY (ex: 15 Jan 1990)
        """
        self.click_element(self.DATE_OF_BIRTH_INPUT)
        self.input_text(self.DATE_OF_BIRTH_INPUT, date, clear_first=True)
        element = self.find_element(self.DATE_OF_BIRTH_INPUT)
        element.send_keys(Keys.ENTER)
        print(f"Preenchida data de nascimento: {date}")
    
    def fill_subjects(self, subjects: list):
        """
        Preencher campo Subjects
        
        Args:
            subjects: Lista de matérias
        """
        for subject in subjects:
            self.input_text(self.SUBJECTS_INPUT, subject, clear_first=False)
            element = self.find_element(self.SUBJECTS_INPUT)
            element.send_keys(Keys.TAB)
            print(f"Adicionada matéria: {subject}")
    
    def select_hobbies(self, hobbies: list):
        """
        Selecionar hobbies
        
        Args:
            hobbies: Lista com 'Sports', 'Reading' e/ou 'Music'
        """
        hobby_map = {
            'Sports': self.SPORTS_CHECKBOX,
            'Reading': self.READING_CHECKBOX,
            'Music': self.MUSIC_CHECKBOX
        }
        
        for hobby in hobbies:
            if hobby in hobby_map:
                self.click_element(hobby_map[hobby])
                print(f"Selecionado hobby: {hobby}")
            else:
                print(f"Hobby inválido ignorado: {hobby}")
    
    def upload_picture(self, file_path: str):
        """
        Fazer upload de uma imagem
        
        Args:
            file_path: Caminho para o arquivo
        """
        if os.path.exists(file_path):
            element = self.find_element(self.UPLOAD_PICTURE)
            element.send_keys(file_path)
            print(f"Upload realizado: {file_path}")
        else:
            print(f"Arquivo não encontrado: {file_path}")
    
    def fill_current_address(self, address: str):
        """Preencher endereço atual"""
        self.input_text(self.CURRENT_ADDRESS, address)
        print(f"Preenchido endereço: {address}")
    
    def select_state(self, state: str):
        """
        Selecionar estado
        
        Args:
            state: Nome do estado
        """
        self.click_element(self.STATE_DROPDOWN)
        state_option = (By.XPATH, f"//div[text()='{state}']")
        self.click_element(state_option)
        print(f"Selecionado estado: {state}")
    
    def select_city(self, city: str):
        """
        Selecionar cidade
        
        Args:
            city: Nome da cidade
        """
        self.click_element(self.CITY_DROPDOWN)
        city_option = (By.XPATH, f"//div[text()='{city}']")
        self.click_element(city_option)
        print(f"Selecionada cidade: {city}")
    
    def submit_form(self):
        """Submeter o formulário"""
        self.scroll_to_element(self.SUBMIT_BUTTON)
        self.click_element(self.SUBMIT_BUTTON)
        print("Formulário submetido")
    
    def verify_modal_opened(self) -> bool:
        """
        Verificar se o modal de confirmação foi aberto
        
        Returns:
            True se modal aberto, False caso contrário
        """
        try:
            modal_visible = self.is_element_visible(self.MODAL_DIALOG)
            if modal_visible:
                title = self.get_text(self.MODAL_TITLE)
                print(f"Modal aberto com título: {title}")
                return True
            else:
                print("Modal não foi aberto")
                return False
        except Exception as e:
            print(f"Erro ao verificar modal: {str(e)}")
            return False
    
    def close_modal(self):
        """Fechar o modal de confirmação"""
        if self.is_element_visible(self.CLOSE_MODAL_BUTTON):
            self.click_element(self.CLOSE_MODAL_BUTTON)
            print("Modal fechado")
        else:
            print("Botão de fechar modal não encontrado")
    
    def fill_complete_form(self, form_data: dict):
        """
        Preencher formulário completo com dados fornecidos
        
        Args:
            form_data: Dicionário com todos os dados do formulário
        """
        print("Iniciando preenchimento do formulário completo...")
        
        self.fill_first_name(form_data['first_name'])
        self.fill_last_name(form_data['last_name'])
        self.fill_email(form_data['email'])
        self.select_gender(form_data['gender'])
        self.fill_mobile(form_data['mobile'])
        
        self.fill_date_of_birth(form_data['date_of_birth'])
        
        if 'subjects' in form_data:
            self.fill_subjects(form_data['subjects'])
        
        if 'hobbies' in form_data:
            self.select_hobbies(form_data['hobbies'])
        
        if 'picture_path' in form_data:
            self.upload_picture(form_data['picture_path'])
        
        self.fill_current_address(form_data['current_address'])
        
        self.select_state(form_data['state'])
        self.select_city(form_data['city'])
        
        print("Formulário preenchido completamente")
