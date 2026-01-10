import os

from dotenv import load_dotenv
from sonarqube import SonarQubeClient

load_dotenv()


class HotspotsAPI:
    """API para acceder a Security Hotspots de SonarQube"""
    
    def __init__(self, client):
        self.client = client
        self.base_url = client.base_url
        self.session = client.session
    
    def search_hotspots(self, projectKey=None, hotspots=None, status=None, resolution=None,
                       onlyMine=False, assignee=None, sinceLeakPeriod=False, p=1, ps=100):
        """
        Busca Security Hotspots en un proyecto.
        
        :param projectKey: Clave del proyecto
        :param hotspots: Lista de keys de hotspots específicos
        :param status: Estado del hotspot (TO_REVIEW, REVIEWED, etc.)
        :param resolution: Resolución (FIXED, SAFE, etc.)
        :param onlyMine: Solo hotspots asignados al usuario actual
        :param assignee: Login del usuario asignado
        :param sinceLeakPeriod: Solo desde el período de leak
        :param p: Número de página
        :param ps: Tamaño de página
        """
        params = {
            'p': p,
            'ps': ps,
            'onlyMine': 'true' if onlyMine else 'false',
            'sinceLeakPeriod': 'true' if sinceLeakPeriod else 'false'
        }
        
        if projectKey:
            params['projectKey'] = projectKey
        if hotspots:
            if isinstance(hotspots, list):
                params['hotspots'] = ','.join(hotspots)
            else:
                params['hotspots'] = hotspots
        if status:
            params['status'] = status
        if resolution:
            params['resolution'] = resolution
        if assignee:
            params['assignee'] = assignee
        
        url = f"{self.base_url}/api/hotspots/search"
        return self.session.get(url, params=params).json()


class ExtendedSonarQubeClient(SonarQubeClient):
    """Extensión del cliente SonarQube con soporte para Hotspots"""
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.hotspots = HotspotsAPI(self)


sonar = ExtendedSonarQubeClient(
    token=os.getenv("SONARQUBE_TOKEN"),
    sonarqube_url=os.getenv("SONARQUBE_SERVER_URL"),
)
