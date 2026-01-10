"""Pytest configuration and shared fixtures"""
import os
import sys
from unittest.mock import MagicMock

import pytest

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))


@pytest.fixture
def mock_sonar():
    """Create a mock SonarQube client"""
    mock = MagicMock()
    mock.server = MagicMock()
    mock.server.get_server_version.return_value = "9.9.0"
    mock.projects = MagicMock()
    mock.measures = MagicMock()
    mock.issues = MagicMock()
    mock.rules = MagicMock()
    return mock


@pytest.fixture
def sample_project():
    """Sample project data"""
    return {
        "key": "test-project",
        "name": "Test Project",
        "visibility": "public"
    }


@pytest.fixture
def sample_metrics():
    """Sample metrics response"""
    return {
        "component": {
            "key": "test-project",
            "name": "Test Project",
            "measures": [
                {"metric": "ncloc", "value": "1000"},
                {"metric": "coverage", "value": "85.5"},
                {"metric": "bugs", "value": "5"},
                {"metric": "vulnerabilities", "value": "2"},
                {"metric": "code_smells", "value": "15"},
                {"metric": "sqale_index", "value": "240"},
                {"metric": "sqale_rating", "value": "A"},
                {"metric": "reliability_rating", "value": "A"},
                {"metric": "security_rating", "value": "A"},
                {"metric": "duplicated_lines_density", "value": "3.2"},
                {"metric": "complexity", "value": "42"}
            ]
        }
    }


@pytest.fixture
def sample_issues():
    """Sample issues response"""
    return {
        "issues": [
            {
                "key": "AVm3-lx",
                "type": "BUG",
                "severity": "MAJOR",
                "status": "OPEN",
                "rule": "java:S0001",
                "message": "Test bug issue",
                "component": "test-project:src/Main.java",
                "line": 42
            },
            {
                "key": "AVm4-lx",
                "type": "CODE_SMELL",
                "severity": "MINOR",
                "status": "OPEN",
                "rule": "java:S0002",
                "message": "Test code smell",
                "component": "test-project:src/Utils.java",
                "line": 15
            }
        ],
        "total": 2
    }


@pytest.fixture
def sample_quality_gate():
    """Sample quality gate status"""
    return {
        "projectKey": "test-project",
        "qualityGateStatus": "OK",
        "conditions": [
            {
                "metric": "new_coverage",
                "status": "OK",
                "value": "85"
            }
        ]
    }
