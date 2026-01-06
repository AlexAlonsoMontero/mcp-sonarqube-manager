import os

from dotenv import load_dotenv
from fastmcp import FastMCP
from sonarqube import SonarQubeClient

load_dotenv()
mcp = FastMCP("SonarQube-Manager")
sonar = SonarQubeClient(
    token=os.getenv("SONARQUBE_TOKEN"),
    sonarqube_url=os.getenv("SONARQUBE_SERVER_URL"),
)

@mcp.tool()
def list_sonarqube_projects() -> dict:
    try:
        projects = sonar.projects.search_projects()
        if isinstance(projects, dict) and 'components' in projects:
            projects = projects['components']

        output = []
        for p in projects:
            output.append({
                "name": p['name'],
                "key": p['key']
            })

        return {
            "projects": output,
            "total": len(output)
        }
    except Exception:
        return {
            "projects": [],
            "total": 0
        }



@mcp.tool()
def get_sonnarqube_version() -> str:
    try:
      # Cambiamos a sonar.system.get_version() que es el estándar actual
        version = sonar.server.get_server_version()
        
        return (f"Conectado a SonarQube versión: {version}")
    except Exception as e:
        return (f"❌ Error de conexión: {e}")
    

#--- INICIO DEL SERVIDOR MCP ---#

if __name__ == "__main__":
    # Prueba de conexión rápida al arrancar
    try:
        sonar.system.get_version() 
        print("🚀 Servidor MCP SonarQube iniciado y conectado.")
    except:
        print("⚠️ Servidor iniciado, pero no se pudo verificar la conexión con SonarQube.")
    
    mcp.run()