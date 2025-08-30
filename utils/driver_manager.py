"""
Gerenciador de WebDriver para os testes
"""
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import os

class DriverManager:
    """Gerenciador de WebDriver para automação"""
    
    def __init__(self):
        self.driver = None
    
    def get_chrome_driver(self, headless: bool = False) -> webdriver.Chrome:
        """
        Criar e configurar WebDriver do Chrome
        
        Args:
            headless: Se deve executar em modo headless
            
        Returns:
            WebDriver do Chrome configurado
        """
        chrome_options = Options()
        
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--window-size=1920,1080")
        chrome_options.add_argument("--start-maximized")
        
        chrome_options.add_argument("--disable-notifications")
        chrome_options.add_argument("--disable-popup-blocking")
        chrome_options.add_argument("--disable-translate")
        chrome_options.add_argument("--disable-extensions")
        
        download_dir = os.path.join(os.getcwd(), "downloads")
        os.makedirs(download_dir, exist_ok=True)
        
        prefs = {
            "download.default_directory": download_dir,
            "download.prompt_for_download": False,
            "download.directory_upgrade": True,
            "safebrowsing.enabled": True
        }
        chrome_options.add_experimental_option("prefs", prefs)
        
        if headless:
            chrome_options.add_argument("--headless")
        
        service = Service(ChromeDriverManager().install())
        
        self.driver = webdriver.Chrome(service=service, options=chrome_options)
        
        self.driver.implicitly_wait(10)
        self.driver.set_page_load_timeout(30)
        
        print("WebDriver Chrome configurado com sucesso")
        return self.driver
    
    def quit_driver(self):
        """Fechar WebDriver"""
        if self.driver:
            self.driver.quit()
            self.driver = None
            print("WebDriver fechado")
    
    def __enter__(self):
        """Context manager entry"""
        return self.get_chrome_driver()
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit"""
        self.quit_driver()
