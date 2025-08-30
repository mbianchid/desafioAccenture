"""
Configuração do ambiente Behave
"""
import sys
import os

project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)

from steps.frontend_steps_fixed import cleanup_driver

def before_all(context):
    """Executado antes de todos os testes"""
    print("Iniciando execucao dos testes BDD")
    context.test_results = []

def before_scenario(context, scenario):
    """Executado antes de cada cenário"""
    print(f"\nIniciando cenario: {scenario.name}")
    context.scenario_name = scenario.name
    context.scenario_start_time = None

def after_scenario(context, scenario):
    """Executado após cada cenário"""
    cleanup_driver(context)
    
    status = "PASSOU" if scenario.status == "passed" else "FALHOU"
    print(f"Cenario '{scenario.name}': {status}")
    
    context.test_results.append({
        'scenario': scenario.name,
        'status': scenario.status,
        'tags': list(scenario.tags) if scenario.tags else []
    })

def after_all(context):
    """Executado após todos os testes"""
    print(f"\nFinalizando execucao dos testes BDD")
    
    total_scenarios = len(context.test_results)
    passed_scenarios = len([r for r in context.test_results if r['status'] == 'passed'])
    failed_scenarios = total_scenarios - passed_scenarios
    
    print(f"Resumo: {total_scenarios} cenarios, {passed_scenarios} passaram, {failed_scenarios} falharam")
    
    if failed_scenarios > 0:
        print("Cenarios que falharam:")
        for result in context.test_results:
            if result['status'] != 'passed':
                print(f"  - {result['scenario']}")

def before_step(context, step):
    """Executado antes de cada step"""
    pass

def after_step(context, step):
    """Executado após cada step"""
    if step.status == "failed":
        print(f"Step falhou: {step.name}")
        if hasattr(step, 'exception') and step.exception:
            print(f"Erro: {step.exception}")

def before_tag(context, tag):
    """Executado antes de tags específicas"""
    if tag == "api":
        print("Preparando para testes de API")
    elif tag == "frontend":
        print("Preparando para testes de frontend")
    elif tag == "slow":
        print("Executando teste lento - aguarde...")

def after_tag(context, tag):
    """Executado após tags específicas"""
    if tag == "frontend":
        cleanup_driver(context)
