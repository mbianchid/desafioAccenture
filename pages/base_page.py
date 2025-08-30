"""
Classe base para implementação do padrão Page Objects
"""
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import time

class BasePage:
    """Classe base para todas as páginas usando padrão Page Objects"""
    
    def __init__(self, driver: webdriver.Chrome):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.actions = ActionChains(driver)
    
    def navigate_to(self, url: str):
        """Navegar para uma URL específica"""
        self.driver.get(url)
        self.wait_for_page_load()
    
    def wait_for_page_load(self):
        """Aguardar o carregamento completo da página"""
        self.wait.until(lambda driver: driver.execute_script("return document.readyState") == "complete")
    
    def find_element(self, locator: tuple, timeout: int = 10):
        """
        Encontrar um elemento na página
        
        Args:
            locator: Tupla (By.TYPE, "selector")
            timeout: Tempo limite para encontrar o elemento
            
        Returns:
            WebElement encontrado
        """
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.presence_of_element_located(locator))
    
    def find_elements(self, locator: tuple, timeout: int = 10):
        """
        Encontrar múltiplos elementos na página
        
        Args:
            locator: Tupla (By.TYPE, "selector")
            timeout: Tempo limite para encontrar os elementos
            
        Returns:
            Lista de WebElements encontrados
        """
        wait = WebDriverWait(self.driver, timeout)
        wait.until(EC.presence_of_element_located(locator))
        return self.driver.find_elements(*locator)
    
    def click_element(self, locator: tuple, timeout: int = 10):
        """
        Clicar em um elemento
        
        Args:
            locator: Tupla (By.TYPE, "selector")
            timeout: Tempo limite para encontrar o elemento
        """
        element = self.wait_for_clickable(locator, timeout)
        element.click()
    
    def wait_for_clickable(self, locator: tuple, timeout: int = 10):
        """
        Aguardar elemento ficar clicável
        
        Args:
            locator: Tupla (By.TYPE, "selector")
            timeout: Tempo limite
            
        Returns:
            WebElement clicável
        """
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.element_to_be_clickable(locator))
    
    def input_text(self, locator: tuple, text: str, clear_first: bool = True):
        """
        Inserir texto em um campo
        
        Args:
            locator: Tupla (By.TYPE, "selector")
            text: Texto a ser inserido
            clear_first: Se deve limpar o campo antes de inserir
        """
        element = self.find_element(locator)
        if clear_first:
            element.clear()
        element.send_keys(text)
    
    def get_text(self, locator: tuple) -> str:
        """
        Obter texto de um elemento
        
        Args:
            locator: Tupla (By.TYPE, "selector")
            
        Returns:
            Texto do elemento
        """
        element = self.find_element(locator)
        return element.text
    
    def get_attribute(self, locator: tuple, attribute: str) -> str:
        """
        Obter atributo de um elemento
        
        Args:
            locator: Tupla (By.TYPE, "selector")
            attribute: Nome do atributo
            
        Returns:
            Valor do atributo
        """
        element = self.find_element(locator)
        return element.get_attribute(attribute)
    
    def is_element_present(self, locator: tuple) -> bool:
        """
        Verificar se um elemento está presente na página
        
        Args:
            locator: Tupla (By.TYPE, "selector")
            
        Returns:
            True se presente, False caso contrário
        """
        try:
            self.driver.find_element(*locator)
            return True
        except NoSuchElementException:
            return False
    
    def is_element_visible(self, locator: tuple) -> bool:
        """
        Verificar se um elemento está visível na página
        
        Args:
            locator: Tupla (By.TYPE, "selector")
            
        Returns:
            True se visível, False caso contrário
        """
        try:
            element = self.driver.find_element(*locator)
            return element.is_displayed()
        except NoSuchElementException:
            return False
    
    def select_dropdown_by_text(self, locator: tuple, text: str):
        """
        Selecionar opção em dropdown por texto
        
        Args:
            locator: Tupla (By.TYPE, "selector")
            text: Texto da opção a ser selecionada
        """
        element = self.find_element(locator)
        select = Select(element)
        select.select_by_visible_text(text)
    
    def select_dropdown_by_value(self, locator: tuple, value: str):
        """
        Selecionar opção em dropdown por valor
        
        Args:
            locator: Tupla (By.TYPE, "selector")
            value: Valor da opção a ser selecionada
        """
        element = self.find_element(locator)
        select = Select(element)
        select.select_by_value(value)
    
    def drag_and_drop(self, source_locator: tuple, target_locator: tuple):
        """
        Realizar drag and drop entre elementos
        
        Args:
            source_locator: Localizador do elemento origem
            target_locator: Localizador do elemento destino
        """
        source = self.find_element(source_locator)
        target = self.find_element(target_locator)
        self.actions.drag_and_drop(source, target).perform()
    
    def scroll_to_element(self, locator: tuple):
        """
        Fazer scroll até um elemento
        
        Args:
            locator: Tupla (By.TYPE, "selector")
        """
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
        time.sleep(0.5)
    
    def wait_for_element_to_disappear(self, locator: tuple, timeout: int = 10):
        """
        Aguardar um elemento desaparecer da página
        
        Args:
            locator: Tupla (By.TYPE, "selector")
            timeout: Tempo limite
        """
        wait = WebDriverWait(self.driver, timeout)
        wait.until(EC.invisibility_of_element_located(locator))
    
    def switch_to_new_window(self):
        """Alternar para nova janela/aba"""
        self.driver.switch_to.window(self.driver.window_handles[-1])
    
    def switch_to_original_window(self):
        """Alternar para janela original"""
        self.driver.switch_to.window(self.driver.window_handles[0])
    
    def close_current_window(self):
        """Fechar janela atual"""
        self.driver.close()
    
    def accept_alert(self):
        """Aceitar alerta JavaScript"""
        alert = self.driver.switch_to.alert
        alert.accept()
    
    def dismiss_alert(self):
        """Cancelar alerta JavaScript"""
        alert = self.driver.switch_to.alert
        alert.dismiss()
    
    def get_alert_text(self) -> str:
        """
        Obter texto do alerta JavaScript
        
        Returns:
            Texto do alerta
        """
        alert = self.driver.switch_to.alert
        return alert.text
