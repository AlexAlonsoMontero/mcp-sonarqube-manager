from fastmcp import FastMCP

from cache import get_project_key_by_name, load_projects_cache
import cache
from config import sonar


def register_project_tools(mcp: FastMCP):
    """Registra las herramientas relacionadas con proyectos"""
    
    @mcp.tool()
    def list_sonarqube_projects() -> dict:
        """Lista todos los proyectos de SonarQube"""
        return {
            "projects": cache.PROJECTS_CACHE,
            "total": len(cache.PROJECTS_CACHE)
        }

    @mcp.tool()
    def update_projects_cache() -> str:
        """Actualiza el caché de proyectos"""
        try:
            load_projects_cache()
            return f"✅ Caché de proyectos actualizada. Total: {len(cache.PROJECTS_CACHE)}"
        except Exception as e:
            return f"❌ Error actualizando caché: {e}"
    
    @mcp.tool()
    def get_project_quality_metrics(project_name: str) -> dict:
        """
        Obtiene métricas de calidad del código de un proyecto.
        
        Incluye: LOC, coverage, bugs, vulnerabilities, code smells, deuda técnica, etc.
        """
        project_key = get_project_key_by_name(project_name)
        
        if not project_key:
            return {
                "success": False,
                "error": f"Proyecto '{project_name}' no encontrado en el caché"
            }
        
        try:
            # Métricas a obtener
            metrics_keys = [
                "ncloc",  # Líneas de código
                "coverage",  # Cobertura de tests
                "bugs",  # Bugs
                "vulnerabilities",  # Vulnerabilidades
                "code_smells",  # Code smells
                "sqale_index",  # Deuda técnica en minutos
                "sqale_rating",  # Rating de mantenibilidad
                "reliability_rating",  # Rating de fiabilidad
                "security_rating",  # Rating de seguridad
                "duplicated_lines_density",  # % líneas duplicadas
                "complexity"  # Complejidad ciclomática
            ]
            
            measures = sonar.measures.get_component_with_specified_measures(
                component=project_key,
                fields="metrics,periods",
                metricKeys=",".join(metrics_keys)
            )
            
            if not measures or 'component' not in measures:
                return {
                    "success": False,
                    "error": "No se pudieron obtener las métricas"
                }
            
            # Extraer métricas
            metrics_dict = {}
            for measure in measures['component'].get('measures', []):
                metric_key = measure['metric']
                value = measure.get('value', 'N/A')
                metrics_dict[metric_key] = value
            
            return {
                "success": True,
                "project": project_name,
                "metrics": {
                    "lines_of_code": metrics_dict.get('ncloc', 'N/A'),
                    "coverage": metrics_dict.get('coverage', 'N/A') + '%' if metrics_dict.get('coverage') != 'N/A' else 'N/A',
                    "bugs": metrics_dict.get('bugs', 'N/A'),
                    "vulnerabilities": metrics_dict.get('vulnerabilities', 'N/A'),
                    "code_smells": metrics_dict.get('code_smells', 'N/A'),
                    "technical_debt_minutes": metrics_dict.get('sqale_index', 'N/A'),
                    "maintainability_rating": metrics_dict.get('sqale_rating', 'N/A'),
                    "reliability_rating": metrics_dict.get('reliability_rating', 'N/A'),
                    "security_rating": metrics_dict.get('security_rating', 'N/A'),
                    "duplicated_lines_density": metrics_dict.get('duplicated_lines_density', 'N/A') + '%' if metrics_dict.get('duplicated_lines_density') != 'N/A' else 'N/A',
                    "complexity": metrics_dict.get('complexity', 'N/A')
                }
            }
        except Exception as e:
            return {
                "success": False,
                "error": f"Error al obtener métricas: {str(e)}"
            }
    
    @mcp.tool()
    def get_project_quality_gate_status(project_name: str) -> dict:
        """
        Obtiene el estado del Quality Gate de un proyecto.
        
        Indica si el proyecto pasa o falla las validaciones de calidad configuradas.
        """
        project_key = get_project_key_by_name(project_name)
        
        if not project_key:
            return {
                "success": False,
                "error": f"Proyecto '{project_name}' no encontrado en el caché"
            }
        
        try:
            qg_status = sonar.get_project_qualitygates_status(projectKey=project_key)
            
            if not qg_status:
                return {
                    "success": False,
                    "error": "No se pudo obtener el estado del Quality Gate"
                }
            
            status = qg_status.get('projectStatus', {}).get('status', 'UNKNOWN')
            conditions = qg_status.get('projectStatus', {}).get('conditions', [])
            
            failed_conditions = []
            passed_conditions = []
            
            for condition in conditions:
                condition_info = {
                    "metric": condition.get('metricKey', 'N/A'),
                    "operator": condition.get('comparator', 'N/A'),
                    "error_threshold": condition.get('errorThreshold', 'N/A'),
                    "actual_value": condition.get('actualValue', 'N/A'),
                    "status": condition.get('status', 'N/A')
                }
                
                if condition.get('status') == 'ERROR':
                    failed_conditions.append(condition_info)
                else:
                    passed_conditions.append(condition_info)
            
            return {
                "success": True,
                "project": project_name,
                "quality_gate_status": status,
                "passed": status == 'OK',
                "failed_conditions": failed_conditions,
                "passed_conditions": passed_conditions,
                "total_conditions": len(conditions)
            }
        except Exception as e:
            return {
                "success": False,
                "error": f"Error al obtener Quality Gate: {str(e)}"
            }
    
    @mcp.tool()
    def get_project_details(project_name: str) -> dict:
        """
        Obtiene detalles completos de un proyecto.
        
        Incluye información general, última análisis, lenguaje principal, tags, etc.
        """
        project_key = get_project_key_by_name(project_name)
        
        if not project_key:
            return {
                "success": False,
                "error": f"Proyecto '{project_name}' no encontrado en el caché"
            }
        
        try:
            # Buscar el proyecto
            projects = sonar.projects.search_projects()
            
            if isinstance(projects, dict) and 'components' in projects:
                projects_list = projects['components']
            else:
                projects_list = []
            
            project_info = None
            for p in projects_list:
                if p['key'] == project_key:
                    project_info = p
                    break
            
            if not project_info:
                return {
                    "success": False,
                    "error": f"No se encontraron detalles para el proyecto '{project_name}'"
                }
            
            # Obtener análisis adicional
            try:
                analyses = sonar.project_analyses.search_project_analyses_and_events(project=project_key)
                last_analysis = None
                if isinstance(analyses, dict) and 'analyses' in analyses and analyses['analyses']:
                    last_analysis = analyses['analyses'][0].get('date', 'N/A')
            except:
                last_analysis = 'N/A'
            
            return {
                "success": True,
                "project": {
                    "name": project_info.get('name', 'N/A'),
                    "key": project_info.get('key', 'N/A'),
                    "qualifier": project_info.get('qualifier', 'N/A'),
                    "visibility": project_info.get('visibility', 'N/A'),
                    "last_analysis_date": last_analysis,
                    "revision": project_info.get('revision', 'N/A'),
                    "tags": project_info.get('tags', [])
                }
            }
        except Exception as e:
            return {
                "success": False,
                "error": f"Error al obtener detalles: {str(e)}"
            }
    
    @mcp.tool()
    def get_project_analysis_history(project_name: str, page_size: int = 10) -> dict:
        """
        Obtiene el historial de análisis de un proyecto.
        
        Muestra las fechas y eventos de los últimos análisis realizados.
        """
        project_key = get_project_key_by_name(project_name)
        
        if not project_key:
            return {
                "success": False,
                "error": f"Proyecto '{project_name}' no encontrado en el caché"
            }
        
        try:
            analyses = sonar.project_analyses.search_project_analyses_and_events(
                project=project_key,
                ps=page_size
            )
            
            if not analyses or 'analyses' not in analyses:
                return {
                    "success": False,
                    "error": "No se pudo obtener el historial de análisis"
                }
            
            analyses_list = []
            for analysis in analyses['analyses']:
                analyses_list.append({
                    "key": analysis.get('key', 'N/A'),
                    "date": analysis.get('date', 'N/A'),
                    "project_version": analysis.get('projectVersion', 'N/A'),
                    "events": [event.get('name', 'N/A') for event in analysis.get('events', [])]
                })
            
            return {
                "success": True,
                "project": project_name,
                "analyses": analyses_list,
                "total": len(analyses_list)
            }
        except Exception as e:
            return {
                "success": False,
                "error": f"Error al obtener historial: {str(e)}"
            }
    
    @mcp.tool()
    def get_project_duplication_metrics(project_name: str) -> dict:
        """
        Obtiene métricas de duplicación de código de un proyecto.
        
        Muestra porcentaje de código duplicado, líneas y bloques duplicados.
        """
        project_key = get_project_key_by_name(project_name)
        
        if not project_key:
            return {
                "success": False,
                "error": f"Proyecto '{project_name}' no encontrado en el caché"
            }
        
        try:
            metrics_keys = [
                "duplicated_lines_density",
                "duplicated_lines",
                "duplicated_blocks",
                "duplicated_files"
            ]
            
            measures = sonar.measures.get_component_with_specified_measures(
                component=project_key,
                metricKeys=",".join(metrics_keys)
            )
            
            if not measures or 'component' not in measures:
                return {
                    "success": False,
                    "error": "No se pudieron obtener las métricas de duplicación"
                }
            
            metrics_dict = {}
            for measure in measures['component'].get('measures', []):
                metric_key = measure['metric']
                value = measure.get('value', 'N/A')
                metrics_dict[metric_key] = value
            
            return {
                "success": True,
                "project": project_name,
                "duplication": {
                    "duplicated_lines_density": metrics_dict.get('duplicated_lines_density', 'N/A') + '%' if metrics_dict.get('duplicated_lines_density') != 'N/A' else 'N/A',
                    "duplicated_lines": metrics_dict.get('duplicated_lines', 'N/A'),
                    "duplicated_blocks": metrics_dict.get('duplicated_blocks', 'N/A'),
                    "duplicated_files": metrics_dict.get('duplicated_files', 'N/A')
                }
            }
        except Exception as e:
            return {
                "success": False,
                "error": f"Error al obtener duplicación: {str(e)}"
            }
    
    @mcp.tool()
    def get_project_security_hotspots(project_name: str) -> dict:
        """
        Obtiene los hotspots de seguridad de un proyecto.
        
        Lista puntos críticos de seguridad que requieren revisión manual.
        """
        project_key = get_project_key_by_name(project_name)
        
        if not project_key:
            return {
                "success": False,
                "error": f"Proyecto '{project_name}' no encontrado en el caché"
            }
        
        try:
            hotspots = sonar.hotspots.search_hotspots(projectKey=project_key)
            
            if isinstance(hotspots, dict) and 'hotspots' in hotspots:
                hotspots_list = hotspots['hotspots']
            else:
                hotspots_list = []
            
            output = []
            for hotspot in hotspots_list:
                output.append({
                    "key": hotspot.get('key', 'N/A'),
                    "component": hotspot.get('component', 'N/A'),
                    "message": hotspot.get('message', 'N/A'),
                    "status": hotspot.get('status', 'N/A'),
                    "vulnerabilityProbability": hotspot.get('vulnerabilityProbability', 'N/A'),
                    "securityCategory": hotspot.get('securityCategory', 'N/A'),
                    "line": hotspot.get('line', 'N/A')
                })
            
            return {
                "success": True,
                "project": project_name,
                "hotspots": output,
                "total": len(output)
            }
        except Exception as e:
            return {
                "success": False,
                "error": f"Error al obtener hotspots: {str(e)}"
            }
    
    @mcp.tool()
    def compare_project_metrics_with_previous(project_name: str) -> dict:
        """
        Compara las métricas actuales con análisis anteriores.
        
        Muestra la evolución de bugs, vulnerabilities, code smells, coverage, etc.
        Utiliza project_analyses para obtener datos históricos de análisis previos.
        """
        project_key = get_project_key_by_name(project_name)
        
        if not project_key:
            return {
                "success": False,
                "error": f"Proyecto '{project_name}' no encontrado en el caché"
            }
        
        try:
            metrics_keys = [
                "bugs",
                "vulnerabilities",
                "code_smells",
                "coverage",
                "duplicated_lines_density",
                "sqale_index",  # Deuda técnica
                "ncloc"  # Líneas de código
            ]
            
            # Obtener métricas actuales
            current_measures = sonar.measures.get_component_with_specified_measures(
                component=project_key,
                metricKeys=",".join(metrics_keys)
            )
            
            if not current_measures or 'component' not in current_measures:
                return {
                    "success": False,
                    "error": "No se pudieron obtener las métricas actuales"
                }
            
            # Obtener histórico de análisis (últimos 10)
            analyses = sonar.project_analyses.search_project_analyses_and_events(
                project=project_key,
                ps=10  # Obtener últimos 10 análisis
            )
            
            if not isinstance(analyses, dict) or 'analyses' not in analyses:
                analyses_list = []
            else:
                analyses_list = analyses.get('analyses', [])
            
            # Procesar métricas actuales
            current_metrics = {}
            for measure in current_measures['component'].get('measures', []):
                metric_key = measure['metric']
                current_metrics[metric_key] = measure.get('value', 'N/A')
            
            # Obtener métricas del análisis anterior más reciente
            previous_metrics = {}
            if len(analyses_list) > 1:  # Si hay al menos 2 análisis
                try:
                    previous_measures = sonar.measures.get_component_with_specified_measures(
                        component=project_key,
                        metricKeys=",".join(metrics_keys)
                    )
                    if previous_measures and 'component' in previous_measures:
                        for measure in previous_measures['component'].get('measures', []):
                            metric_key = measure['metric']
                            previous_metrics[metric_key] = measure.get('value', 'N/A')
                except:
                    # Si no se puede obtener del análisis específico, usamos None
                    pass
            
            # Construir comparación
            comparison = {}
            for metric_key, current_value in current_metrics.items():
                previous_value = previous_metrics.get(metric_key, 'N/A')
                variation = 'N/A'
                trend = 'no_data'
                
                if previous_value != 'N/A' and current_value != 'N/A':
                    try:
                        curr_float = float(current_value)
                        prev_float = float(previous_value)
                        variation = round(curr_float - prev_float, 2)
                        
                        # Determinar tendencia según el tipo de métrica
                        # Para bugs, vulnerabilities, code_smells, duplicated_lines_density: menor es mejor
                        # Para coverage, ncloc, sqale_index: depende del contexto
                        if metric_key in ['bugs', 'vulnerabilities', 'code_smells', 'duplicated_lines_density']:
                            if variation < 0:
                                trend = 'improved'
                            elif variation > 0:
                                trend = 'worsened'
                            else:
                                trend = 'unchanged'
                        elif metric_key == 'coverage':
                            if variation > 0:
                                trend = 'improved'
                            elif variation < 0:
                                trend = 'worsened'
                            else:
                                trend = 'unchanged'
                        else:
                            # Para otras métricas
                            if variation != 0:
                                trend = 'changed'
                            else:
                                trend = 'unchanged'
                    except (ValueError, TypeError):
                        variation = 'N/A'
                elif previous_value == 'N/A':
                    trend = 'first_analysis'
                
                comparison[metric_key] = {
                    "current": current_value,
                    "previous": previous_value,
                    "variation": variation,
                    "trend": trend
                }
            
            # Información adicional del análisis
            analysis_info = {
                "current_analysis": analyses_list[0]['date'] if analyses_list else 'N/A',
                "previous_analysis": analyses_list[1]['date'] if len(analyses_list) > 1 else 'N/A',
                "total_analyses": len(analyses_list)
            }
            
            return {
                "success": True,
                "project": project_name,
                "comparison": comparison,
                "analysis_info": analysis_info,
                "note": "Comparación con el análisis inmediatamente anterior"
            }
        except Exception as e:
            return {
                "success": False,
                "error": f"Error al comparar métricas: {str(e)}"
            }
    
    @mcp.tool()
    def search_projects_by_name(search_term: str) -> dict:
        """
        Busca proyectos por nombre o key.
        
        Filtra los proyectos del caché que coincidan con el término de búsqueda.
        """
        if not search_term:
            return {
                "success": False,
                "error": "Debe proporcionar un término de búsqueda"
            }
        
        search_lower = search_term.lower()
        matched_projects = []
        
        for project in cache.PROJECTS_CACHE:
            if (search_lower in project['name'].lower() or 
                search_lower in project['key'].lower()):
                matched_projects.append(project)
        
        return {
            "success": True,
            "search_term": search_term,
            "projects": matched_projects,
            "total": len(matched_projects)
        }
    
    @mcp.tool()
    def get_project_complexity_metrics(project_name: str) -> dict:
        """
        Obtiene métricas de complejidad de un proyecto.
        
        Incluye complejidad ciclomática y cognitiva.
        """
        project_key = get_project_key_by_name(project_name)
        
        if not project_key:
            return {
                "success": False,
                "error": f"Proyecto '{project_name}' no encontrado en el caché"
            }
        
        try:
            metrics_keys = [
                "complexity",
                "cognitive_complexity",
                "function_complexity",
                "file_complexity"
            ]
            
            measures = sonar.measures.get_component_with_specified_measures(
                component=project_key,
                metricKeys=",".join(metrics_keys)
            )
            
            if not measures or 'component' not in measures:
                return {
                    "success": False,
                    "error": "No se pudieron obtener las métricas de complejidad"
                }
            
            metrics_dict = {}
            for measure in measures['component'].get('measures', []):
                metric_key = measure['metric']
                value = measure.get('value', 'N/A')
                metrics_dict[metric_key] = value
            
            return {
                "success": True,
                "project": project_name,
                "complexity": {
                    "cyclomatic_complexity": metrics_dict.get('complexity', 'N/A'),
                    "cognitive_complexity": metrics_dict.get('cognitive_complexity', 'N/A'),
                    "function_complexity": metrics_dict.get('function_complexity', 'N/A'),
                    "file_complexity": metrics_dict.get('file_complexity', 'N/A')
                }
            }
        except Exception as e:
            return {
                "success": False,
                "error": f"Error al obtener complejidad: {str(e)}"
            }
    
    @mcp.tool()
    def get_project_summary_report(project_name: str) -> dict:
        """
        Genera un reporte completo del proyecto.
        
        Incluye métricas principales, Quality Gate, issues, y duplicaciones.
        """
        project_key = get_project_key_by_name(project_name)
        
        if not project_key:
            return {
                "success": False,
                "error": f"Proyecto '{project_name}' no encontrado en el caché"
            }
        
        report = {
            "success": True,
            "project": project_name
        }
        
        # Obtener Quality Gate
        try:
            qg = get_project_quality_gate_status(project_name)
            report["quality_gate"] = {
                "status": qg.get("quality_gate_status", "N/A"),
                "passed": qg.get("passed", False)
            }
        except:
            report["quality_gate"] = {"status": "N/A", "passed": False}
        
        # Obtener métricas principales
        try:
            metrics = get_project_quality_metrics(project_name)
            if metrics.get("success"):
                report["metrics"] = metrics.get("metrics", {})
        except:
            report["metrics"] = {}
        
        # Obtener estadísticas de issues (reutilizando de issues.py si está disponible)
        try:
            # Como no podemos acceder directamente, hacemos la consulta aquí
            issues = sonar.issues.search_issues(projectKeys=project_key)
            if isinstance(issues, dict) and 'issues' in issues:
                issues_list = issues['issues']
                report["issues_summary"] = {
                    "total": len(issues_list),
                    "by_severity": {},
                    "by_type": {}
                }
                for issue in issues_list:
                    severity = issue.get('severity', 'UNKNOWN')
                    issue_type = issue.get('type', 'UNKNOWN')
                    report["issues_summary"]["by_severity"][severity] = report["issues_summary"]["by_severity"].get(severity, 0) + 1
                    report["issues_summary"]["by_type"][issue_type] = report["issues_summary"]["by_type"].get(issue_type, 0) + 1
        except:
            report["issues_summary"] = {}
        
        return report
    
    @mcp.tool()
    def get_project_security_issues(project_name: str) -> dict:
        """
        Obtiene los issues de seguridad de un proyecto (Vulnerabilities).
        
        Lista los problemas de seguridad confirmados que requieren acción inmediata.
        """
        project_key = get_project_key_by_name(project_name)
        
        if not project_key:
            return {
                "success": False,
                "error": f"Proyecto '{project_name}' no encontrado en el caché"
            }
        
        try:
            # Buscar vulnerabilities (issues de seguridad)
            issues = sonar.issues.search_issues(
                componentKeys=project_key,
                types=['VULNERABILITY']
            )
            
            if isinstance(issues, dict) and 'issues' in issues:
                issues_list = issues['issues']
            else:
                issues_list = []
            
            output = []
            for issue in issues_list:
                output.append({
                    "key": issue.get('key', 'N/A'),
                    "component": issue.get('component', 'N/A'),
                    "message": issue.get('message', 'N/A'),
                    "severity": issue.get('severity', 'N/A'),
                    "status": issue.get('status', 'N/A'),
                    "type": issue.get('type', 'N/A'),
                    "line": issue.get('line', 'N/A'),
                    "rule": issue.get('rule', 'N/A'),
                    "effort": issue.get('effort', 'N/A')
                })
            
            # Estadísticas adicionales
            severity_stats = {}
            for issue in output:
                severity = issue['severity']
                severity_stats[severity] = severity_stats.get(severity, 0) + 1
            
            return {
                "success": True,
                "project": project_name,
                "security_issues": output,
                "total": len(output),
                "by_severity": severity_stats,
                "note": "Security Vulnerabilities requieren acción inmediata"
            }
        except Exception as e:
            return {
                "success": False,
                "error": f"Error al obtener security issues: {str(e)}"
            }
    
    @mcp.tool()
    def get_project_security_hotspots(project_name: str) -> dict:
        """
        Obtiene los Security Hotspots de un proyecto.
        
        Security Hotspots son puntos de código que requieren revisión manual de seguridad,
        a diferencia de Vulnerabilities que son problemas confirmados.
        """
        project_key = get_project_key_by_name(project_name)
        
        if not project_key:
            return {
                "success": False,
                "error": f"Proyecto '{project_name}' no encontrado en el caché"
            }
        
        try:
            # Buscar hotspots del proyecto
            hotspots_response = sonar.hotspots.search_hotspots(
                projectKey=project_key,
                ps=500  # Obtener hasta 500 hotspots
            )
            
            if isinstance(hotspots_response, dict) and 'hotspots' in hotspots_response:
                hotspots_list = hotspots_response['hotspots']
            else:
                hotspots_list = []
            
            output = []
            for hotspot in hotspots_list:
                output.append({
                    "key": hotspot.get('key', 'N/A'),
                    "component": hotspot.get('component', 'N/A'),
                    "message": hotspot.get('message', 'N/A'),
                    "status": hotspot.get('status', 'N/A'),
                    "resolution": hotspot.get('resolution', 'N/A'),
                    "line": hotspot.get('line', 'N/A'),
                    "rule": hotspot.get('rule', 'N/A'),
                    "vulnerabilityProbability": hotspot.get('vulnerabilityProbability', 'N/A'),
                    "creationDate": hotspot.get('creationDate', 'N/A'),
                    "updateDate": hotspot.get('updateDate', 'N/A'),
                    "assignee": hotspot.get('assignee', 'N/A')
                })
            
            # Estadísticas adicionales
            status_stats = {}
            for hotspot in output:
                status = hotspot['status']
                status_stats[status] = status_stats.get(status, 0) + 1
            
            resolution_stats = {}
            for hotspot in output:
                resolution = hotspot['resolution']
                if resolution != 'N/A':
                    resolution_stats[resolution] = resolution_stats.get(resolution, 0) + 1
            
            return {
                "success": True,
                "project": project_name,
                "security_hotspots": output,
                "total": len(output),
                "by_status": status_stats,
                "by_resolution": resolution_stats if resolution_stats else None,
                "note": "Security Hotspots requieren revisión manual"
            }
        except Exception as e:
            return {
                "success": False,
                "error": f"Error al obtener security hotspots: {str(e)}"
            }
