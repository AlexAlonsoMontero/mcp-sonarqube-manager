# API Reference - SonarQube MCP Manager

Complete reference documentation for all 31 available tools in the SonarQube MCP Manager.

## Table of Contents

- [Project Management](#project-management) (11 tools)
- [Issue Management](#issue-management) (9 tools)
- [Security & Hotspots](#security--hotspots) (2 tools)
- [Branch Management](#branch-management) (3 tools)
- [Rules & System](#rules--system) (6 tools)

---

## Project Management

### 1. list_sonarqube_projects

Lists all projects available in the SonarQube instance.

**Parameters:** None

**Returns:**
```json
{
  "projects": [
    {
      "key": "project-key",
      "name": "Project Name",
      "visibility": "public"
    }
  ],
  "total": 1
}
```

**Example:**
```
List all SonarQube projects
```

**Error Handling:** Returns empty list if no projects exist.

---

### 2. update_projects_cache

Forces an update of the cached projects list from the SonarQube server.

**Parameters:** None

**Returns:**
```json
{
  "message": "✅ Caché de proyectos actualizada. Total: 5"
}
```

**Example:**
```
Update the projects cache from SonarQube
```

**Use Cases:**
- After creating new projects in SonarQube
- To refresh stale project list
- Before running analysis on a new project

---

### 3. get_project_quality_metrics

Retrieves comprehensive quality metrics for a specific project.

**Parameters:**
- `project_name` (string, required): Name of the project

**Returns:**
```json
{
  "success": true,
  "project": "MyProject",
  "metrics": {
    "lines_of_code": "1000",
    "coverage": "85.5%",
    "bugs": "5",
    "vulnerabilities": "2",
    "code_smells": "15",
    "technical_debt_minutes": "240",
    "maintainability_rating": "A",
    "reliability_rating": "A",
    "security_rating": "A",
    "duplicated_lines_density": "3.2%",
    "complexity": "42"
  }
}
```

**Error Handling:**
```json
{
  "success": false,
  "error": "Project 'NonExistent' no encontrado en el caché"
}
```

**Metrics Explained:**
- **lines_of_code**: Total non-comment lines of code
- **coverage**: Percentage of code covered by tests
- **bugs**: Number of confirmed bugs
- **vulnerabilities**: Number of security vulnerabilities
- **code_smells**: Code quality issues
- **technical_debt_minutes**: Estimated time to fix all issues
- **ratings**: A-E scale (A is best)
- **duplicated_lines_density**: Percentage of duplicated code
- **complexity**: Cyclomatic complexity

---

### 4. get_project_quality_gate_status

Checks if a project passes its quality gate criteria.

**Parameters:**
- `project_name` (string, required): Name of the project

**Returns:**
```json
{
  "success": true,
  "status": "OK",
  "conditions": [
    {
      "metric": "new_coverage",
      "status": "OK",
      "value": "85"
    }
  ]
}
```

**Status Values:** `OK`, `WARN`, `ERROR`

---

### 5. get_project_details

Gets complete project information including metadata.

**Parameters:**
- `project_name` (string, required): Name of the project

**Returns:**
```json
{
  "success": true,
  "project": {
    "key": "project-key",
    "name": "Project Name",
    "visibility": "public",
    "lastAnalysisDate": "2024-01-10T15:30:00+0000",
    "mainBranch": "main",
    "tags": ["java", "important"]
  }
}
```

---

### 6. get_project_analysis_history

Retrieves the history of analyses performed on a project.

**Parameters:**
- `project_name` (string, required): Name of the project
- `page_size` (integer, optional): Number of analyses to retrieve (default: 10)

**Returns:**
```json
{
  "success": true,
  "project": "MyProject",
  "analyses": [
    {
      "key": "AW123456",
      "date": "2024-01-10T15:30:00+0000",
      "events": [
        {
          "key": "event-key",
          "category": "VERSION",
          "name": "v1.0.0"
        }
      ]
    }
  ],
  "total": 1
}
```

---

### 7. get_project_duplication_metrics

Gets code duplication statistics for a project.

**Parameters:**
- `project_name` (string, required): Name of the project

**Returns:**
```json
{
  "success": true,
  "project": "MyProject",
  "duplication": {
    "density": "3.2%",
    "blocks": "5",
    "lines": "320"
  }
}
```

---

### 8. get_project_complexity_metrics

Retrieves complexity metrics (cyclomatic and cognitive).

**Parameters:**
- `project_name` (string, required): Name of the project

**Returns:**
```json
{
  "success": true,
  "project": "MyProject",
  "complexity": {
    "cyclomatic": "42",
    "cognitive": "28"
  }
}
```

**Complexity Types:**
- **Cyclomatic**: Complexity based on code paths
- **Cognitive**: Difficulty to understand the code

---

### 9. get_project_summary_report

Generates a complete summary report of project quality.

**Parameters:**
- `project_name` (string, required): Name of the project

**Returns:**
```json
{
  "success": true,
  "project": "MyProject",
  "summary": {
    "status": "OK",
    "metrics": {...},
    "quality_gate": "OK",
    "issues": {
      "total": 20,
      "bugs": 5,
      "vulnerabilities": 2,
      "code_smells": 13
    },
    "duplication": {...}
  }
}
```

---

### 10. compare_project_metrics_with_previous

Compares current metrics with the previous analysis.

**Parameters:**
- `project_name` (string, required): Name of the project

**Returns:**
```json
{
  "success": true,
  "project": "MyProject",
  "comparison": {
    "coverage": {
      "previous": "80.0%",
      "current": "85.5%",
      "trend": "UP"
    },
    "bugs": {
      "previous": "7",
      "current": "5",
      "trend": "DOWN"
    }
  }
}
```

**Trend Values:** `UP`, `DOWN`, `STABLE`

---

### 11. search_projects_by_name

Searches for projects matching a name pattern.

**Parameters:**
- `search_term` (string, required): Text to search in project names

**Returns:**
```json
{
  "success": true,
  "search_term": "api",
  "projects": [
    {"key": "api-project", "name": "API Project"}
  ],
  "total": 1
}
```

---

## Issue Management

### 12. list_sonarqube_issues_by_severity

Lists issues filtered by severity level.

**Parameters:**
- `project_name` (string, required): Name of the project
- `severity` (string, optional): Severity level (BLOCKER, CRITICAL, MAJOR, MINOR, INFO)

**Returns:**
```json
{
  "success": true,
  "project": "MyProject",
  "severity": "CRITICAL",
  "issues": [
    {
      "key": "AVm3-lx",
      "type": "VULNERABILITY",
      "severity": "CRITICAL",
      "message": "SQL Injection vulnerability",
      "component": "MyProject:src/Main.java",
      "line": 42
    }
  ],
  "total": 1
}
```

---

### 13. list_sonarqube_issues_by_type

Lists issues filtered by type.

**Parameters:**
- `project_name` (string, required): Name of the project
- `issue_type` (string, optional): Type (BUG, VULNERABILITY, CODE_SMELL, SECURITY_HOTSPOT)

**Returns:**
```json
{
  "success": true,
  "project": "MyProject",
  "type": "BUG",
  "issues": [...],
  "total": 5
}
```

---

### 14. search_issues_by_file

Searches for issues in a specific file.

**Parameters:**
- `project_name` (string, required): Name of the project
- `file_path` (string, required): Path to the file (e.g., "src/Main.java")

**Returns:**
```json
{
  "success": true,
  "project": "MyProject",
  "file": "src/Main.java",
  "issues": [...],
  "total": 3
}
```

---

### 15. get_sonarqube_issue_details

Gets detailed information about a specific issue.

**Parameters:**
- `issue_key` (string, required): Unique issue key (e.g., "AVm3-lx")

**Returns:**
```json
{
  "success": true,
  "issue": {
    "key": "AVm3-lx",
    "component": "MyProject:src/Main.java",
    "type": "BUG",
    "severity": "MAJOR",
    "message": "Variable 'x' is not used",
    "line": 42,
    "status": "OPEN",
    "rule": "java:S0001",
    "effort": "5min"
  }
}
```

---

### 16. get_sonarqube_issues_statistics

Gets aggregated statistics of all issues.

**Parameters:**
- `project_name` (string, required): Name of the project

**Returns:**
```json
{
  "success": true,
  "project": "MyProject",
  "statistics": {
    "total": 20,
    "by_severity": {
      "CRITICAL": 1,
      "MAJOR": 5,
      "MINOR": 10,
      "INFO": 4
    },
    "by_type": {
      "BUG": 5,
      "CODE_SMELL": 13,
      "VULNERABILITY": 2
    },
    "by_status": {
      "OPEN": 18,
      "RESOLVED": 2
    }
  }
}
```

---

### 17. add_comment_to_issue

Adds a comment to an existing issue.

**Parameters:**
- `issue_key` (string, required): Issue key
- `comment` (string, required): Comment text

**Returns:**
```json
{
  "success": true,
  "message": "Comentario añadido a la issue",
  "issue_key": "AVm3-lx"
}
```

---

### 18. assign_issue_to_user

Assigns an issue to a specific user.

**Parameters:**
- `issue_key` (string, required): Issue key
- `assignee` (string, required): SonarQube user login

**Returns:**
```json
{
  "success": true,
  "message": "Issue asignada correctamente",
  "assignee": "developer@example.com"
}
```

---

### 19. change_sonarqube_issue_status

Changes the status/state of an issue.

**Parameters:**
- `issue_key` (string, required): Issue key
- `transition` (string, required): Transition (confirm, unconfirm, resolve, reopen, falsepositive, wontfix)

**Returns:**
```json
{
  "success": true,
  "message": "Issue actualizada correctamente",
  "new_status": "RESOLVED"
}
```

---

### 20. bulk_resolve_issues

Resolves multiple issues at once.

**Parameters:**
- `issue_keys` (array of strings, required): List of issue keys
- `comment` (string, optional): Comment to add to all issues

**Returns:**
```json
{
  "success": true,
  "resolved_count": 5,
  "message": "5 issues resueltas correctamente"
}
```

---

## Security & Hotspots

### 21. get_project_security_issues

Gets all security vulnerabilities in a project.

**Parameters:**
- `project_name` (string, required): Name of the project

**Returns:**
```json
{
  "success": true,
  "project": "MyProject",
  "vulnerabilities": [
    {
      "key": "AVm4-xx",
      "type": "VULNERABILITY",
      "severity": "CRITICAL",
      "message": "SQL Injection",
      "component": "MyProject:src/Database.java",
      "cweId": "89"
    }
  ],
  "total": 2
}
```

---

### 22. get_project_security_hotspots

Gets security hotspots that need manual review.

**Parameters:**
- `project_name` (string, required): Name of the project

**Returns:**
```json
{
  "success": true,
  "project": "MyProject",
  "hotspots": [
    {
      "key": "AXyZ-abc",
      "type": "SECURITY_HOTSPOT",
      "rule": "java:S4347",
      "message": "Review this security hotspot",
      "component": "MyProject:src/Security.java",
      "status": "TO_REVIEW"
    }
  ],
  "total": 3,
  "statistics": {
    "to_review": 2,
    "reviewed": 1
  }
}
```

---

## Branch Management

### 23. list_project_branches

Lists all branches analyzed in a project.

**Parameters:**
- `project_name` (string, required): Name of the project

**Returns:**
```json
{
  "success": true,
  "project": "MyProject",
  "branches": [
    {
      "name": "main",
      "isMain": true,
      "analysisDate": "2024-01-10T15:30:00+0000"
    },
    {
      "name": "develop",
      "isMain": false,
      "analysisDate": "2024-01-10T14:20:00+0000"
    }
  ],
  "total": 2
}
```

---

### 24. get_branch_metrics

Gets quality metrics for a specific branch.

**Parameters:**
- `project_name` (string, required): Name of the project
- `branch_name` (string, required): Name of the branch

**Returns:**
```json
{
  "success": true,
  "project": "MyProject",
  "branch": "main",
  "metrics": {
    "lines_of_code": "1000",
    "coverage": "85.5%",
    "bugs": "5",
    "vulnerabilities": "2"
  }
}
```

---

### 25. compare_branches

Compares metrics between two branches.

**Parameters:**
- `project_name` (string, required): Name of the project
- `base_branch` (string, required): Base branch to compare from (e.g., "main")
- `compare_branch` (string, required): Branch to compare against (e.g., "develop")

**Returns:**
```json
{
  "success": true,
  "project": "MyProject",
  "base_branch": "main",
  "compare_branch": "develop",
  "comparison": {
    "coverage": {
      "base": "85.5%",
      "compare": "82.0%",
      "difference": "-3.5%"
    },
    "bugs": {
      "base": "5",
      "compare": "8",
      "difference": "+3"
    }
  }
}
```

---

## Rules & System

### 26. search_rules_by_language

Searches for rules applicable to a specific programming language.

**Parameters:**
- `language` (string, required): Programming language (java, python, js, ts, go, php, cs, kotlin, etc.)
- `rule_type` (string, optional): Filter by type (BUG, VULNERABILITY, CODE_SMELL, SECURITY_HOTSPOT)

**Returns:**
```json
{
  "success": true,
  "language": "java",
  "rules": [
    {
      "key": "java:S0001",
      "name": "Method 'equals()' should not be overloaded",
      "type": "CODE_SMELL",
      "severity": "MAJOR"
    }
  ],
  "total": 245
}
```

---

### 27. list_active_rules

Lists all active rules in the current SonarQube instance.

**Parameters:**
- `language` (string, optional): Filter by language
- `page_size` (integer, optional): Number of rules to return (default: 50)

**Returns:**
```json
{
  "success": true,
  "rules": [...],
  "total": 500
}
```

---

### 28. get_rule_details

Gets detailed information about a specific rule.

**Parameters:**
- `rule_key` (string, required): Rule key (e.g., "java:S0001")

**Returns:**
```json
{
  "success": true,
  "rule": {
    "key": "java:S0001",
    "name": "Method 'equals()' should not be overloaded",
    "type": "CODE_SMELL",
    "severity": "MAJOR",
    "htmlDescription": "<p>Detailed rule description...</p>",
    "status": "READY",
    "tags": ["design", "oops"]
  }
}
```

---

### 29. get_sonarqube_version

Gets the version of the SonarQube server.

**Parameters:** None

**Returns:**
```json
{
  "success": true,
  "version": "9.9.0.65039"
}
```

---

### 30. get_sonarqube_health_status

Checks the health status of the SonarQube server.

**Parameters:** None

**Returns:**
```json
{
  "success": true,
  "health": "GREEN",
  "status": "UP"
}
```

**Health Values:** `GREEN`, `YELLOW`, `RED`

---

### 31. list_sonarqube_plugins

Lists all installed plugins and analyzers.

**Parameters:** None

**Returns:**
```json
{
  "success": true,
  "plugins": [
    {
      "key": "java",
      "name": "SonarJava",
      "version": "7.16.0.30701"
    },
    {
      "key": "python",
      "name": "SonarPython",
      "version": "3.17.0.9241"
    }
  ],
  "total": 12
}
```

---

## Common Response Patterns

### Success Response
```json
{
  "success": true,
  "data": {...}
}
```

### Error Response
```json
{
  "success": false,
  "error": "Descriptive error message"
}
```

### Pagination (where applicable)
```json
{
  "success": true,
  "items": [...],
  "total": 100,
  "page": 1,
  "pageSize": 50
}
```

---

## Status & Severity Codes

### Issue Status
- `OPEN` - Issue is open
- `CONFIRMED` - Issue confirmed
- `RESOLVED` - Issue resolved
- `REOPENED` - Issue reopened
- `CLOSED` - Issue closed

### Severity Levels (highest to lowest)
- `BLOCKER` - System is unusable
- `CRITICAL` - Major functionality broken
- `MAJOR` - Minor functionality broken
- `MINOR` - Code improvement suggested
- `INFO` - Informational

### Issue Types
- `BUG` - Software defect
- `VULNERABILITY` - Security issue
- `CODE_SMELL` - Code quality issue
- `SECURITY_HOTSPOT` - Requires manual security review

### Quality Gate Status
- `OK` - Passes all criteria
- `WARN` - One condition failed
- `ERROR` - Multiple conditions failed

---

## Error Handling

All endpoints follow a consistent error pattern:

```json
{
  "success": false,
  "error": "Descriptive message about what went wrong"
}
```

**Common Error Scenarios:**

1. **Project Not Found**
   - Check project name matches exactly (case-sensitive)
   - Run `update_projects_cache()` to refresh list

2. **Issue Not Found**
   - Verify issue key is correct
   - Issue may have been deleted

3. **Authentication Failed**
   - Verify SonarQube token is valid
   - Check server URL in configuration

4. **Server Connection Error**
   - Check SonarQube server is running
   - Verify network connectivity
   - Check firewall rules

---

## Usage Tips

### Caching
- Project cache is loaded on startup
- Use `update_projects_cache()` after creating new projects
- Cache is stored in memory during session

### Performance
- Batch operations are more efficient for multiple issues
- Use `get_project_summary_report()` instead of multiple metric calls
- Branch comparisons work best with branches that have recent analyses

### Integration
- All tools return consistent JSON responses
- Use `success` field to check operation outcome
- Timestamps are in ISO 8601 format

---

## Related Resources

- [Testing Guide](TESTING.md) - How to test the MCP tools
- [Troubleshooting Guide](TROUBLESHOOTING.md) - Common issues and solutions
- [Installation Guide](README.md#installation) - Setup instructions
- [MCP Integration](README.md#mcp-integration) - Integration with AI assistants
