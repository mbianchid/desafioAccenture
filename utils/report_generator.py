"""
Gerador de relatórios para os testes do Desafio Accenture
"""
import json
import os
import time
from datetime import datetime
from typing import Dict, List, Any

class ReportGenerator:
    """Classe para gerar relatórios de testes"""
    
    def __init__(self, project_name="Desafio Accenture - Automação de Testes"):
        """Inicializar gerador de relatórios"""
        self.project_name = project_name
        self.start_time = datetime.now()
        self.test_results = []
        self.summary = {}
        self.reports_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "reports")
        
        os.makedirs(self.reports_dir, exist_ok=True)
    
    def add_test_result(self, test_name: str, category: str, status: str, 
                       duration: float = 0, details: Dict = None, error_message: str = None):
        """Adicionar resultado de teste"""
        result = {
            'test_name': test_name,
            'category': category,
            'status': status,
            'duration': duration,
            'timestamp': datetime.now().isoformat(),
            'details': details or {},
            'error_message': error_message
        }
        self.test_results.append(result)
    
    def calculate_summary(self):
        """Calcular resumo dos testes"""
        total_tests = len(self.test_results)
        passed_tests = len([r for r in self.test_results if r['status'] == 'PASSED'])
        failed_tests = len([r for r in self.test_results if r['status'] == 'FAILED'])
        skipped_tests = len([r for r in self.test_results if r['status'] == 'SKIPPED'])
        
        total_duration = sum(r['duration'] for r in self.test_results)
        
        categories = {}
        for result in self.test_results:
            category = result['category']
            if category not in categories:
                categories[category] = {'total': 0, 'passed': 0, 'failed': 0, 'skipped': 0}
            
            categories[category]['total'] += 1
            if result['status'] == 'PASSED':
                categories[category]['passed'] += 1
            elif result['status'] == 'FAILED':
                categories[category]['failed'] += 1
            else:
                categories[category]['skipped'] += 1
        
        self.summary = {
            'project_name': self.project_name,
            'execution_time': {
                'start': self.start_time.isoformat(),
                'end': datetime.now().isoformat(),
                'duration': total_duration
            },
            'totals': {
                'tests': total_tests,
                'passed': passed_tests,
                'failed': failed_tests,
                'skipped': skipped_tests,
                'success_rate': (passed_tests / total_tests * 100) if total_tests > 0 else 0
            },
            'categories': categories
        }
    
    def generate_html_report(self, filename: str = None) -> str:
        """Gerar relatório HTML"""
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"relatorio_testes_{timestamp}.html"
        
        filepath = os.path.join(self.reports_dir, filename)
        
        self.calculate_summary()
        
        html_content = f"""
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Relatório de Testes - {self.project_name}</title>
    <style>
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            margin: 0;
            padding: 20px;
            background-color: #f5f5f5;
            color: #333;
        }}
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            padding: 30px;
            border-radius: 10px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }}
        .header {{
            text-align: center;
            border-bottom: 3px solid #007acc;
            padding-bottom: 20px;
            margin-bottom: 30px;
        }}
        .header h1 {{
            color: #007acc;
            margin: 0;
            font-size: 2.5em;
        }}
        .header p {{
            color: #666;
            margin: 10px 0 0 0;
            font-size: 1.1em;
        }}
        .summary {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }}
        .summary-card {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 20px;
            border-radius: 10px;
            text-align: center;
        }}
        .summary-card.success {{
            background: linear-gradient(135deg, #4CAF50 0%, #45a049 100%);
        }}
        .summary-card.danger {{
            background: linear-gradient(135deg, #f44336 0%, #da190b 100%);
        }}
        .summary-card.warning {{
            background: linear-gradient(135deg, #ff9800 0%, #f57c00 100%);
        }}
        .summary-card h3 {{
            margin: 0 0 10px 0;
            font-size: 2em;
        }}
        .summary-card p {{
            margin: 0;
            opacity: 0.9;
        }}
        .categories {{
            margin-bottom: 30px;
        }}
        .category {{
            margin-bottom: 20px;
            border: 1px solid #ddd;
            border-radius: 8px;
            overflow: hidden;
        }}
        .category-header {{
            background: #f8f9fa;
            padding: 15px;
            border-bottom: 1px solid #ddd;
            font-weight: bold;
            color: #495057;
        }}
        .category-stats {{
            display: flex;
            justify-content: space-around;
            padding: 10px;
            background: #fff;
        }}
        .stat {{
            text-align: center;
        }}
        .stat-number {{
            font-size: 1.5em;
            font-weight: bold;
        }}
        .stat-label {{
            font-size: 0.9em;
            color: #666;
        }}
        .passed {{ color: #28a745; }}
        .failed {{ color: #dc3545; }}
        .skipped {{ color: #ffc107; }}
        .tests-table {{
            width: 100%;
            border-collapse: collapse;
            margin-top: 20px;
        }}
        .tests-table th,
        .tests-table td {{
            padding: 12px;
            text-align: left;
            border-bottom: 1px solid #ddd;
        }}
        .tests-table th {{
            background-color: #f8f9fa;
            font-weight: bold;
            color: #495057;
        }}
        .tests-table tr:hover {{
            background-color: #f8f9fa;
        }}
        .status-badge {{
            padding: 4px 8px;
            border-radius: 4px;
            font-size: 0.8em;
            font-weight: bold;
            text-transform: uppercase;
        }}
        .status-passed {{
            background-color: #d4edda;
            color: #155724;
        }}
        .status-failed {{
            background-color: #f8d7da;
            color: #721c24;
        }}
        .status-skipped {{
            background-color: #fff3cd;
            color: #856404;
        }}
        .error-details {{
            background-color: #f8f9fa;
            border-left: 4px solid #dc3545;
            padding: 10px;
            margin-top: 5px;
            font-family: monospace;
            font-size: 0.9em;
            white-space: pre-wrap;
        }}
        .progress-bar {{
            width: 100%;
            height: 20px;
            background-color: #e9ecef;
            border-radius: 10px;
            overflow: hidden;
            margin: 10px 0;
        }}
        .progress-fill {{
            height: 100%;
            background: linear-gradient(90deg, #28a745 0%, #20c997 100%);
            transition: width 0.3s ease;
        }}
        .footer {{
            text-align: center;
            margin-top: 40px;
            padding-top: 20px;
            border-top: 1px solid #ddd;
            color: #666;
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>Relatório de Testes</h1>
            <p>{self.project_name}</p>
            <p>Gerado em: {datetime.now().strftime('%d/%m/%Y às %H:%M:%S')}</p>
        </div>
        
        <div class="summary">
            <div class="summary-card">
                <h3>{self.summary['totals']['tests']}</h3>
                <p>Total de Testes</p>
            </div>
            <div class="summary-card success">
                <h3>{self.summary['totals']['passed']}</h3>
                <p>Testes Aprovados</p>
            </div>
            <div class="summary-card danger">
                <h3>{self.summary['totals']['failed']}</h3>
                <p>Testes Falharam</p>
            </div>
            <div class="summary-card warning">
                <h3>{self.summary['totals']['success_rate']:.1f}%</h3>
                <p>Taxa de Sucesso</p>
            </div>
        </div>
        
        <div class="progress-bar">
            <div class="progress-fill" style="width: {self.summary['totals']['success_rate']:.1f}%"></div>
        </div>
        
        <div class="categories">
            <h2>Resultados por Categoria</h2>
            {self._generate_categories_html()}
        </div>
        
        <div class="tests-details">
            <h2>Detalhes dos Testes</h2>
            <table class="tests-table">
                <thead>
                    <tr>
                        <th>Teste</th>
                        <th>Categoria</th>
                        <th>Status</th>
                        <th>Duração</th>
                        <th>Timestamp</th>
                    </tr>
                </thead>
                <tbody>
                    {self._generate_tests_table_html()}
                </tbody>
            </table>
        </div>
        
        <div class="footer">
            <p>Relatório gerado automaticamente pelo sistema de testes do Desafio Accenture</p>
            <p>Duração total da execução: {self.summary['execution_time']['duration']:.2f} segundos</p>
        </div>
    </div>
</body>
</html>
"""
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        return filepath
    
    def _generate_categories_html(self) -> str:
        """Gerar HTML das categorias"""
        html = ""
        for category, stats in self.summary['categories'].items():
            success_rate = (stats['passed'] / stats['total'] * 100) if stats['total'] > 0 else 0
            html += f"""
            <div class="category">
                <div class="category-header">
                    {category}
                    <div class="progress-bar" style="margin-top: 10px;">
                        <div class="progress-fill" style="width: {success_rate:.1f}%"></div>
                    </div>
                </div>
                <div class="category-stats">
                    <div class="stat">
                        <div class="stat-number">{stats['total']}</div>
                        <div class="stat-label">Total</div>
                    </div>
                    <div class="stat">
                        <div class="stat-number passed">{stats['passed']}</div>
                        <div class="stat-label">Passou</div>
                    </div>
                    <div class="stat">
                        <div class="stat-number failed">{stats['failed']}</div>
                        <div class="stat-label">Falhou</div>
                    </div>
                    <div class="stat">
                        <div class="stat-number">{success_rate:.1f}%</div>
                        <div class="stat-label">Taxa de Sucesso</div>
                    </div>
                </div>
            </div>
            """
        return html
    
    def _generate_tests_table_html(self) -> str:
        """Gerar HTML da tabela de testes"""
        html = ""
        for result in self.test_results:
            status_class = f"status-{result['status'].lower()}"
            timestamp = datetime.fromisoformat(result['timestamp']).strftime('%H:%M:%S')
            
            error_html = ""
            if result['error_message']:
                error_html = f'<div class="error-details">{result["error_message"]}</div>'
            
            html += f"""
            <tr>
                <td>
                    {result['test_name']}
                    {error_html}
                </td>
                <td>{result['category']}</td>
                <td><span class="status-badge {status_class}">{result['status']}</span></td>
                <td>{result['duration']:.2f}s</td>
                <td>{timestamp}</td>
            </tr>
            """
        return html
    
    def generate_json_report(self, filename: str = None) -> str:
        """Gerar relatório JSON"""
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"relatorio_testes_{timestamp}.json"
        
        filepath = os.path.join(self.reports_dir, filename)
        
        self.calculate_summary()
        
        report_data = {
            'summary': self.summary,
            'test_results': self.test_results,
            'generated_at': datetime.now().isoformat()
        }
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(report_data, f, indent=2, ensure_ascii=False)
        
        return filepath
    
    def generate_text_report(self, filename: str = None) -> str:
        """Gerar relatório em texto"""
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"relatorio_testes_{timestamp}.txt"
        
        filepath = os.path.join(self.reports_dir, filename)
        
        self.calculate_summary()
        
        content = f"""
{self.project_name}
{'='*60}

RESUMO EXECUTIVO
{'-'*20}
Data/Hora: {datetime.now().strftime('%d/%m/%Y às %H:%M:%S')}
Duração Total: {self.summary['execution_time']['duration']:.2f} segundos

MÉTRICAS GERAIS
{'-'*15}
Total de Testes: {self.summary['totals']['tests']}
Testes Aprovados: {self.summary['totals']['passed']}
Testes Falharam: {self.summary['totals']['failed']}
Testes Ignorados: {self.summary['totals']['skipped']}
Taxa de Sucesso: {self.summary['totals']['success_rate']:.1f}%

RESULTADOS POR CATEGORIA
{'-'*25}
"""
        for category, stats in self.summary['categories'].items():
            success_rate = (stats['passed'] / stats['total'] * 100) if stats['total'] > 0 else 0
            content += f"""
{category}:
  Total: {stats['total']} | Passou: {stats['passed']} | Falhou: {stats['failed']} | Taxa: {success_rate:.1f}%
"""
        content += f"""

DETALHES DOS TESTES
{'-'*19}
"""
        for result in self.test_results:
            timestamp = datetime.fromisoformat(result['timestamp']).strftime('%H:%M:%S')
            status_symbol = "[OK]" if result['status'] == 'PASSED' else "[ERRO]" if result['status'] == 'FAILED' else "[SKIP]"
            
            content += f"""
{status_symbol} {result['test_name']} ({result['category']})
    Duração: {result['duration']:.2f}s | Timestamp: {timestamp}
"""
            
            if result['error_message']:
                content += f"    Erro: {result['error_message']}\n"
        
        content += f"""

{'-'*60}
Relatório gerado automaticamente pelo sistema de testes
{'-'*60}
"""
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        
        return filepath
    
    def generate_all_reports(self) -> Dict[str, str]:
        """Gerar todos os tipos de relatório"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        reports = {
            'html': self.generate_html_report(f"relatorio_completo_{timestamp}.html"),
            'json': self.generate_json_report(f"relatorio_completo_{timestamp}.json"),
            'text': self.generate_text_report(f"relatorio_completo_{timestamp}.txt")
        }
        
        return reports
    
    def print_summary(self):
        """Imprimir resumo no console"""
        self.calculate_summary()
        
        print("\n" + "="*60)
        print("  RELATÓRIO FINAL DOS TESTES")
        print("="*60)
        
        print(f"[PROJETO] {self.project_name}")
        print(f"[DATA] {datetime.now().strftime('%d/%m/%Y às %H:%M:%S')}")
        print(f"[DURACAO] {self.summary['execution_time']['duration']:.2f} segundos")
        
        print(f"\n[METRICAS] RESUMO GERAL:")
        print(f"   Total de Testes: {self.summary['totals']['tests']}")
        print(f"   Testes Aprovados: {self.summary['totals']['passed']}")
        print(f"   Testes Falharam: {self.summary['totals']['failed']}")
        print(f"   Taxa de Sucesso: {self.summary['totals']['success_rate']:.1f}%")
        
        print(f"\n[CATEGORIAS] RESULTADOS POR CATEGORIA:")
        for category, stats in self.summary['categories'].items():
            success_rate = (stats['passed'] / stats['total'] * 100) if stats['total'] > 0 else 0
            status = "[OK]" if stats['failed'] == 0 else "[ERRO]"
            print(f"   {status} {category}: {stats['passed']}/{stats['total']} ({success_rate:.1f}%)")
        
        if self.summary['totals']['success_rate'] == 100:
            print(f"\nTODOS OS TESTES PASSARAM! PROJETO CONCLUIDO COM SUCESSO!")
        elif self.summary['totals']['success_rate'] >= 80:
            print(f"\nMAIORIA DOS TESTES PASSOU! PROJETO EM BOA FORMA!")
        else:
            print(f"\nVARIOS TESTES FALHARAM. REVISAR IMPLEMENTACAO.")
