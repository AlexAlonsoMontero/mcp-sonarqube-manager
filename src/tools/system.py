from fastmcp import FastMCP

from config import sonar


def register_system_tools(mcp: FastMCP):
    """Registra las herramientas relacionadas con el sistema"""
    
    @mcp.tool()
    def get_sonarqube_version() -> str:
        """Obtiene la versión de SonarQube"""
        try:
            version = sonar.server.get_server_version()
            return f"Conectado a SonarQube versión: {version}"
        except Exception as e:
            return f"❌ Error de conexión: {e}"
