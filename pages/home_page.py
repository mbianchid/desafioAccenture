"""
Page Object para a página inicial do DemoQA
"""
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class HomePage(BasePage):
    """Page Object para a página inicial do DemoQA"""
    
    BASE_URL = "https://demoqa.com/"
    
    ELEMENTS_CARD = (By.XPATH, "//div[@class='card mt-4 top-card'][1]")
    FORMS_CARD = (By.XPATH, "//div[@class='card mt-4 top-card'][2]")
    ALERTS_WINDOWS_CARD = (By.XPATH, "//div[@class='card mt-4 top-card'][3]")
    WIDGETS_CARD = (By.XPATH, "//div[@class='card mt-4 top-card'][4]")
    INTERACTIONS_CARD = (By.XPATH, "//div[@class='card mt-4 top-card'][5]")
    BOOK_STORE_CARD = (By.XPATH, "//div[@class='card mt-4 top-card'][6]")
    
    ELEMENTS_TEXT = "Elements"
    FORMS_TEXT = "Forms"
    ALERTS_WINDOWS_TEXT = "Alerts, Frame & Windows"
    WIDGETS_TEXT = "Widgets"
    INTERACTIONS_TEXT = "Interactions"
    BOOK_STORE_TEXT = "Book Store Application"
    
    def __init__(self, driver):
        super().__init__(driver)
    
    def navigate_to_home(self):
        """Navegar para a página inicial"""
        self.navigate_to(self.BASE_URL)
        print("Navegado para página inicial do DemoQA")
    
    def click_elements_card(self):
        """Clicar no card Elements"""
        self.scroll_to_element(self.ELEMENTS_CARD)
        self.click_element(self.ELEMENTS_CARD)
        print("Clicado no card Elements")
    
    def click_forms_card(self):
        """Clicar no card Forms"""
        self.scroll_to_element(self.FORMS_CARD)
        self.click_element(self.FORMS_CARD)
        print("Clicado no card Forms")
    
    def click_alerts_windows_card(self):
        """Clicar no card Alerts, Frame & Windows"""
        self.scroll_to_element(self.ALERTS_WINDOWS_CARD)
        self.click_element(self.ALERTS_WINDOWS_CARD)
        print("Clicado no card Alerts, Frame & Windows")
    
    def click_widgets_card(self):
        """Clicar no card Widgets"""
        self.scroll_to_element(self.WIDGETS_CARD)
        self.click_element(self.WIDGETS_CARD)
        print("Clicado no card Widgets")
    
    def click_interactions_card(self):
        """Clicar no card Interactions"""
        self.scroll_to_element(self.INTERACTIONS_CARD)
        self.click_element(self.INTERACTIONS_CARD)
        print("Clicado no card Interactions")
    
    def click_book_store_card(self):
        """Clicar no card Book Store Application"""
        self.scroll_to_element(self.BOOK_STORE_CARD)
        self.click_element(self.BOOK_STORE_CARD)
        print("Clicado no card Book Store Application")
    
    def verify_home_page_loaded(self) -> bool:
        """
        Verificar se a página inicial foi carregada corretamente
        
        Returns:
            True se carregada, False caso contrário
        """
        try:
            cards_present = (
                self.is_element_visible(self.ELEMENTS_CARD) and
                self.is_element_visible(self.FORMS_CARD) and
                self.is_element_visible(self.ALERTS_WINDOWS_CARD) and
                self.is_element_visible(self.WIDGETS_CARD) and
                self.is_element_visible(self.INTERACTIONS_CARD)
            )
            
            if cards_present:
                print("Página inicial carregada com sucesso")
                return True
            else:
                print("Nem todos os cards estão visíveis na página inicial")
                return False
                
        except Exception as e:
            print(f"Erro ao verificar carregamento da página inicial: {str(e)}")
            return False
