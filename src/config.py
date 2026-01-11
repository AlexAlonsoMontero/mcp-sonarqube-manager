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
    
    def search_hotspots(self, project_key=None, hotspots=None, status=None, resolution=None,
                       only_mine=False, assignee=None, since_leak_period=False, p=1, ps=100):
        """
        Busca Security Hotspots en un proyecto.
        
        :param project_key: Clave del proyecto
        :param hotspots: Lista de keys de hotspots específicos
        :param status: Estado del hotspot (TO_REVIEW, REVIEWED, etc.)
        :param resolution: Resolución (FIXED, SAFE, etc.)
        :param only_mine: Solo hotspots asignados al usuario actual
        :param assignee: Login del usuario asignado
        :param since_leak_period: Solo desde el período de leak
        :param p: Número de página
        :param ps: Tamaño de página
        """
        params = {
            'p': p,
            'ps': ps,
            'onlyMine': 'true' if only_mine else 'false',
            'sinceLeakPeriod': 'true' if since_leak_period else 'false'
        }
        
        if project_key:
            params['projectKey'] = project_key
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


class PluginsAPI:
    """API para acceder a plugins de SonarQube"""
    
    def __init__(self, client):
        self.client = client
        self.base_url = client.base_url
        self.session = client.session
    
    def get_plugins_installed(self):
        """
        Obtiene la lista de plugins instalados en SonarQube.
        
        :return: Diccionario con información de los plugins
        """
        url = f"{self.base_url}/api/plugins/installed"
        return self.session.get(url).json()


class ExtendedSonarQubeClient(SonarQubeClient):
    """Extensión del cliente SonarQube con soporte para Hotspots, Plugins y operaciones de escritura en issues"""
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.hotspots = HotspotsAPI(self)
        self.plugins = PluginsAPI(self)
    
    def add_comment_to_issue(self, issue, text):
        """
        Añade un comentario a un issue.
        
        :param issue: Clave del issue
        :param text: Texto del comentario
        :return: Respuesta del servidor
        """
        url = f"{self.base_url}/api/issues/add_comment"
        data = {
            'issue': issue,
            'text': text
        }
        
        response = self.session.post(url, data=data)
        return response.json()
    
    def delete_comment_from_issue(self, comment):
        """
        Elimina un comentario de un issue.
        
        :param comment: Clave del comentario
        :return: Respuesta del servidor
        """
        url = f"{self.base_url}/api/issues/delete_comment"
        data = {
            'comment': comment
        }
        
        response = self.session.post(url, data=data)
        return response.json()
    
    def edit_issue_comment(self, comment, text):
        """
        Edita un comentario existente.
        
        :param comment: Clave del comentario
        :param text: Nuevo texto del comentario
        :return: Respuesta del servidor
        """
        url = f"{self.base_url}/api/issues/edit_comment"
        data = {
            'comment': comment,
            'text': text
        }
        
        response = self.session.post(url, data=data)
        return response.json()
    
    def assign_issue(self, issue, assignee):
        """
        Asigna un issue a un usuario.
        
        :param issue: Clave del issue
        :param assignee: Login del usuario a asignar (o vacío para desasignar)
        :return: Respuesta del servidor
        """
        url = f"{self.base_url}/api/issues/assign"
        data = {
            'issue': issue,
            'assignee': assignee
        }
        
        response = self.session.post(url, data=data)
        return response.json()
    
    def get_rule(self, key):
        """
        Obtiene los detalles de una regla específica.
        
        :param key: Clave de la regla (ej: java:S1234)
        :return: Diccionario con detalles de la regla
        """
        url = f"{self.base_url}/api/rules/show"
        params = {
            'key': key
        }
        
        response = self.session.get(url, params=params)
        return response.json()
    
    def get_project_qualitygates_status(self, project_key):
        """
        Obtiene el estado del Quality Gate de un proyecto.
        
        :param project_key: Clave del proyecto
        :return: Diccionario con estado del Quality Gate
        """
        url = f"{self.base_url}/api/qualitygates/project_status"
        params = {
            'projectKey': project_key
        }
        
        response = self.session.get(url, params=params)
        return response.json()


sonar = ExtendedSonarQubeClient(
    token=os.getenv("SONARQUBE_TOKEN"),
    sonarqube_url=os.getenv("SONARQUBE_SERVER_URL"),
)
