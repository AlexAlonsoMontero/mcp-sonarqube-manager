from fastmcp import FastMCP

from cache import load_projects_cache
from config import sonar
from tools.branches import register_branch_tools
from tools.issues import register_issue_tools
from tools.projects import register_project_tools
from tools.rules import register_rule_tools
from tools.system import register_system_tools

mcp = FastMCP("SonarQube-Manager")

# Registrar todas las herramientas
register_project_tools(mcp)
register_issue_tools(mcp)
register_system_tools(mcp)
register_rule_tools(mcp)
register_branch_tools(mcp)

# Cargar el caché de proyectos al inicializar el MCP
# Esto debe estar FUERA de if __name__ para que funcione con fastmcp dev/inspector
try:
    version = sonar.server.get_server_version()
    print(f"🚀 Servidor MCP SonarQube iniciado. Versión: {version}")
except Exception as e:
    print(f"⚠️ No se pudo verificar la conexión al servidor SonarQube: {e}")

try:
    load_projects_cache()
except Exception as e:
    print(f"⚠️ Error cargando caché de proyectos: {e}")

if __name__ == "__main__":
    mcp.run()