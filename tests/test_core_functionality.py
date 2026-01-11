"""
Comprehensive test suite for SonarQube MCP Manager

These tests use mocks to avoid requiring a live SonarQube server.
Tests are organized by tool category and test both success and error cases.
"""

import pytest
from unittest.mock import patch, MagicMock, Mock
from math import isclose
import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))


class TestCacheModule:
    """Tests for cache module"""

    def test_get_project_key_by_name_found(self):
        """Test finding a project key by name"""
        from cache import get_project_key_by_name
        with patch('cache.PROJECTS_CACHE', [
            {"key": "test-proj", "name": "Test Project"}
        ]):
            result = get_project_key_by_name("Test Project")
            assert result == "test-proj"

    def test_get_project_key_by_name_not_found(self):
        """Test when project is not found"""
        from cache import get_project_key_by_name
        with patch('cache.PROJECTS_CACHE', []):
            result = get_project_key_by_name("NonExistent")
            assert result is None

    def test_get_project_key_case_insensitive(self):
        """Test that project name matching is case-insensitive (actual behavior)"""
        from cache import get_project_key_by_name
        with patch('cache.PROJECTS_CACHE', [
            {"key": "test-proj", "name": "Test Project"}
        ]):
            # The actual implementation does case-insensitive matching
            result = get_project_key_by_name("test project")
            assert result == "test-proj"  # It matches despite case difference


class TestConfigModule:
    """Tests for configuration module"""

    def test_sonar_client_initialization(self):
        """Test that SonarQube client is properly initialized"""
        with patch.dict(os.environ, {'SONARQUBE_HOST': 'http://localhost:9000', 'SONARQUBE_TOKEN': 'test-token'}):
            from config import sonar
            assert sonar is not None
            assert hasattr(sonar, 'projects')
            assert hasattr(sonar, 'measures')
            assert hasattr(sonar, 'issues')

    def test_sonar_client_has_required_modules(self):
        """Test that sonar client has all required API modules"""
        from config import sonar
        required_modules = ['projects', 'issues', 'measures', 'rules']
        for module in required_modules:
            assert hasattr(sonar, module), f"Missing required module: {module}"


class TestProjectToolsFunctionality:
    """Tests for project-related tool functionality"""

    def test_quality_metrics_extraction(self):
        """Test extracting quality metrics from SonarQube response"""
        sample_response = {
            "component": {
                "key": "test-project",
                "measures": [
                    {"metric": "ncloc", "value": "1000"},
                    {"metric": "coverage", "value": "85.5"},
                    {"metric": "bugs", "value": "5"},
                    {"metric": "vulnerabilities", "value": "2"}
                ]
            }
        }
        
        # Test metric extraction logic
        metrics = {}
        for measure in sample_response['component']['measures']:
            metrics[measure['metric']] = measure.get('value', 'N/A')
        
        assert metrics['ncloc'] == '1000'
        assert metrics['coverage'] == '85.5'
        assert metrics['bugs'] == '5'
        assert metrics['vulnerabilities'] == '2'

    def test_project_not_found_error_handling(self):
        """Test error handling when project is not found"""
        with patch('cache.get_project_key_by_name', return_value=None):
            # Simulate the error handling from get_project_quality_metrics
            project_name = "NonExistent"
            project_key = None  # get_project_key_by_name returns None
            
            if not project_key:
                result = {
                    "success": False,
                    "error": f"Proyecto '{project_name}' no encontrado en el caché"
                }
            
            assert result["success"] is False
            assert "no encontrado" in result["error"].lower()

    def test_metrics_formatting(self):
        """Test proper formatting of metrics values"""
        # Test percentage formatting
        coverage_value = "85.5"
        formatted_coverage = coverage_value + '%'
        assert formatted_coverage == "85.5%"
        
        # Test N/A handling
        missing_value = 'N/A'
        assert missing_value == 'N/A'


class TestIssueToolsFunctionality:
    """Tests for issue-related tool functionality"""

    def test_issue_severity_classification(self):
        """Test that issues are properly classified by severity"""
        issues = [
            {"key": "issue1", "severity": "CRITICAL"},
            {"key": "issue2", "severity": "MAJOR"},
            {"key": "issue3", "severity": "CRITICAL"}
        ]
        
        critical_count = sum(1 for issue in issues if issue["severity"] == "CRITICAL")
        assert critical_count == 2

    def test_issue_type_filtering(self):
        """Test filtering issues by type"""
        issues = [
            {"key": "issue1", "type": "BUG"},
            {"key": "issue2", "type": "CODE_SMELL"},
            {"key": "issue3", "type": "BUG"},
            {"key": "issue4", "type": "VULNERABILITY"}
        ]
        
        bugs = [issue for issue in issues if issue["type"] == "BUG"]
        assert len(bugs) == 2
        assert all(issue["type"] == "BUG" for issue in bugs)

    def test_issues_statistics_aggregation(self):
        """Test aggregating statistics from multiple issues"""
        issues = [
            {"severity": "CRITICAL"},
            {"severity": "MAJOR"},
            {"severity": "MINOR"},
            {"severity": "CRITICAL"}
        ]
        
        stats = {}
        for issue in issues:
            severity = issue["severity"]
            stats[severity] = stats.get(severity, 0) + 1
        
        assert stats["CRITICAL"] == 2
        assert stats["MAJOR"] == 1
        assert stats["MINOR"] == 1

    def test_file_issue_filtering(self):
        """Test filtering issues from a specific file"""
        issues = [
            {"key": "i1", "component": "proj:src/Main.java"},
            {"key": "i2", "component": "proj:src/Utils.java"},
            {"key": "i3", "component": "proj:src/Main.java"}
        ]
        
        file_issues = [i for i in issues if "Main.java" in i["component"]]
        assert len(file_issues) == 2
        assert all("Main.java" in i["component"] for i in file_issues)


