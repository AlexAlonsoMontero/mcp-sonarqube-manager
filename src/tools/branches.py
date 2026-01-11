from fastmcp import FastMCP

from cache import get_project_key_by_name
from config import sonar


def _format_percentage_metric(value):
    """Formatea una métrica con porcentaje si tiene valor válido"""
    return f"{value}%" if value != 'N/A' else 'N/A'


def _extract_metrics_dict(measures):
    """Extrae y convierte las métricas de la respuesta de SonarQube a un diccionario"""
    metrics_dict = {}
    for measure in measures.get('component', {}).get('measures', []):
        metric_key = measure['metric']
        value = measure.get('value', 'N/A')
        metrics_dict[metric_key] = value
    return metrics_dict


def _build_metrics_response(metrics_dict):
    """Construye la respuesta final formateando las métricas"""
    return {
        "lines_of_code": metrics_dict.get('ncloc', 'N/A'),
        "coverage": _format_percentage_metric(metrics_dict.get('coverage', 'N/A')),
        "bugs": metrics_dict.get('bugs', 'N/A'),
        "vulnerabilities": metrics_dict.get('vulnerabilities', 'N/A'),
        "code_smells": metrics_dict.get('code_smells', 'N/A'),
        "technical_debt_minutes": metrics_dict.get('sqale_index', 'N/A'),
        "duplicated_lines_density": _format_percentage_metric(metrics_dict.get('duplicated_lines_density', 'N/A'))
    }


def _extract_metrics_as_float(measures):
    """Extrae métricas convirtiéndolas a float para cálculos de comparación"""
    metrics_dict = {}
    for measure in measures.get('component', {}).get('measures', []):
        metric_key = measure['metric']
        value = float(measure.get('value', 0))
        metrics_dict[metric_key] = value
    return metrics_dict


def _determine_trend(metric, difference):
    """Determina la tendencia (mejor/peor/igual) según el tipo de métrica y la diferencia"""
    if difference == 0:
        return "same"
    
    quality_metrics = ['bugs', 'vulnerabilities', 'code_smells', 'duplicated_lines_density']
    is_quality_metric = metric in quality_metrics
    
    # Para métricas de calidad, diferencia negativa es mejor; para otras, positiva es mejor
    if is_quality_metric:
        is_better = difference < 0
    else:
        is_better = difference > 0
    
    return "better" if is_better else "worse"


def _build_comparison_entry(base_branch, compare_branch, base_value, compare_value, metric):
    """Construye una entrada de comparación para una métrica"""
    difference = compare_value - base_value
    trend = _determine_trend(metric, difference)
    
    return {
        base_branch: base_value,
        compare_branch: compare_value,
        "difference": difference,
        "trend": trend
    }


def _register_list_branches_tool(mcp: FastMCP):
    """Registra herramienta para listar branches"""
    
    @mcp.tool()
    def list_project_branches(project_name: str) -> dict:
        """
        Lista todos los branches analizados de un proyecto.
        
        Muestra las ramas que tienen análisis en SonarQube.
        """
        project_key = get_project_key_by_name(project_name)
        
        if not project_key:
            return {
                "success": False,
                "error": f"Proyecto '{project_name}' no encontrado en el caché"
            }
        
        try:
            branches = sonar.project_branches.search_project_branches(project=project_key)
            
            if not branches or 'branches' not in branches:
                return {
                    "success": False,
                    "error": "No se pudieron obtener los branches"
                }
            
            branches_list = []
            for branch in branches['branches']:
                branches_list.append({
                    "name": branch.get('name', 'N/A'),
                    "is_main": branch.get('isMain', False),
                    "type": branch.get('type', 'N/A'),
                    "status": branch.get('status', {}).get('qualityGateStatus', 'N/A'),
                    "analysis_date": branch.get('analysisDate', 'N/A')
                })
            
            return {
                "success": True,
                "project": project_name,
                "branches": branches_list,
                "total": len(branches_list)
            }
        except (ValueError, KeyError):
            return {
                "success": False,
                "error": "Error al listar branches"
            }



