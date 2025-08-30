"""
Script para executar todos os testes do Desafio Accenture
"""
import subprocess
import sys
import os
from datetime import datetime

def print_header(title):
    """Imprimir cabeçalho formatado"""
    print("\n" + "="*60)
    print(f"  {title}")
    print("="*60)

def run_api_tests():
    """Executar testes de API"""
    print_header("EXECUTANDO TESTES DE API")
    
    try:
        os.chdir(os.path.join(os.path.dirname(__file__), 'api'))
        result = subprocess.run([sys.executable, 'test_api_flow.py'], 
                              capture_output=True, text=True)
        
        print(result.stdout)
        if result.stderr:
            print("STDERR:", result.stderr)
        
        return result.returncode == 0
    except Exception as e:
        print(f"Erro ao executar testes de API: {str(e)}")
        return False

def run_frontend_tests():
    """Executar todos os testes de frontend"""
    print_header("EXECUTANDO TESTES DE FRONTEND")
    
    frontend_tests = [
        ('test_forms.py', 'Forms'),
        ('test_alerts_windows.py', 'Alerts & Windows'),
        ('test_elements.py', 'Elements'),
        ('test_widgets.py', 'Widgets'),
        ('test_interactions.py', 'Interactions')
    ]
    
    results = []
    
    try:
        os.chdir(os.path.join(os.path.dirname(__file__), 'frontend'))
        
        for test_file, test_name in frontend_tests:
            print(f"\nExecutando {test_name}...")
            
            result = subprocess.run([sys.executable, test_file], 
                                  capture_output=True, text=True)
            
            print(result.stdout)
            if result.stderr:
                print("STDERR:", result.stderr)
            
            success = result.returncode == 0
            results.append((test_name, success))
            
            if success:
                print(f"{test_name}: PASSOU")
            else:
                print(f"{test_name}: FALHOU")
        
        return results
    except Exception as e:
        print(f"Erro ao executar testes de frontend: {str(e)}")
        return [(name, False) for _, name in frontend_tests]

def run_bdd_tests():
    """Executar testes BDD"""
    print_header("EXECUTANDO TESTES BDD")
    
    try:
        os.chdir(os.path.dirname(__file__))
        result = subprocess.run([sys.executable, 'run_bdd_tests.py'], 
                              capture_output=True, text=True)
        
        print(result.stdout)
        if result.stderr:
            print("STDERR:", result.stderr)
        
        return result.returncode == 0
    except Exception as e:
        print(f"Erro ao executar testes BDD: {str(e)}")
        return False

def generate_report(api_result, frontend_results, bdd_result):
    """Gerar relatório final"""
    print_header("RELATORIO FINAL DOS TESTES")
    
    start_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    print(f"Data/Hora: {start_time}")
    print(f"Projeto: Desafio Accenture - Automacao de Testes")
    
    print(f"\nRESULTADOS:")
    
    api_status = "PASSOU" if api_result else "FALHOU"
    print(f"   API Tests: {api_status}")
    
    print(f"   Frontend Tests:")
    frontend_passed = 0
    for test_name, success in frontend_results:
        status = "PASSOU" if success else "FALHOU"
        print(f"      - {test_name}: {status}")
        if success:
            frontend_passed += 1
    
    bdd_status = "PASSOU" if bdd_result else "FALHOU"
    print(f"   BDD Tests: {bdd_status}")
    
    total_tests = 1 + len(frontend_results) + 1
    passed_tests = (1 if api_result else 0) + frontend_passed + (1 if bdd_result else 0)
    
    print(f"\nRESUMO GERAL:")
    print(f"   Total de categorias testadas: {total_tests}")
    print(f"   Categorias que passaram: {passed_tests}")
    print(f"   Taxa de sucesso: {(passed_tests/total_tests)*100:.1f}%")
    
    if passed_tests == total_tests:
        print(f"\nTODOS OS TESTES PASSARAM! DESAFIO CONCLUIDO COM SUCESSO!")
    else:
        print(f"\nALGUNS TESTES FALHARAM. Verifique os logs acima.")
    
    return passed_tests == total_tests

def main():
    """Função principal"""
    print_header("DESAFIO ACCENTURE - AUTOMACAO COMPLETA")
    print("Iniciando execucao de todos os testes...")
    print("Ordem: API -> Frontend -> BDD")
    
    api_result = run_api_tests()
    frontend_results = run_frontend_tests()
    bdd_result = run_bdd_tests()
    overall_success = generate_report(api_result, frontend_results, bdd_result)
    sys.exit(0 if overall_success else 1)

if __name__ == "__main__":
    main()