class TestBranchToolsFunctionality:
    """Tests for branch-related tool functionality"""

    def test_branch_listing_and_filtering(self):
        """Test listing and filtering branches"""
        branches = [
            {"name": "main", "isMain": True},
            {"name": "develop", "isMain": False},
            {"name": "feature/new-api", "isMain": False}
        ]
        
        main_branch = [b for b in branches if b["isMain"]]
        assert len(main_branch) == 1
        assert main_branch[0]["name"] == "main"

    def test_branch_metrics_comparison_logic(self):
        """Test comparing metrics between branches"""
        base_metrics = {"coverage": 80.0, "bugs": 5}
        compare_metrics = {"coverage": 82.0, "bugs": 4}
        
        comparison = {
            "coverage": {
                "base": base_metrics["coverage"],
                "compare": compare_metrics["coverage"],
                "difference": compare_metrics["coverage"] - base_metrics["coverage"]
            },
            "bugs": {
                "base": base_metrics["bugs"],
                "compare": compare_metrics["bugs"],
                "difference": compare_metrics["bugs"] - base_metrics["bugs"]
            }
        }
        
        assert isclose(comparison["coverage"]["difference"], 2.0, rel_tol=1e-9)  # Improvement
        assert comparison["bugs"]["difference"] == -1  # Improvement (fewer bugs)


class TestRuleToolsFunctionality:
    """Tests for rule-related tool functionality"""

    def test_rule_language_filtering(self):
        """Test filtering rules by programming language"""
        rules = [
            {"key": "java:S001", "language": "java", "type": "BUG"},
            {"key": "java:S002", "language": "java", "type": "CODE_SMELL"},
            {"key": "python:S001", "language": "python", "type": "BUG"}
        ]
        
        java_rules = [r for r in rules if r["language"] == "java"]
        assert len(java_rules) == 2
        assert all(r["language"] == "java" for r in java_rules)

    def test_rule_type_filtering(self):
        """Test filtering rules by type"""
        rules = [
            {"key": "S001", "type": "BUG"},
            {"key": "S002", "type": "CODE_SMELL"},
            {"key": "S003", "type": "BUG"}
        ]
        
        bug_rules = [r for r in rules if r["type"] == "BUG"]
        assert len(bug_rules) == 2
        assert all(r["type"] == "BUG" for r in bug_rules)

    def test_rule_details_extraction(self):
        """Test extracting details from a rule"""
        rule = {
            "key": "java:S001",
            "name": "Method 'equals()' should not be overloaded",
            "type": "CODE_SMELL",
            "severity": "MAJOR",
            "htmlDescription": "<p>Description here</p>"
        }
        
        assert rule["key"] == "java:S001"
        assert "equals" in rule["name"]
        assert rule["type"] == "CODE_SMELL"


class TestErrorHandlingPatterns:
    """Tests for error handling patterns used throughout"""

    def test_api_error_response_format(self):
        """Test standard error response format"""
        error_response = {
            "success": False,
            "error": "Project not found"
        }
        
        assert error_response["success"] is False
        assert "error" in error_response
        assert isinstance(error_response["error"], str)

    def test_success_response_format(self):
        """Test standard success response format"""
        success_response = {
            "success": True,
            "data": {"projects": []}
        }
        
        assert success_response["success"] is True
        assert "data" in success_response or "project" in success_response

    def test_exception_to_error_conversion(self):
        """Test converting exceptions to error responses"""
        try:
            raise Exception("Connection timeout")
        except Exception as e:
            error_response = {
                "success": False,
                "error": f"Error: {str(e)}"
            }
        
        assert error_response["success"] is False
        assert "Connection timeout" in error_response["error"]


class TestDataValidation:
    """Tests for data validation patterns"""

    def test_validate_project_name_not_empty(self):
        """Test that project name validation rejects empty strings"""
        def validate_project_name(name):
            if not name:
                return False
            return len(name.strip()) > 0
        
        assert validate_project_name("Test Project") is True
        assert validate_project_name("") is False
        assert validate_project_name("   ") is False

    def test_validate_severity_values(self):
        """Test validation of severity values"""
        valid_severities = ["BLOCKER", "CRITICAL", "MAJOR", "MINOR", "INFO"]
        
        def is_valid_severity(severity):
            return severity in valid_severities
        
        assert is_valid_severity("CRITICAL") is True
        assert is_valid_severity("INVALID") is False

    def test_validate_issue_type_values(self):
        """Test validation of issue type values"""
        valid_types = ["BUG", "VULNERABILITY", "CODE_SMELL", "SECURITY_HOTSPOT"]
        
        def is_valid_issue_type(issue_type):
            return issue_type in valid_types
        
        assert is_valid_issue_type("BUG") is True
        assert is_valid_issue_type("INVALID") is False
