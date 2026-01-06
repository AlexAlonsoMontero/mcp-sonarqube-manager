from fastmcp import FastMCP

from cache import PROJECTS_CACHE, load_projects_cache


def register_project_tools(mcp: FastMCP):
    """Registra las herramientas relacionadas con proyectos"""
    
    @mcp.tool()
    def list_sonarqube_projects() -> dict:
        """Lista todos los proyectos de SonarQube"""
        return {
            "projects": PROJECTS_CACHE,
            "total": len(PROJECTS_CACHE)
        }

    @mcp.tool()
    def update_projects_cache() -> str:
        """Actualiza el caché de proyectos"""
        try:
            load_projects_cache()
            return f"✅ Caché de proyectos actualizada. Total: {len(PROJECTS_CACHE)}"
        except Exception as e:
            return f"❌ Error actualizando caché: {e}"
