from fastmcp import FastMCP

from cache import get_project_key_by_name
from config import sonar


def _register_issue_listing_tools(mcp: FastMCP):
    """Registra herramientas de listado y búsqueda de issues"""
    
    @mcp.tool()
    def list_sonarqube_issues_by_severity(
        project_name: str, 
        severity: str = "MAJOR"
    ) -> dict:
        """
        Lista los issues de un proyecto filtrados por severidad.
        
        Severidades disponibles: BLOCKER, CRITICAL, MAJOR, MINOR, INFO
        """
        # Obtener la key del proyecto desde el caché
        project_key = get_project_key_by_name(project_name)
        
        if not project_key:
            return {
                "success": False,
                "error": f"Proyecto '{project_name}' no encontrado en el caché",
                "issues": [],
                "total": 0
            }
        
        # Validar severidad
        valid_severities = ["BLOCKER", "CRITICAL", "MAJOR", "MINOR", "INFO"]
        severity_upper = severity.upper()
        
        if severity_upper not in valid_severities:
            return {
                "success": False,
                "error": f"Severidad inválida. Use: {', '.join(valid_severities)}",
                "issues": [],
                "total": 0
            }
        
        try:
            issues = sonar.issues.search_issues(
                projectKeys=project_key, 
                severities=[severity_upper]
            )
            
            if isinstance(issues, dict) and 'issues' in issues:
                issues = issues['issues']

            output = []
            for issue in issues:
                output.append({
                    "key": issue['key'],
                    "component": issue['component'],
                    "message": issue['message'],
                    "severity": issue['severity'],
                    "status": issue['status'],
                    "type": issue.get('type', 'N/A'),
                    "line": issue.get('line', 'N/A')
                })

            return {
                "success": True,
                "project": project_name,
                "severity": severity_upper,
                "issues": output,
                "total": len(output)
            }
        except Exception as e:
            return {
                "success": False,
                "error": f"Error al obtener issues: {str(e)}",
                "issues": [],
                "total": 0
            }
    
    @mcp.tool()
    def list_sonarqube_issues_by_type(
        project_name: str,
        issue_type: str = "BUG"
    ) -> dict:
        """
        Lista los issues de un proyecto filtrados por tipo.
        
        Tipos disponibles: BUG, VULNERABILITY, CODE_SMELL, SECURITY_HOTSPOT
        """
        project_key = get_project_key_by_name(project_name)
        
        if not project_key:
            return {
                "success": False,
                "error": f"Proyecto '{project_name}' no encontrado en el caché",
                "issues": [],
                "total": 0
            }
        
        valid_types = ["BUG", "VULNERABILITY", "CODE_SMELL", "SECURITY_HOTSPOT"]
        type_upper = issue_type.upper()
        
        if type_upper not in valid_types:
            return {
                "success": False,
                "error": f"Tipo inválido. Use: {', '.join(valid_types)}",
                "issues": [],
                "total": 0
            }
        
        try:
            issues = sonar.issues.search_issues(
                projectKeys=project_key,
                types=[type_upper]
            )
            
            if isinstance(issues, dict) and 'issues' in issues:
                issues = issues['issues']

            output = []
            for issue in issues:
                output.append({
                    "key": issue['key'],
                    "component": issue['component'],
                    "message": issue['message'],
                    "severity": issue['severity'],
                    "status": issue['status'],
                    "type": issue.get('type', 'N/A'),
                    "line": issue.get('line', 'N/A')
                })

            return {
                "success": True,
                "project": project_name,
                "issue_type": type_upper,
                "issues": output,
                "total": len(output)
            }
        except Exception as e:
            return {
                "success": False,
                "error": f"Error al obtener issues: {str(e)}",
                "issues": [],
                "total": 0
            }
    
    @mcp.tool()
    def search_issues_by_file(project_name: str, file_path: str) -> dict:
        """
        Busca todos los issues de un archivo específico.
        
        Útil para enfocarse en problemas de un archivo concreto.
        """
        project_key = get_project_key_by_name(project_name)
        
        if not project_key:
            return {
                "success": False,
                "error": f"Proyecto '{project_name}' no encontrado en el caché",
                "issues": [],
                "total": 0
            }
        
        if not file_path or not file_path.strip():
            return {
                "success": False,
                "error": "La ruta del archivo no puede estar vacía",
                "issues": [],
                "total": 0
            }
        
        try:
            # Construir el componente completo (project_key:file_path)
            component = f"{project_key}:{file_path}"
            
            issues = sonar.issues.search_issues(
                componentKeys=component
            )
            
            if isinstance(issues, dict) and 'issues' in issues:
                issues_list = issues['issues']
            else:
                issues_list = []

            output = []
            for issue in issues_list:
                output.append({
                    "key": issue['key'],
                    "message": issue['message'],
                    "severity": issue['severity'],
                    "status": issue['status'],
                    "type": issue.get('type', 'N/A'),
                    "line": issue.get('line', 'N/A'),
                    "rule": issue.get('rule', 'N/A')
                })

            return {
                "success": True,
                "project": project_name,
                "file": file_path,
                "issues": output,
                "total": len(output)
            }
        except Exception as e:
            return {
                "success": False,
                "error": f"Error al buscar issues: {str(e)}",
                "issues": [],
                "total": 0
            }


