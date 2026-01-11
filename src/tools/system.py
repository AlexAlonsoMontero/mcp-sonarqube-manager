from fastmcp import FastMCP

from config import sonar


def _is_language_plugin(plugin_name: str) -> bool:
    """Determina si un plugin es un analizador de lenguaje"""
    language_keywords = [
        'java', 'python', 'javascript', 'typescript', 'go', 'php',
        'c++', 'c#', 'kotlin', 'ruby', 'swift'
    ]
    return any(lang in plugin_name.lower() for lang in language_keywords)


def _get_server_info() -> dict:
    """Helper para obtener información básica del servidor"""
    try:
        version = sonar.server.get_server_version()
        return {"success": True, "version": version}
    except Exception as e:
        return {"success": False, "error": str(e)}


def register_system_tools(mcp: FastMCP):
    """Registra las herramientas relacionadas con el sistema"""
    
    @mcp.tool()
    def get_sonarqube_version() -> str:
        """Obtiene la versión de SonarQube"""
        server_info = _get_server_info()
        if server_info["success"]:
            return f"Conectado a SonarQube versión: {server_info['version']}"
        else:
            return f"❌ Error de conexión: {server_info['error']}"
    
    @mcp.tool()
    def get_sonarqube_health_status() -> dict:
        """
        Obtiene el estado de salud del servidor SonarQube.
        
        Verifica que el sistema esté funcionando correctamente.
        """
        server_info = _get_server_info()
        
        if not server_info["success"]:
            return {
                "success": False,
                "status": "RED",
                "healthy": False,
                "error": f"Error al verificar salud del sistema: {server_info['error']}"
            }
        
        try:
            # Intentar obtener estado del sistema (si está disponible)
            try:
                system_health = sonar.system.get_system_health()
                health_status = system_health.get('health', 'UNKNOWN')
                causes = system_health.get('causes', [])
            except Exception:
                # Si no está disponible el endpoint, asumimos que está OK si responde
                health_status = 'GREEN'
                causes = []
            
            return {
                "success": True,
                "status": health_status,
                "version": server_info["version"],
                "healthy": health_status in ['GREEN', 'YELLOW'],
                "causes": causes
            }
        except Exception as e:
            return {
                "success": False,
                "status": "RED",
                "healthy": False,
                "error": f"Error al verificar salud del sistema: {str(e)}"
            }
    
    @mcp.tool()
    def list_sonarqube_plugins() -> dict:
        """
        Lista los plugins instalados en SonarQube.
        
        Muestra qué analizadores de lenguajes están disponibles.
        """
        try:
            # Usar el método extendido del cliente SonarQube
            result = sonar.plugins.get_plugins_installed()
            
            # Verificar si hay error en la respuesta
            if isinstance(result, dict) and 'errors' in result:
                return {
                    "success": False,
                    "error": f"Error del servidor: {result['errors']}"
                }
            
            if not result or 'plugins' not in result:
                return {
                    "success": False,
                    "error": "No se pudieron obtener los plugins"
                }
            
            plugins_list = []
            for plugin in result['plugins']:
                plugins_list.append({
                    "key": plugin.get('key', 'N/A'),
                    "name": plugin.get('name', 'N/A'),
                    "version": plugin.get('version', 'N/A'),
                    "description": plugin.get('description', 'N/A'),
                    "license": plugin.get('license', 'N/A')
                })
            
            # Agrupar por categoría (lenguajes vs otros)
            language_plugins = [
                p for p in plugins_list if _is_language_plugin(p['name'])
            ]
            other_plugins = [p for p in plugins_list if p not in language_plugins]
            
            return {
                "success": True,
                "total_plugins": len(plugins_list),
                "language_analyzers": language_plugins,
                "other_plugins": other_plugins,
                "total_language_analyzers": len(language_plugins),
                "total_other_plugins": len(other_plugins)
            }
        except Exception as e:
            return {
                "success": False,
                "error": f"Error al listar plugins: {str(e)}"
            }
