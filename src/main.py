from fastmcp import FastMCP

from cache import load_projects_cache
from config import sonar
from tools.issues import register_issue_tools
from tools.projects import register_project_tools
from tools.system import register_system_tools

mcp = FastMCP("SonarQube-Manager")

# Registrar todas las herramientas
register_project_tools(mcp)
register_issue_tools(mcp)
register_system_tools(mcp)

if __name__ == "__main__":
    try:
        version = sonar.server.get_server_version()
        print(f"🚀 Servidor MCP SonarQube iniciado. Versión: {version}")
        load_projects_cache()
    except Exception as e:
        print(f"⚠️ Servidor iniciado, pero no se pudo verificar la conexión: {e}")
    
    mcp.run()