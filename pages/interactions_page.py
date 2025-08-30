"""
Page Object para a seção Interactions do DemoQA
"""
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from pages.base_page import BasePage
import time

class InteractionsPage(BasePage):
    """Page Object para a seção Interactions"""
    
    SORTABLE_MENU = (By.XPATH, "//span[text()='Sortable']")
    SELECTABLE_MENU = (By.XPATH, "//span[text()='Selectable']")
    RESIZABLE_MENU = (By.XPATH, "//span[text()='Resizable']")
    DROPPABLE_MENU = (By.XPATH, "//span[text()='Droppable']")
    DRAGABBLE_MENU = (By.XPATH, "//span[text()='Dragabble']")
    
    LIST_TAB = (By.ID, "demo-tab-list")
    GRID_TAB = (By.ID, "demo-tab-grid")
    
    SORTABLE_LIST = (By.ID, "demo-tabpane-list")
    LIST_ITEMS = (By.XPATH, "//div[@id='demo-tabpane-list']//div[@class='list-group-item list-group-item-action']")
    
    SORTABLE_GRID = (By.ID, "demo-tabpane-grid")
    GRID_ITEMS = (By.XPATH, "//div[@id='demo-tabpane-grid']//div[@class='list-group-item list-group-item-action']")
    
    def __init__(self, driver):
        super().__init__(driver)
    
    def click_sortable_menu(self):
        """Clicar no menu Sortable"""
        self.click_element(self.SORTABLE_MENU)
        print("Clicado no menu Sortable")
    
    def click_list_tab(self):
        """Clicar na aba List"""
        self.click_element(self.LIST_TAB)
        print("Clicado na aba List")
    
    def click_grid_tab(self):
        """Clicar na aba Grid"""
        self.click_element(self.GRID_TAB)
        print("Clicado na aba Grid")
    
    def get_list_items_order(self) -> list:
        """
        Obter ordem atual dos itens da lista
        
        Returns:
            Lista com textos dos itens na ordem atual
        """
        items = self.find_elements(self.LIST_ITEMS)
        order = [item.text for item in items]
        print(f"Ordem atual da lista: {order}")
        return order
    
    def get_grid_items_order(self) -> list:
        """
        Obter ordem atual dos itens do grid
        
        Returns:
            Lista com textos dos itens na ordem atual
        """
        items = self.find_elements(self.GRID_ITEMS)
        order = [item.text for item in items]
        print(f"Ordem atual do grid: {order}")
        return order
    
    def drag_list_item_to_position(self, source_text: str, target_text: str):
        """
        Arrastar item da lista para posição de outro item
        
        Args:
            source_text: Texto do item a ser arrastado
            target_text: Texto do item de destino
        """
        try:
            source_locator = (By.XPATH, f"//div[@id='demo-tabpane-list']//div[text()='{source_text}']")
            target_locator = (By.XPATH, f"//div[@id='demo-tabpane-list']//div[text()='{target_text}']")
            
            source_element = self.find_element(source_locator)
            target_element = self.find_element(target_locator)
            
            actions = ActionChains(self.driver)
            actions.drag_and_drop(source_element, target_element).perform()
            
            print(f"Item '{source_text}' arrastado para posição de '{target_text}'")
            time.sleep(1)

        except Exception as e:
            print(f"Erro ao arrastar item da lista: {str(e)}")
    
    def drag_grid_item_to_position(self, source_text: str, target_text: str):
        """
        Arrastar item do grid para posição de outro item
        
        Args:
            source_text: Texto do item a ser arrastado
            target_text: Texto do item de destino
        """
        try:
            source_locator = (By.XPATH, f"//div[@id='demo-tabpane-grid']//div[text()='{source_text}']")
            target_locator = (By.XPATH, f"//div[@id='demo-tabpane-grid']//div[text()='{target_text}']")
            
            source_element = self.find_element(source_locator)
            target_element = self.find_element(target_locator)
            
            actions = ActionChains(self.driver)
            actions.drag_and_drop(source_element, target_element).perform()
            
            print(f"Item '{source_text}' arrastado para posição de '{target_text}' no grid")
            time.sleep(1)
            
        except Exception as e:
            print(f"Erro ao arrastar item do grid: {str(e)}")
    
    def sort_list_items_reverse(self):
        """
        Reorganizar itens da lista em ordem reversa usando drag and drop
        """
        print("Reorganizando lista em ordem reversa...")
        
        original_order = self.get_list_items_order()
        
        reverse_order = original_order[::-1]
        
        print(f"Ordem original: {original_order}")
        print(f"Ordem desejada: {reverse_order}")
        
        for i in range(len(original_order) - 1, 0, -1):
            item_to_move = original_order[i]
            target_position = original_order[0]
            
            print(f"Movendo '{item_to_move}' para posição de '{target_position}'")
            self.drag_list_item_to_position(item_to_move, target_position)
            
            original_order = self.get_list_items_order()
        
        final_order = self.get_list_items_order()
        print(f"Ordem final: {final_order}")
        
        return final_order
    
    def sort_grid_items_custom(self, desired_order: list):
        """
        Reorganizar itens do grid em ordem personalizada
        
        Args:
            desired_order: Lista com ordem desejada dos itens
        """
        print(f"Reorganizando grid para ordem: {desired_order}")
        
        current_order = self.get_grid_items_order()
        
        for i, desired_item in enumerate(desired_order):
            current_position = current_order.index(desired_item)
            
            if current_position != i:
                target_item = current_order[i]
                
                print(f"Movendo '{desired_item}' para posição de '{target_item}'")
                self.drag_grid_item_to_position(desired_item, target_item)
                
                current_order = self.get_grid_items_order()
        
        final_order = self.get_grid_items_order()
        print(f"Ordem final do grid: {final_order}")
        
        return final_order
    
    def perform_sortable_test(self):
        """
        Executar teste completo de sortable (lista e grid)
        
        Returns:
            Dicionário com resultados dos testes
        """
        results = {
            'list_test': {
                'original_order': [],
                'final_order': [],
                'success': False
            },
            'grid_test': {
                'original_order': [],
                'final_order': [],
                'success': False
            }
        }
        
        print("Iniciando teste completo de Sortable...")
        
        print("\n Testando Lista Sortable...")
        self.click_list_tab()
        time.sleep(1)
        
        results['list_test']['original_order'] = self.get_list_items_order()
        results['list_test']['final_order'] = self.sort_list_items_reverse()
        
        if results['list_test']['original_order'] != results['list_test']['final_order']:
            results['list_test']['success'] = True
            print("Teste da lista passou - ordem foi alterada")
        else:
            print("Teste da lista falhou - ordem não foi alterada")
        
        print("\n Testando Grid Sortable...")
        self.click_grid_tab()
        time.sleep(1)
        
        results['grid_test']['original_order'] = self.get_grid_items_order()
        
        original_grid = results['grid_test']['original_order']
        if len(original_grid) >= 4:
            desired_grid_order = original_grid[3:4] + original_grid[2:3] + original_grid[1:2] + original_grid[0:1] + original_grid[4:]
        else:
            desired_grid_order = original_grid[::-1]
        
        results['grid_test']['final_order'] = self.sort_grid_items_custom(desired_grid_order)
        
        if results['grid_test']['original_order'] != results['grid_test']['final_order']:
            results['grid_test']['success'] = True
            print("Teste do grid passou - ordem foi alterada")
        else:
            print("Teste do grid falhou - ordem não foi alterada")
        
        print(f"\nResultados do teste Sortable:")
        print(f"   - Lista: {'Passou' if results['list_test']['success'] else 'Falhou'}")
        print(f"   - Grid: {'Passou' if results['grid_test']['success'] else 'Falhou'}")
        
        return results
