from fastmcp import FastMCP

from cache import get_project_key_by_name
from config import sonar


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
                "error": f"Error al listar branches"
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
            
            metrics_dict = {}
            for measure in measures['component'].get('measures', []):
                metric_key = measure['metric']
                value = measure.get('value', 'N/A')
                metrics_dict[metric_key] = value
            
            return {
                "success": True,
                "project": project_name,
                "branch": branch_name,
                "metrics": {
                    "lines_of_code": metrics_dict.get('ncloc', 'N/A'),
                    "coverage": metrics_dict.get('coverage', 'N/A') + '%' if metrics_dict.get('coverage') != 'N/A' else 'N/A',
                    "bugs": metrics_dict.get('bugs', 'N/A'),
                    "vulnerabilities": metrics_dict.get('vulnerabilities', 'N/A'),
                    "code_smells": metrics_dict.get('code_smells', 'N/A'),
                    "technical_debt_minutes": metrics_dict.get('sqale_index', 'N/A'),
                    "duplicated_lines_density": metrics_dict.get('duplicated_lines_density', 'N/A') + '%' if metrics_dict.get('duplicated_lines_density') != 'N/A' else 'N/A'
                }
            }
        except (ValueError, KeyError):
            return {
                "success": False,
                "error": f"Error al obtener métricas"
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
            
            # Obtener métricas del base branch
            base_measures = sonar.measures.get_component_with_specified_measures(
                component=project_key,
                branch=base_branch,
                metricKeys=",".join(metrics_keys)
            )
            
            # Obtener métricas del compare branch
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
            
            # Extraer métricas base
            base_dict = {}
            for measure in base_measures.get('component', {}).get('measures', []):
                base_dict[measure['metric']] = float(measure.get('value', 0))
            
            # Extraer métricas compare
            compare_dict = {}
            for measure in compare_measures.get('component', {}).get('measures', []):
                compare_dict[measure['metric']] = float(measure.get('value', 0))
            
            # Calcular diferencias
            comparison = {}
            for metric in metrics_keys:
                base_value = base_dict.get(metric, 0)
                compare_value = compare_dict.get(metric, 0)
                difference = compare_value - base_value
                
                # Determinar tendencia de forma legible
                is_quality_metric = metric in ['bugs', 'vulnerabilities', 'code_smells', 'duplicated_lines_density']
                is_better = (difference < 0 if is_quality_metric else difference > 0)
                trend = "better" if is_better else ("worse" if difference != 0 else "same")
                
                comparison[metric] = {
                    f"{base_branch}": base_value,
                    f"{compare_branch}": compare_value,
                    "difference": difference,
                    "trend": trend
                }
            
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
                "error": f"Error al comparar branches"
            }


def _register_branch_comparison_tools(mcp: FastMCP):
    """Registra herramientas de comparación de branches"""
    _register_compare_branches_tool(mcp)


def register_branch_tools(mcp: FastMCP):
    """Registra las herramientas relacionadas con branches"""
    _register_branch_listing_tools(mcp)
    _register_branch_comparison_tools(mcp)
