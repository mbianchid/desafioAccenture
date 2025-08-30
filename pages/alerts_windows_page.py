"""
Page Object para a seção Alerts, Frame & Windows do DemoQA
"""
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import time

class AlertsWindowsPage(BasePage):
    """Page Object para a seção Alerts, Frame & Windows"""
    
    BROWSER_WINDOWS_MENU = (By.XPATH, "//span[text()='Browser Windows']")
    ALERTS_MENU = (By.XPATH, "//span[text()='Alerts']")
    FRAMES_MENU = (By.XPATH, "//span[text()='Frames']")
    NESTED_FRAMES_MENU = (By.XPATH, "//span[text()='Nested Frames']")
    MODAL_DIALOGS_MENU = (By.XPATH, "//span[text()='Modal Dialogs']")
    
    NEW_TAB_BUTTON = (By.ID, "tabButton")
    NEW_WINDOW_BUTTON = (By.ID, "windowButton")
    NEW_WINDOW_MESSAGE_BUTTON = (By.ID, "messageWindowButton")
    
    SAMPLE_PAGE_HEADING = (By.TAG_NAME, "h1")
    SAMPLE_PAGE_TEXT = "This is a sample page"
    
    ALERT_BUTTON = (By.ID, "alertButton")
    TIMER_ALERT_BUTTON = (By.ID, "timerAlertButton")
    CONFIRM_BUTTON = (By.ID, "confirmButton")
    PROMPT_BUTTON = (By.ID, "promtButton")
    
    CONFIRM_RESULT = (By.ID, "confirmResult")
    PROMPT_RESULT = (By.ID, "promptResult")
    
    def __init__(self, driver):
        super().__init__(driver)
    
    def click_browser_windows_menu(self):
        """Clicar no menu Browser Windows"""
        self.click_element(self.BROWSER_WINDOWS_MENU)
        print("Clicado no menu Browser Windows")
    
    def click_new_tab_button(self):
        """Clicar no botão New Tab"""
        self.click_element(self.NEW_TAB_BUTTON)
        print("Clicado no botão New Tab")
    
    def click_new_window_button(self):
        """Clicar no botão New Window"""
        self.click_element(self.NEW_WINDOW_BUTTON)
        print("Clicado no botão New Window")
    
    def click_new_window_message_button(self):
        """Clicar no botão New Window Message"""
        self.click_element(self.NEW_WINDOW_MESSAGE_BUTTON)
        print("Clicado no botão New Window Message")
    
    def verify_new_window_opened(self) -> bool:
        """
        Verificar se uma nova janela foi aberta
        
        Returns:
            True se nova janela foi aberta, False caso contrário
        """
        try:
            time.sleep(2)
            
            windows = self.driver.window_handles
            if len(windows) > 1:
                print(f"Nova janela aberta. Total de janelas: {len(windows)}")
                return True
            else:
                print("Nova janela não foi aberta")
                return False
        except Exception as e:
            print(f"Erro ao verificar nova janela: {str(e)}")
            return False
    
    def verify_sample_page_message(self) -> bool:
        """
        Verificar se a mensagem da página de exemplo está presente
        
        Returns:
            True se mensagem encontrada, False caso contrário
        """
        try:
            self.switch_to_new_window()
            
            heading_text = self.get_text(self.SAMPLE_PAGE_HEADING)
            
            if self.SAMPLE_PAGE_TEXT in heading_text:
                print(f"Mensagem verificada: {heading_text}")
                return True
            else:
                print(f"Mensagem não encontrada. Texto atual: {heading_text}")
                return False
                
        except Exception as e:
            print(f"Erro ao verificar mensagem da página: {str(e)}")
            return False
    
    def close_new_window_and_return(self):
        """Fechar nova janela e retornar para a original"""
        try:
            self.close_current_window()
            
            self.switch_to_original_window()
            
            print("Nova janela fechada e retornado para janela original")
        except Exception as e:
            print(f"Erro ao fechar nova janela: {str(e)}")
    
    def click_alerts_menu(self):
        """Clicar no menu Alerts"""
        self.click_element(self.ALERTS_MENU)
        print("Clicado no menu Alerts")
    
    def click_alert_button(self):
        """Clicar no botão que gera alert simples"""
        self.click_element(self.ALERT_BUTTON)
        print("Clicado no botão Alert")
    
    def click_timer_alert_button(self):
        """Clicar no botão que gera alert com timer"""
        self.click_element(self.TIMER_ALERT_BUTTON)
        print("Clicado no botão Timer Alert")
    
    def click_confirm_button(self):
        """Clicar no botão que gera confirm dialog"""
        self.click_element(self.CONFIRM_BUTTON)
        print("Clicado no botão Confirm")
    
    def click_prompt_button(self):
        """Clicar no botão que gera prompt dialog"""
        self.click_element(self.PROMPT_BUTTON)
        print("Clicado no botão Prompt")
    
    def handle_simple_alert(self) -> bool:
        """
        Lidar com alert simples
        
        Returns:
            True se alert foi tratado, False caso contrário
        """
        try:
            time.sleep(1)
            
            alert_text = self.get_alert_text()
            print(f"Texto do alert: {alert_text}")
            
            self.accept_alert()
            print("Alert aceito")
            
            return True
        except Exception as e:
            print(f"Erro ao lidar com alert: {str(e)}")
            return False
    
    def handle_timer_alert(self, wait_time: int = 6) -> bool:
        """
        Lidar com alert que aparece após timer
        
        Args:
            wait_time: Tempo para aguardar o alert aparecer
            
        Returns:
            True se alert foi tratado, False caso contrário
        """
        try:
            print(f"Aguardando {wait_time} segundos para alert aparecer...")
            time.sleep(wait_time)
            
            alert_text = self.get_alert_text()
            print(f"Texto do timer alert: {alert_text}")
            
            self.accept_alert()
            print("Timer alert aceito")
            
            return True
        except Exception as e:
            print(f"Erro ao lidar com timer alert: {str(e)}")
            return False
    
    def handle_confirm_alert(self, accept: bool = True) -> bool:
        """
        Lidar com confirm dialog
        
        Args:
            accept: True para aceitar, False para cancelar
            
        Returns:
            True se confirm foi tratado, False caso contrário
        """
        try:
            time.sleep(1)
            
            confirm_text = self.get_alert_text()
            print(f"Texto do confirm: {confirm_text}")
            
            if accept:
                self.accept_alert()
                print("Confirm aceito")
            else:
                self.dismiss_alert()
                print("Confirm cancelado")
            
            result_text = self.get_text(self.CONFIRM_RESULT)
            print(f"Resultado do confirm: {result_text}")
            
            return True
        except Exception as e:
            print(f"Erro ao lidar com confirm: {str(e)}")
            return False
    
    def handle_prompt_alert(self, input_text: str = "Teste Automatizado") -> bool:
        """
        Lidar com prompt dialog
        
        Args:
            input_text: Texto a ser inserido no prompt
            
        Returns:
            True se prompt foi tratado, False caso contrário
        """
        try:
            time.sleep(1)
            
            prompt_text = self.get_alert_text()
            print(f"Texto do prompt: {prompt_text}")
            
            alert = self.driver.switch_to.alert
            alert.send_keys(input_text)
            alert.accept()
            print(f"Prompt aceito com texto: {input_text}")
            
            result_text = self.get_text(self.PROMPT_RESULT)
            print(f"Resultado do prompt: {result_text}")
            
            return True
        except Exception as e:
            print(f"Erro ao lidar com prompt: {str(e)}")
            return False
