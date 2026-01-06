import os

from dotenv import load_dotenv
from sonarqube import SonarQubeClient

load_dotenv()

sonar = SonarQubeClient(
    token=os.getenv("SONARQUBE_TOKEN"),
    sonarqube_url=os.getenv("SONARQUBE_SERVER_URL"),
)