def _register_issue_management_tools(mcp: FastMCP):
    """Registra herramientas de gestión de issues"""
    
    @mcp.tool()
    def get_sonarqube_issue_details(issue_key: str) -> dict:
        """
        Obtiene los detalles completos de un issue específico.
        
        Proporciona información detallada incluyendo la regla violada,
        ubicación exacta del código, y esfuerzo estimado para corregir.
        """
        try:
            # La API de python-sonarqube-api no tiene un método directo para un issue
            # Usamos search_issues con el key específico
            issues = sonar.issues.search_issues(issues=[issue_key])
            
            if isinstance(issues, dict) and 'issues' in issues:
                issues_list = issues['issues']
                
                if not issues_list:
                    return {
                        "success": False,
                        "error": f"Issue '{issue_key}' no encontrado"
                    }
                
                issue = issues_list[0]
                
                return {
                    "success": True,
                    "issue": {
                        "key": issue['key'],
                        "rule": issue.get('rule', 'N/A'),
                        "severity": issue['severity'],
                        "status": issue['status'],
                        "type": issue.get('type', 'N/A'),
                        "message": issue['message'],
                        "component": issue['component'],
                        "project": issue.get('project', 'N/A'),
                        "line": issue.get('line', 'N/A'),
                        "effort": issue.get('effort', 'N/A'),
                        "debt": issue.get('debt', 'N/A'),
                        "author": issue.get('author', 'N/A'),
                        "creationDate": issue.get('creationDate', 'N/A'),
                        "updateDate": issue.get('updateDate', 'N/A')
                    }
                }
            
            return {
                "success": False,
                "error": "Respuesta inesperada de la API"
            }
        except Exception as e:
            return {
                "success": False,
                "error": f"Error al obtener detalles: {str(e)}"
            }
    
    @mcp.tool()
    def get_sonarqube_issues_statistics(project_name: str) -> dict:
        """
        Obtiene estadísticas resumidas de los issues de un proyecto.
        
        Incluye conteos por severidad, tipo y estado.
        """
        project_key = get_project_key_by_name(project_name)
        
        if not project_key:
            return {
                "success": False,
                "error": f"Proyecto '{project_name}' no encontrado en el caché"
            }
        
        try:
            # Obtener todos los issues del proyecto
            issues = sonar.issues.search_issues(projectKeys=project_key)
            
            if isinstance(issues, dict) and 'issues' in issues:
                issues_list = issues['issues']
            else:
                issues_list = []
            
            # Calcular estadísticas
            stats = {
                "by_severity": {},
                "by_type": {},
                "by_status": {}
            }
            
            for issue in issues_list:
                # Por severidad
                severity = issue.get('severity', 'UNKNOWN')
                stats["by_severity"][severity] = stats["by_severity"].get(severity, 0) + 1
                
                # Por tipo
                issue_type = issue.get('type', 'UNKNOWN')
                stats["by_type"][issue_type] = stats["by_type"].get(issue_type, 0) + 1
                
                # Por estado
                status = issue.get('status', 'UNKNOWN')
                stats["by_status"][status] = stats["by_status"].get(status, 0) + 1
            
            return {
                "success": True,
                "project": project_name,
                "total_issues": len(issues_list),
                "statistics": stats
            }
        except Exception as e:
            return {
                "success": False,
                "error": f"Error al obtener estadísticas: {str(e)}"
            }
    
    @mcp.tool()
    def add_comment_to_issue(issue_key: str, comment: str) -> dict:
        """
        Añade un comentario a un issue.
        
        Útil para documentar hallazgos, soluciones o colaborar con el equipo.
        """
        if not comment or not comment.strip():
            return {
                "success": False,
                "error": "El comentario no puede estar vacío"
            }
        
        try:
            # Usar el método extendido del cliente SonarQube
            result = sonar.add_comment_to_issue(
                issue=issue_key,
                text=comment
            )
            
            # Verificar si hubo un error en la respuesta
            if isinstance(result, dict) and 'errors' in result:
                return {
                    "success": False,
                    "error": f"Error del servidor: {result['errors']}"
                }
            
            return {
                "success": True,
                "message": f"Comentario añadido al issue '{issue_key}'",
                "issue_key": issue_key,
                "comment_text": comment[:100] + "..." if len(comment) > 100 else comment
            }
        except Exception as e:
            return {
                "success": False,
                "error": f"Error al añadir comentario: {str(e)}"
            }
    
    @mcp.tool()
    def assign_issue_to_user(issue_key: str, assignee: str) -> dict:
        """
        Asigna un issue a un usuario.
        
        El assignee debe ser el login del usuario en SonarQube.
        """
        if not assignee or not assignee.strip():
            return {
                "success": False,
                "error": "El assignee no puede estar vacío"
            }
        
        try:
            # Usar el método extendido del cliente SonarQube
            result = sonar.assign_issue(
                issue=issue_key,
                assignee=assignee
            )
            
            # Verificar si hubo un error en la respuesta
            if isinstance(result, dict) and 'errors' in result:
                return {
                    "success": False,
                    "error": f"Error del servidor: {result['errors']}"
                }
            
            return {
                "success": True,
                "message": f"Issue '{issue_key}' asignado a '{assignee}'",
                "issue_key": issue_key,
                "assignee": assignee
            }
        except Exception as e:
            return {
                "success": False,
                "error": f"Error al asignar issue: {str(e)}"
            }
    
    @mcp.tool()
    def change_sonarqube_issue_status(
        issue_key: str,
        transition: str
    ) -> dict:
        """
        Cambia el estado de un issue.
        
        Transiciones disponibles: confirm, unconfirm, resolve, reopen, falsepositive, wontfix
        """
        valid_transitions = [
            "confirm", "unconfirm", "resolve", "reopen", 
            "falsepositive", "wontfix"
        ]
        transition_lower = transition.lower()
        
        if transition_lower not in valid_transitions:
            return {
                "success": False,
                "error": f"Transición inválida. Use: {', '.join(valid_transitions)}"
            }
        
        try:
            # Ejecutar la transición
            sonar.issues.issue_do_transition(
                issue=issue_key,
                transition=transition_lower
            )
            
            return {
                "success": True,
                "message": f"Issue '{issue_key}' actualizado con transición '{transition_lower}'",
                "issue_key": issue_key,
                "transition": transition_lower
            }
        except Exception as e:
            return {
                "success": False,
                "error": f"Error al cambiar estado: {str(e)}"
            }
    
    @mcp.tool()
    def bulk_resolve_issues(issue_keys: list, comment: str = "") -> dict:
        """
        Resuelve múltiples issues a la vez.
        
        Acepta una lista de issue keys y opcionalmente un comentario.
        """
        if not issue_keys or len(issue_keys) == 0:
            return {
                "success": False,
                "error": "Debe proporcionar al menos un issue key"
            }
        
        results = {
            "success": True,
            "resolved": [],
            "failed": []
        }
        
        for issue_key in issue_keys:
            try:
                # Resolver el issue
                sonar.issues.issue_do_transition(
                    issue=issue_key,
                    transition="resolve"
                )
                
                # Añadir comentario si se proporcionó
                if comment and comment.strip():
                    try:
                        sonar.add_comment_to_issue(
                            issue=issue_key,
                            text=comment
                        )
                    except (ValueError, KeyError):
                        pass  # No fallar si el comentario no se pudo añadir
                
                results["resolved"].append(issue_key)
            except Exception as e:
                results["failed"].append({
                    "issue_key": issue_key,
                    "error": str(e)
                })
        
        results["total_resolved"] = len(results["resolved"])
        results["total_failed"] = len(results["failed"])
        
        if results["total_failed"] > 0:
            results["success"] = False
        
        return results


def register_issue_tools(mcp: FastMCP):
    """Registra las herramientas relacionadas con issues"""
    _register_issue_listing_tools(mcp)
    _register_issue_management_tools(mcp)
