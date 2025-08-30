"""
Page Object para a seção Widgets do DemoQA
"""
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import time
import re

class WidgetsPage(BasePage):
    """Page Object para a seção Widgets"""
    
    ACCORDIAN_MENU = (By.XPATH, "//span[text()='Accordian']")
    AUTO_COMPLETE_MENU = (By.XPATH, "//span[text()='Auto Complete']")
    DATE_PICKER_MENU = (By.XPATH, "//span[text()='Date Picker']")
    SLIDER_MENU = (By.XPATH, "//span[text()='Slider']")
    PROGRESS_BAR_MENU = (By.XPATH, "//span[text()='Progress Bar']")
    TABS_MENU = (By.XPATH, "//span[text()='Tabs']")
    TOOL_TIPS_MENU = (By.XPATH, "//span[text()='Tool Tips']")
    MENU_MENU = (By.XPATH, "//span[text()='Menu']")
    SELECT_MENU = (By.XPATH, "//span[text()='Select Menu']")
    
    START_STOP_BUTTON = (By.ID, "startStopButton")
    RESET_BUTTON = (By.ID, "resetButton")
    PROGRESS_BAR = (By.XPATH, "//div[@role='progressbar']")
    PROGRESS_BAR_VALUE = (By.XPATH, "//div[@role='progressbar']")
    
    def __init__(self, driver):
        super().__init__(driver)
    
    def click_progress_bar_menu(self):
        """Clicar no menu Progress Bar"""
        self.click_element(self.PROGRESS_BAR_MENU)
        print("Clicado no menu Progress Bar")
    
    def click_start_button(self):
        """Clicar no botão Start"""
        self.click_element(self.START_STOP_BUTTON)
        print("Clicado no botão Start")
    
    def click_stop_button(self):
        """Clicar no botão Stop"""
        self.click_element(self.START_STOP_BUTTON)
        print("Clicado no botão Stop")
    
    def click_reset_button(self):
        """Clicar no botão Reset"""
        self.click_element(self.RESET_BUTTON)
        print("Clicado no botão Reset")
    
    def get_progress_value(self) -> int:
        """
        Obter valor atual da progress bar
        
        Returns:
            Valor da progress bar em porcentagem (0-100)
        """
        try:
            progress_element = self.find_element(self.PROGRESS_BAR_VALUE)
            value_text = progress_element.get_attribute("aria-valuenow")
            
            if value_text:
                value = int(value_text)
                print(f"Valor atual da progress bar: {value}%")
                return value
            else:
                progress_text = progress_element.text
                match = re.search(r'(\d+)', progress_text)
                if match:
                    value = int(match.group(1))
                    print(f"Valor atual da progress bar (texto): {value}%")
                    return value
                else:
                    print("Não foi possível obter valor da progress bar")
                    return 0
                    
        except Exception as e:
            print(f"Erro ao obter valor da progress bar: {str(e)}")
            return 0
    
    def wait_for_progress_value(self, target_value: int, timeout: int = 30) -> bool:
        """
        Aguardar progress bar atingir um valor específico
        
        Args:
            target_value: Valor alvo (0-100)
            timeout: Tempo limite em segundos
            
        Returns:
            True se atingiu o valor, False se timeout
        """
        print(f"Aguardando progress bar atingir {target_value}%...")
        
        start_time = time.time()
        
        while time.time() - start_time < timeout:
            current_value = self.get_progress_value()
            
            if current_value >= target_value:
                print(f"Progress bar atingiu {current_value}% (alvo: {target_value}%)")
                return True
            
            time.sleep(0.5)
        
        print(f"Timeout: Progress bar não atingiu {target_value}% em {timeout} segundos")
        return False
    
    def start_and_stop_before_percentage(self, stop_before: int = 25) -> bool:
        """
        Iniciar progress bar e parar antes de uma porcentagem específica
        
        Args:
            stop_before: Porcentagem antes da qual parar (default: 25%)
            
        Returns:
            True se parou antes da porcentagem, False caso contrário
        """
        print(f"Iniciando progress bar e parando antes de {stop_before}%...")
        
        self.click_start_button()
        
        start_time = time.time()
        timeout = 30

        while time.time() - start_time < timeout:
            current_value = self.get_progress_value()

                self.click_stop_button()
                final_value = self.get_progress_value()
                
                if final_value <= stop_before:
                    print(f"Progress bar parada em {final_value}% (antes de {stop_before}%)")
                    return True
                else:
                    print(f"Progress bar parada em {final_value}% (passou de {stop_before}%)")
                    return False
            
            time.sleep(0.1)
        
        print(f"Timeout ao tentar parar antes de {stop_before}%")
        return False
    
    def validate_progress_value_less_than_or_equal(self, max_value: int) -> bool:
        """
        Validar se o valor da progress bar é menor ou igual a um valor máximo
        
        Args:
            max_value: Valor máximo permitido
            
        Returns:
            True se valor é <= max_value, False caso contrário
        """
        current_value = self.get_progress_value()
        
        if current_value <= max_value:
            print(f"Validação passou: {current_value}% <= {max_value}%")
            return True
        else:
            print(f"Validação falhou: {current_value}% > {max_value}%")
            return False
    
    def complete_progress_bar_test(self, stop_before: int = 25) -> dict:
        """
        Executar teste completo da progress bar
        
        Args:
            stop_before: Porcentagem antes da qual parar na primeira execução
            
        Returns:
            Dicionário com resultados do teste
        """
        results = {
            'first_run_stopped_before': False,
            'first_run_value': 0,
            'validation_passed': False,
            'second_run_completed': False,
            'final_value': 0
        }
        
        print(f"Iniciando teste completo da progress bar...")
        
        print(f"\n Primeira execução: parar antes de {stop_before}%")
        results['first_run_stopped_before'] = self.start_and_stop_before_percentage(stop_before)
        results['first_run_value'] = self.get_progress_value()
        
        results['validation_passed'] = self.validate_progress_value_less_than_or_equal(stop_before)
        
        print(f"\n Segunda execução: continuar até 100%")
        self.click_start_button()
        
        if self.wait_for_progress_value(100, timeout=60):
            results['second_run_completed'] = True
            results['final_value'] = self.get_progress_value()
            print("Progress bar completada (100%)")
        else:
            results['final_value'] = self.get_progress_value()
            print(f"Progress bar não completou. Valor final: {results['final_value']}%")
        
        self.click_reset_button()
        print("Progress bar resetada")
        
        print(f"\nResultados do teste:")
        print(f"   - Primeira execução parou antes de {stop_before}%: {results['first_run_stopped_before']}")
        print(f"   - Valor da primeira execução: {results['first_run_value']}%")
        print(f"   - Validação passou: {results['validation_passed']}")
        print(f"   - Segunda execução completou: {results['second_run_completed']}")
        print(f"   - Valor final: {results['final_value']}%")
        
        return results
