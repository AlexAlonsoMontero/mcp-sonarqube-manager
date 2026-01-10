from config import sonar

PROJECTS_CACHE = []

def load_projects_cache():
    """Carga los proyectos en caché al iniciar"""
    global PROJECTS_CACHE
    try:
        projects = sonar.projects.search_projects()
        if isinstance(projects, dict) and 'components' in projects:
            projects = projects['components']
        elif not projects:
            projects = []
        
        PROJECTS_CACHE = [
            {"name": p['name'], "key": p['key']}
            for p in projects
        ]
        print(f"✅ {len(PROJECTS_CACHE)} proyectos cargados en caché")
    except Exception as e:
        print(f"⚠️ Error cargando proyectos: {e}")
        PROJECTS_CACHE = []

def get_project_key_by_name(name: str) -> str | None:
    """Busca una key por nombre en el caché"""
    if not name:
        return None
    for p in PROJECTS_CACHE:
        if p['name'].lower() == name.lower():
            return p['key']
    return None
