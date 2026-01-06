from fastmcp import FastMCP

from config import sonar


def register_issue_tools(mcp: FastMCP):
    """Registra las herramientas relacionadas con issues"""
    
    @mcp.tool()
    def list_sonarqube_issues(project_key: str, status: str = "OPEN") -> dict:
        """Lista los issues de un proyecto"""
        try:
            issues = sonar.issues.search_issues(projectKeys=project_key, statuses=[status])
            if isinstance(issues, dict) and 'issues' in issues:
                issues = issues['issues']

            output = []
            for issue in issues:
                output.append({
                    "key": issue['key'],
                    "component": issue['component'],
                    "message": issue['message'],
                    "severity": issue['severity'],
                    "status": issue['status']
                })

            return {
                "issues": output,
                "total": len(output)
            }
        except Exception:
            return {
                "issues": [],
                "total": 0
            }