def _register_branch_metrics_tool(mcp: FastMCP):
    """Registra herramienta para obtener métricas de un branch"""
    
    @mcp.tool()
    def get_branch_metrics(project_name: str, branch_name: str) -> dict:
        """
        Obtiene las métricas de un branch específico.
        
        Muestra coverage, bugs, vulnerabilities, etc. de una rama específica.
        """
        project_key = get_project_key_by_name(project_name)
        
        if not project_key:
            return {
                "success": False,
                "error": f"Proyecto '{project_name}' no encontrado en el caché"
            }
        
        if not branch_name or not branch_name.strip():
            return {
                "success": False,
                "error": "El nombre del branch no puede estar vacío"
            }
        
        try:
            metrics_keys = [
                "ncloc",
                "coverage",
                "bugs",
                "vulnerabilities",
                "code_smells",
                "sqale_index",
                "duplicated_lines_density"
            ]
            
            measures = sonar.measures.get_component_with_specified_measures(
                component=project_key,
                branch=branch_name,
                metricKeys=",".join(metrics_keys)
            )
            
            if not measures or 'component' not in measures:
                return {
                    "success": False,
                    "error": "No se pudieron obtener las métricas del branch"
                }
            
            metrics_dict = _extract_metrics_dict(measures)
            
            return {
                "success": True,
                "project": project_name,
                "branch": branch_name,
                "metrics": _build_metrics_response(metrics_dict)
            }
        except (ValueError, KeyError):
            return {
                "success": False,
                "error": "Error al obtener métricas"
            }



def _register_branch_listing_tools(mcp: FastMCP):
    """Registra herramientas de listado de branches"""
    _register_list_branches_tool(mcp)
    _register_branch_metrics_tool(mcp)


def _register_compare_branches_tool(mcp: FastMCP):
    """Registra herramienta para comparar branches"""
    
    @mcp.tool()
    def compare_branches(
        project_name: str,
        base_branch: str,
        compare_branch: str
    ) -> dict:
        """
        Compara las métricas entre dos branches.
        
        Útil para ver diferencias entre main y feature branch antes de merge.
        """
        project_key = get_project_key_by_name(project_name)
        
        if not project_key:
            return {
                "success": False,
                "error": f"Proyecto '{project_name}' no encontrado en el caché"
            }
        
        if not base_branch or not compare_branch:
            return {
                "success": False,
                "error": "Debe especificar ambos branches para comparar"
            }
        
        try:
            metrics_keys = [
                "bugs",
                "vulnerabilities",
                "code_smells",
                "coverage",
                "duplicated_lines_density"
            ]
            
            # Obtener métricas de ambos branches
            base_measures = sonar.measures.get_component_with_specified_measures(
                component=project_key,
                branch=base_branch,
                metricKeys=",".join(metrics_keys)
            )
            
            compare_measures = sonar.measures.get_component_with_specified_measures(
                component=project_key,
                branch=compare_branch,
                metricKeys=",".join(metrics_keys)
            )
            
            if not base_measures or not compare_measures:
                return {
                    "success": False,
                    "error": "No se pudieron obtener las métricas de uno o ambos branches"
                }
            
            # Extraer métricas numéricas para cálculos
            base_dict = _extract_metrics_as_float(base_measures)
            compare_dict = _extract_metrics_as_float(compare_measures)
            
            # Construir comparación de métricas
            comparison = {}
            for metric in metrics_keys:
                base_value = base_dict.get(metric, 0)
                compare_value = compare_dict.get(metric, 0)
                comparison[metric] = _build_comparison_entry(
                    base_branch, compare_branch, base_value, compare_value, metric
                )
            
            return {
                "success": True,
                "project": project_name,
                "base_branch": base_branch,
                "compare_branch": compare_branch,
                "comparison": comparison
            }
        except (ValueError, KeyError):
            return {
                "success": False,
                "error": "Error al comparar branches"
            }



def _register_branch_comparison_tools(mcp: FastMCP):
    """Registra herramientas de comparación de branches"""
    _register_compare_branches_tool(mcp)


def register_branch_tools(mcp: FastMCP):
    """Registra las herramientas relacionadas con branches"""
    _register_branch_listing_tools(mcp)
    _register_branch_comparison_tools(mcp)
