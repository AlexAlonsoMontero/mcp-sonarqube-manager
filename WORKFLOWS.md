# Common Workflows - SonarQube MCP Manager

Practical examples for common SonarQube analysis and quality management tasks.

## Table of Contents

1. [Project Monitoring](#project-monitoring)
2. [Quality Improvement](#quality-improvement)
3. [Issue Management](#issue-management)
4. [Security Review](#security-review)
5. [Branch Analysis](#branch-analysis)
6. [Automation Scenarios](#automation-scenarios)

---

## Project Monitoring

### Workflow: Get Daily Project Quality Summary

Monitor overall project health with a daily status check.

**Goal:** Create a daily report of your project's quality metrics

**Steps:**

1. **Get Project Metrics**
   ```
   Tool: get_project_quality_metrics
   Input: project_name = "MyProject"
   
   Returns: lines_of_code, coverage, bugs, vulnerabilities, code_smells, etc.
   ```

2. **Check Quality Gate**
   ```
   Tool: get_project_quality_gate_status
   Input: project_name = "MyProject"
   
   Returns: status (OK/WARN/ERROR)
   ```

3. **Get Issue Statistics**
   ```
   Tool: get_sonarqube_issues_statistics
   Input: project_name = "MyProject"
   
   Returns: total issues by severity and type
   ```

**Full Workflow:**
```
1. Use get_project_quality_metrics("MyProject")
2. Use get_project_quality_gate_status("MyProject")
3. Use get_sonarqube_issues_statistics("MyProject")
4. Combine results into daily report
5. Share with team via email/Slack
```

**Result:** Daily status report showing:
- LOC and coverage trends
- Number of bugs and vulnerabilities
- Quality gate status
- Issue breakdown by severity

---

### Workflow: Compare Project Quality Over Time

Track improvement in code quality.

**Goal:** See if code quality metrics are improving

**Steps:**

1. **Get Current Metrics**
   ```
   Tool: get_project_quality_metrics
   Input: project_name = "MyProject"
   ```

2. **Compare with Previous Analysis**
   ```
   Tool: compare_project_metrics_with_previous
   Input: project_name = "MyProject"
   
   Returns: trends (UP/DOWN/STABLE) for each metric
   ```

3. **Analyze History**
   ```
   Tool: get_project_analysis_history
   Input: project_name = "MyProject"
   Input: page_size = 10
   
   Returns: last 10 analyses with dates
   ```

**Result:** Understanding of whether metrics are improving or degrading

---

## Quality Improvement

### Workflow: Fix Critical Issues First

Prioritize work by fixing the most severe issues.

**Goal:** Identify and assign critical issues for fixing

**Steps:**

1. **List Critical Issues**
   ```
   Tool: list_sonarqube_issues_by_severity
   Input: project_name = "MyProject"
   Input: severity = "CRITICAL"
   ```

2. **Get Details of Critical Issues**
   ```
   Tool: get_sonarqube_issue_details
   Input: issue_key = "AVm3-lx"
   
   Returns: component, line number, rule, effort to fix
   ```

3. **Assign to Developer**
   ```
   Tool: assign_issue_to_user
   Input: issue_key = "AVm3-lx"
   Input: assignee = "developer@example.com"
   ```

4. **Add Comment with Context**
   ```
   Tool: add_comment_to_issue
   Input: issue_key = "AVm3-lx"
   Input: comment = "Assigned in sprint 15. Priority: Fix before merge"
   ```

**Result:** Critical issues are identified, assigned, and tracked

---

### Workflow: Reduce Code Duplication

Identify and refactor duplicated code.

**Goal:** Reduce duplicate code percentage

**Steps:**

1. **Get Duplication Metrics**
   ```
   Tool: get_project_duplication_metrics
   Input: project_name = "MyProject"
   
   Returns: density %, number of blocks, lines duplicated
   ```

2. **Find Duplicated Code**
   ```
   Tool: list_sonarqube_issues_by_type
   Input: project_name = "MyProject"
   Input: issue_type = "CODE_SMELL"
   
   Look for issues mentioning "duplicat"
   ```

3. **Get Specific File Issues**
   ```
   Tool: search_issues_by_file
   Input: project_name = "MyProject"
   Input: file_path = "src/common/Utils.java"
   
   Returns: all issues in that file
   ```

4. **Track Progress**
   ```
   Run workflow weekly and track duplication percentage
   Target: Reduce by 5% each month
   ```

**Result:** Systematic reduction in code duplication

---

### Workflow: Improve Test Coverage

Increase code coverage percentage.

**Goal:** Reach 80%+ test coverage

**Steps:**

1. **Check Current Coverage**
   ```
   Tool: get_project_quality_metrics
   Input: project_name = "MyProject"
   
   Look for "coverage" metric
   ```

2. **Identify Low-Coverage Files**
   ```
   Tool: list_sonarqube_issues_by_type
   Input: project_name = "MyProject"
   Input: issue_type = "CODE_SMELL"
   
   Filter for coverage-related issues
   ```

3. **Prioritize Files**
   ```
   Focus on files with:
   - Most critical code
   - Most bugs found
   - Lowest coverage
   ```

4. **Monitor Progress**
   ```
   Tool: compare_project_metrics_with_previous
   Input: project_name = "MyProject"
   
   Check coverage trend
   ```

**Result:** Higher test coverage and more reliable code

---

## Issue Management

### Workflow: Bulk Resolve Old Issues

Mark resolved issues as done in bulk.

**Goal:** Close resolved issues in one operation

**Steps:**

1. **Find Old Open Issues**
   ```
   Tool: get_sonarqube_issues_statistics
   Input: project_name = "MyProject"
   
   Get list of open issues
   ```

2. **Verify Issues Are Actually Fixed**
   ```
   For each issue:
   - Check git history
   - Verify in latest build
   - Confirm with PR/commit
   ```

3. **Resolve in Bulk**
   ```
   Tool: bulk_resolve_issues
   Input: issue_keys = ["AVm3-lx", "AVm4-xx", "AVm5-yy"]
   Input: comment = "Resolved in Sprint 15"
   ```

4. **Verify Completion**
   ```
   Tool: get_sonarqube_issues_statistics
   Input: project_name = "MyProject"
   
   Confirm issue count decreased
   ```

**Result:** Cleaner issue database, accurate status tracking

---

### Workflow: Investigate False Positives

Mark incorrect detections as false positives.

**Goal:** Remove incorrect issue reports

**Steps:**

1. **Identify Suspected False Positive**
   ```
   Tool: get_sonarqube_issue_details
   Input: issue_key = "AVm3-lx"
   
   Review context and code
   ```

2. **Confirm It's False Positive**
   ```
   - Review the actual code
   - Check rule description
   - Verify issue is not valid
   ```

3. **Mark as False Positive**
   ```
   Tool: change_sonarqube_issue_status
   Input: issue_key = "AVm3-lx"
   Input: transition = "falsepositive"
   ```

4. **Document Reason**
   ```
   Tool: add_comment_to_issue
   Input: issue_key = "AVm3-lx"
   Input: comment = "False positive: Rule doesn't apply in this context because..."
   ```

**Result:** More accurate issue metrics, reduced noise

---

### Workflow: Track Issue Modifications

Monitor who is working on which issues.

**Goal:** See progress of issue resolution

**Steps:**

1. **Assign Issue to Developer**
   ```
   Tool: assign_issue_to_user
   Input: issue_key = "AVm3-lx"
   Input: assignee = "alice@example.com"
   ```

2. **Track Progress with Comments**
   ```
   Tool: add_comment_to_issue
   Input: issue_key = "AVm3-lx"
   Input: comment = "Started fixing - see PR #456"
   ```

3. **Mark In Progress**
   ```
   Tool: add_comment_to_issue
   Input: issue_key = "AVm3-lx"
   Input: comment = "In review: https://github.com/project/pull/456"
   ```

4. **Resolve When Done**
   ```
   Tool: change_sonarqube_issue_status
   Input: issue_key = "AVm3-lx"
   Input: transition = "resolve"
   ```

**Result:** Clear audit trail of issue resolution

---

## Security Review

### Workflow: Security Vulnerability Assessment

Identify and remediate security vulnerabilities.

**Goal:** Fix all security vulnerabilities

**Steps:**

1. **Get All Vulnerabilities**
   ```
   Tool: get_project_security_issues
   Input: project_name = "MyProject"
   
   Returns: all security vulnerabilities with severity
   ```

2. **Prioritize by Severity**
   ```
   Focus on:
   1. CRITICAL vulnerabilities (fix immediately)
   2. MAJOR vulnerabilities (fix in this sprint)
   3. MINOR vulnerabilities (backlog)
   ```

3. **Review Vulnerability Details**
   ```
   Tool: get_sonarqube_issue_details
   Input: issue_key = (vuln key)
   
   Returns: detailed description and examples
   ```

4. **Get Rule Information**
   ```
   Tool: get_rule_details
   Input: rule_key = "java:S4347"
   
   Returns: what the rule checks for and how to fix
   ```

5. **Assign and Fix**
   ```
   Tool: assign_issue_to_user
   Input: issue_key = (vuln key)
   Input: assignee = "security-team@example.com"
   
   Then fix the code and resolve
   ```

6. **Verify Fixed**
   ```
   After deploying fix:
   Tool: get_project_security_issues
   Input: project_name = "MyProject"
   
   Confirm vulnerability is gone
   ```

**Result:** All security vulnerabilities identified and fixed

---

### Workflow: Security Hotspot Review

Manually review security-sensitive code.

**Goal:** Ensure all security hotspots are properly secured

**Steps:**

1. **Get Security Hotspots**
   ```
   Tool: get_project_security_hotspots
   Input: project_name = "MyProject"
   
   Returns: hotspots requiring manual review
   ```

2. **Review Each Hotspot**
   ```
   For each hotspot:
   - Read the rule description (get_rule_details)
   - Review the actual code
   - Assess the security risk
   ```

3. **Document Review**
   ```
   Tool: add_comment_to_issue
   Input: issue_key = (hotspot key)
   Input: comment = "Reviewed on [date]. Status: Secure / Needs Fix"
   ```

4. **Mark as Reviewed**
   ```
   Tool: change_sonarqube_issue_status
   Input: issue_key = (hotspot key)
   Input: transition = "resolve"
   ```

**Result:** All security-sensitive code reviewed and documented

---

## Branch Analysis

### Workflow: Pre-Merge Quality Check

Ensure feature branches meet quality standards before merging.

**Goal:** Only merge high-quality code to main branch

**Steps:**

1. **List Branches**
   ```
   Tool: list_project_branches
   Input: project_name = "MyProject"
   
   See feature branches with analysis dates
   ```

2. **Get Feature Branch Metrics**
   ```
   Tool: get_branch_metrics
   Input: project_name = "MyProject"
   Input: branch_name = "feature/new-api"
   
   Returns: coverage, bugs, etc. on feature branch
   ```

3. **Compare with Main Branch**
   ```
   Tool: compare_branches
   Input: project_name = "MyProject"
   Input: base_branch = "main"
   Input: compare_branch = "feature/new-api"
   
   Returns: differences in metrics
   ```

4. **Check Quality Gate**
   ```
   Tool: get_project_quality_gate_status
   Input: project_name = "MyProject"
   
   Verify passes (may need branch-specific check)
   ```

5. **Approve or Request Changes**
   ```
   If metrics acceptable:
     - Approve merge
   If metrics concerning:
     - Request improvements
     - Add comment with specific issues
   ```

**Result:** Only quality code merges to main

---

### Workflow: Multiple Branch Monitoring

Track quality across multiple active branches.

**Goal:** Maintain consistent quality across all branches

**Steps:**

1. **List All Branches**
   ```
   Tool: list_project_branches
   Input: project_name = "MyProject"
   ```

2. **Create Quality Matrix**
   ```
   For each branch:
   - Get metrics (get_branch_metrics)
   - Track coverage, bugs, vulnerabilities
   - Compare to main branch
   ```

3. **Generate Report**
   ```
   Branch | Coverage | Bugs | Issues | vs Main
   ------|----------|------|--------|--------
   main  | 85%      | 2    | 8      | baseline
   dev   | 82%      | 5    | 12     | -3%, +3bugs
   feat-1| 79%      | 8    | 15     | -6%, +6bugs
   ```

4. **Alert on Degradation**
   ```
   If branch metrics drop significantly:
   - Notify team
   - Request improvements
   - Track until resolved
   ```

**Result:** Visibility into quality across branches

---

## Automation Scenarios

### Workflow: CI/CD Integration

Integrate SonarQube checks into deployment pipeline.

**Goal:** Automatically validate code quality before deployment

**Implementation in CI/CD (e.g., GitHub Actions):**

```yaml
name: Quality Check

on: [pull_request, push]

jobs:
  sonarqube:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      
      - name: Run analysis
        run: sonar-scanner
        env:
          SONARQUBE_HOST: ${{ secrets.SONARQUBE_HOST }}
          SONARQUBE_TOKEN: ${{ secrets.SONARQUBE_TOKEN }}
      
      - name: Check quality gate
        run: |
          # Use MCP tool to check quality gate
          # Example (would need wrapper script)
          python -c "
          from tools.projects import get_project_quality_gate_status
          result = get_project_quality_gate_status('MyProject')
          if result['status'] != 'OK':
            exit(1)
          "
```

**Result:** Automatic quality checks on all PRs and commits

---

### Workflow: Daily Quality Report

Automatically send daily quality reports.

**Goal:** Keep team informed of project health

**Cron Job (daily at 9 AM):**

```
0 9 * * * python /opt/scripts/daily_report.py
```

**Script Logic:**

```
1. Get all projects (list_sonarqube_projects)
2. For each project:
   a. Get metrics (get_project_quality_metrics)
   b. Compare with previous day (compare_project_metrics_with_previous)
   c. Get critical issues (list_sonarqube_issues_by_severity, CRITICAL)
3. Generate HTML report
4. Send via email to team
```

**Result:** Team always knows current project status

---

### Workflow: Automated Issue Triage

Automatically assign issues to teams based on components.

**Goal:** Issues get assigned to responsible team immediately

**Automation Script Logic:**

```
1. Get new issues (list_sonarqube_issues_by_type)
2. Filter for unassigned issues
3. Match component to team:
   - "src/api/*" → API Team
   - "src/web/*" → Frontend Team
   - "src/db/*" → Database Team
4. Assign issue to team lead:
   Tool: assign_issue_to_user
5. Add comment:
   Tool: add_comment_to_issue
```

**Result:** Issues automatically routed to responsible developers

---

### Workflow: Metrics Export

Export metrics for dashboard/reporting.

**Goal:** Use SonarQube data in external tools

**Script to Export Metrics:**

```
1. Get all projects (list_sonarqube_projects)
2. For each project:
   - Get metrics (get_project_quality_metrics)
   - Get issues stats (get_sonarqube_issues_statistics)
   - Get security issues (get_project_security_issues)
3. Export to:
   - CSV: For Excel/Sheets
   - JSON: For dashboards
   - SQL: For data warehouse
4. Schedule daily/weekly
```

**Result:** Metrics available in BI tools, dashboards, reports

---

## Best Practices

### When to Use Which Tools

| Goal | Tools | Frequency |
|------|-------|-----------|
| Monitor project health | quality_metrics, quality_gate | Daily |
| Track improvement | compare_metrics | Weekly |
| Manage issues | list_issues, assign, comment | As needed |
| Security review | security_issues, hotspots | Weekly |
| Branch validation | branch_metrics, compare_branches | Per PR |
| Reporting | summary_report, analysis_history | Monthly |

### Optimization Tips

1. **Use Bulk Operations**
   - Use `bulk_resolve_issues()` instead of multiple transitions
   - Reduces API calls and processing time

2. **Cache Project Names**
   - Call `list_sonarqube_projects()` once and cache results
   - Update cache after creating new projects

3. **Filter Before Fetching Details**
   - Use `list_issues_by_severity()` to filter first
   - Then `get_issue_details()` only for important ones

4. **Batch Branch Comparisons**
   - Compare multiple branches in one script
   - Gather data once, analyze multiple times

5. **Monitor Server Health**
   - Check `get_sonarqube_health_status()` before operations
   - Gracefully handle timeouts for slow responses

---

## Integration Examples

### Slack Notifications

Post daily quality summary to Slack:

```
Daily Quality Report: MyProject
✅ Quality Gate: PASSED
📊 Metrics:
   - Coverage: 85%
   - Bugs: 5 (-2 from yesterday)
   - Vulnerabilities: 2 (stable)
🚨 Action Items:
   - 3 CRITICAL issues need fixing
   - 2 security hotspots need review
```

### GitHub/GitLab PR Comments

Automatically comment on PRs:

```
## Quality Analysis for feature/new-api

**Comparison to main branch:**
- Coverage: 82% (vs 85%) -3% ⚠️
- Bugs: 8 (vs 2) +6 🔴
- New Issues: 15 🔍

**Recommendation:** Request improvements before merging
```

### Email Reports

Weekly digest email:

```
Subject: Code Quality Report - Week of Jan 10, 2024

MyProject Status:
- Quality Gate: OK
- Issues Resolved: 12
- New Issues: 8
- Coverage Trend: ↑ 2%

Top Issues to Fix:
1. SQL Injection in Database.java (CRITICAL)
2. Hardcoded Password in Security.java (CRITICAL)
...
```

---

## Related Resources

- [API Reference](API_REFERENCE.md) - Detailed tool documentation
- [Troubleshooting Guide](TROUBLESHOOTING.md) - Common issues and solutions
- [Testing Guide](TESTING.md) - How to test workflows
- [README](README.md) - Quick start guide
