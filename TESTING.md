# Comprehensive Testing Guide

## Running Tests

### Install Test Dependencies

```bash
pip install pytest pytest-cov pytest-mock
```

### Run All Tests

```bash
pytest
```

### Run with Coverage Report

```bash
pytest --cov=src --cov-report=html --cov-report=term-missing
```

### Run Specific Test File

```bash
pytest tests/test_projects.py
```

### Run Specific Test Class

```bash
pytest tests/test_projects.py::TestProjectTools
```

### Run Specific Test Function

```bash
pytest tests/test_projects.py::TestProjectTools::test_list_sonarqube_projects_empty
```

### Run Only Fast Tests (exclude slow)

```bash
pytest -m "not slow"
```

### Run with Verbose Output

```bash
pytest -vv
```

### Run and Stop on First Failure

```bash
pytest -x
```

## Test Structure

```
tests/
├── __init__.py              # Makes tests a package
├── conftest.py              # Shared fixtures and configuration
├── test_projects.py         # Tests for project tools
├── test_issues.py           # Tests for issue tools
├── test_system_and_rules.py # Tests for system and rules tools
└── test_branches.py         # Tests for branch tools
```

## Test Coverage

Current test coverage includes:

### Project Tools (11 tools tested)
- ✅ `list_sonarqube_projects` - empty and with data
- ✅ `update_projects_cache` - success and error cases
- ✅ `get_project_quality_metrics` - success and not found
- ✅ `get_project_quality_gate_status` - success case
- ⚠️ Other project tools require live SonarQube server

### Issue Tools (9 tools)
- ✅ `list_sonarqube_issues_by_severity` - multiple severity levels
- ✅ `list_sonarqube_issues_by_type` - BUG type
- ✅ `get_sonarqube_issue_details` - single issue details
- ✅ `search_issues_by_file` - file-specific issues
- ✅ `get_sonarqube_issues_statistics` - statistics aggregation
- ✅ `add_comment_to_issue` - comment functionality
- ⚠️ Other issue tools require live SonarQube server

### System Tools (6 tools)
- ✅ `get_sonarqube_version` - server version
- ✅ `get_sonarqube_health_status` - health status
- ✅ `list_sonarqube_plugins` - plugin listing
- ⚠️ Other system tools require live SonarQube server

### Rule Tools (6 tools)
- ✅ `search_rules_by_language` - language filtering
- ✅ `get_rule_details` - rule details retrieval
- ⚠️ Other rule tools require live SonarQube server

### Branch Tools (3 tools)
- ✅ `list_project_branches` - branch listing and not found
- ✅ `get_branch_metrics` - branch metrics
- ✅ `compare_branches` - branch comparison

## Key Testing Patterns

### 1. Mocking External Dependencies

All tests use `unittest.mock` to avoid requiring a live SonarQube server:

```python
from unittest.mock import patch, MagicMock

with patch('config.sonar') as mock_sonar:
    mock_sonar.projects.search_projects.return_value = sample_data
    # ... test code
```

### 2. Testing Error Cases

```python
with patch('cache.get_project_key_by_name', return_value=None):
    result = tool("NonExistent")
    assert result["success"] is False
```

### 3. Using Fixtures for Test Data

```python
@pytest.fixture
def sample_metrics():
    return {
        "component": {
            "measures": [...]
        }
    }

def test_with_fixture(sample_metrics):
    # Use sample_metrics
```

## Integration Testing (requires live SonarQube)

To run integration tests against a real SonarQube instance:

```bash
# Set up environment
export SONARQUBE_HOST="http://localhost:9000"
export SONARQUBE_TOKEN="your-token"

# Run integration tests
pytest -m integration
```

## Continuous Integration

Add to your CI/CD pipeline (e.g., GitHub Actions):

```yaml
name: Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - uses: actions/setup-python@v2
        with:
          python-version: '3.10'
      - run: pip install -r requirements.txt
      - run: pip install pytest pytest-cov
      - run: pytest --cov=src
```

## Troubleshooting

### Import Errors

If you get import errors, make sure:
1. The `src` directory is in `PYTHONPATH`
2. `__init__.py` exists in test directories
3. You're running pytest from the project root

### Missing Fixtures

Common fixtures provided in `conftest.py`:
- `mock_sonar` - Mocked SonarQube client
- `sample_project` - Sample project data
- `sample_metrics` - Sample metrics response
- `sample_issues` - Sample issues response
- `sample_quality_gate` - Sample quality gate status

### Module Not Found

If modules aren't found:

```bash
# Verify Python path
python -c "import sys; print('\n'.join(sys.path))"

# Run with explicit path
PYTHONPATH=/path/to/src pytest
```

## Best Practices

1. **Test Isolation** - Each test should be independent
2. **Clear Names** - Test names should describe what they test
3. **Arrange-Act-Assert** - Structure tests clearly
4. **Mock External Calls** - Don't rely on external services
5. **Test Edge Cases** - Include error conditions and boundary cases
6. **Keep Tests Fast** - Use mocks to avoid slow operations
7. **Document Complex Tests** - Add comments for complex logic

## Adding New Tests

When adding new tools or features:

1. Create test file: `tests/test_<feature>.py`
2. Define test class: `class Test<Feature>Tools`
3. Add test methods: `def test_<functionality>`
4. Use fixtures from `conftest.py`
5. Mock external dependencies
6. Test both success and error paths

Example template:

```python
"""Tests for new feature"""
import pytest
from unittest.mock import patch, MagicMock


class TestNewFeature:
    """Test suite for new feature"""

    def test_success_case(self):
        """Test successful operation"""
        with patch('config.sonar') as mock_sonar:
            mock_sonar.method.return_value = sample_data
            # ... test implementation

    def test_error_case(self):
        """Test error handling"""
        with patch('config.sonar', side_effect=Exception("Error")):
            # ... test implementation
```

## Performance

For large test suites, use parallel execution:

```bash
pip install pytest-xdist
pytest -n auto  # Uses all CPU cores
```

## Reporting

Generate HTML test reports:

```bash
pip install pytest-html
pytest --html=report.html --self-contained-html
```

Open `report.html` in a browser to view results.
