# Troubleshooting Guide - SonarQube MCP Manager

Solutions to common issues and frequently asked questions.

## Connection Issues

### "Connection refused" Error

**Symptoms:**
```
Error: Connection refused
SonarQube server is unreachable
```

**Causes & Solutions:**

1. **SonarQube Server Not Running**
   ```bash
   # Check if SonarQube is running
   curl http://localhost:9000/api/server/version
   ```
   - If it fails, start your SonarQube server first
   - For Docker: `docker run -d -p 9000:9000 sonarqube`

2. **Wrong Server URL**
   ```bash
   # Check your .env file
   cat .env
   ```
   - Verify `SONARQUBE_HOST` matches your server address
   - Default: `http://localhost:9000`
   - Use full URL: `http://hostname:9000` or `https://hostname:9000`

3. **Firewall Blocking Connection**
   ```bash
   # Test connectivity
   nc -zv localhost 9000
   # Or with timeout
   timeout 3 bash -c '</dev/tcp/localhost/9000' && echo "Port open"
   ```
   - Check firewall rules
   - Verify network connectivity
   - Ensure VPN is connected if needed

4. **Token Expiration**
   - Log into SonarQube web interface
   - Generate a new token in: **My Account → Security → Generate Tokens**
   - Update `.env` with new token
   - Restart MCP server

---

## Authentication Issues

### "Invalid Token" Error

**Symptoms:**
```
401 Unauthorized
Authentication failed
```

**Solutions:**

1. **Token Not Set**
   ```bash
   # Check if token is in .env
   grep SONARQUBE_TOKEN .env
   ```
   - If missing, generate one in SonarQube: **My Account → Security**
   - Add to `.env`: `SONARQUBE_TOKEN=your-token-here`

2. **Expired Token**
   - Old tokens may expire automatically
   - Generate new token in SonarQube
   - Update `.env` and restart

3. **Token Permissions**
   - Ensure token has "Execute Analysis" permission
   - In SonarQube: **Administration → Security → Tokens**
   - Regenerate with proper scopes

4. **Wrong Token Format**
   ```bash
   # Token should be a long string (typically 40+ characters)
   echo "Token length: ${#SONARQUBE_TOKEN}"
   ```

---

## Project Issues

### "Project Not Found" Error

**Symptoms:**
```json
{
  "success": false,
  "error": "Proyecto 'MyProject' no encontrado en el caché"
}
```

**Solutions:**

1. **Project Name Case Sensitivity**
   ```bash
   # List all projects to see exact names
   # Use list_sonarqube_projects tool
   ```
   - Project names are case-insensitive internally but stored with specific casing
   - Verify exact spelling

2. **Cache Needs Refresh**
   ```bash
   # Force cache update
   # Use update_projects_cache tool
   ```
   - Run after creating new projects in SonarQube
   - Cache is loaded once on startup

3. **Project Not Yet Analyzed**
   - New projects need at least one analysis
   - Run SonarQube Scanner: `sonar-scanner -Dproject.settings=sonar-project.properties`
   - Wait for analysis to complete in SonarQube

4. **Using Project Key Instead of Name**
   ```bash
   # Incorrect (project key)
   get_project_quality_metrics("com.example.project")
   
   # Correct (project name)
   get_project_quality_metrics("My Project")
   ```

---

## Metrics Issues

### "No Metrics Available" Error

**Symptoms:**
```json
{
  "success": false,
  "error": "No se pudieron obtener las métricas"
}
```

**Solutions:**

1. **Project Not Analyzed Yet**
   - Run analysis: `sonar-scanner -Dproject.settings=sonar-project.properties`
   - Wait for analysis to complete
   - Then fetch metrics

2. **Missing Coverage Data**
   - Coverage requires test execution
   - Ensure tests are run before analysis
   - Configure coverage in SonarQube: **Project → Project Settings → Coverage**

3. **Insufficient Permissions**
   - Token may not have read access to metrics
   - Check token permissions in SonarQube
   - Regenerate with broader scopes

4. **Branch-Specific Metrics**
   - Use `get_branch_metrics()` for specific branch
   - Main branch may have different data
   - Ensure branch has been analyzed

---

## Issue Management Problems

### Issues Not Appearing

**Symptoms:**
```json
{
  "total": 0,
  "issues": []
}
```

**Solutions:**

1. **Analysis Not Run Recently**
   - Re-run analysis: `sonar-scanner`
   - Issues from old analyses appear
   - Check last analysis date

2. **Wrong Filter Criteria**
   - Verify severity/type names are correct:
     - Severity: `BLOCKER`, `CRITICAL`, `MAJOR`, `MINOR`, `INFO`
     - Type: `BUG`, `VULNERABILITY`, `CODE_SMELL`, `SECURITY_HOTSPOT`
   - Check case sensitivity

3. **Issue Resolved or Closed**
   - Resolved issues won't appear in some filters
   - Use `get_sonarqube_issues_statistics()` to see all states
   - Include resolved in search if needed

4. **Quality Profile Not Applied**
   - Project must have a quality profile assigned
   - Check: **Project → Project Settings → Quality Profiles**
   - Rules in profile determine what issues appear

---

## Issue Modification Issues

### Cannot Change Issue Status

**Symptoms:**
```json
{
  "success": false,
  "error": "Cannot transition issue"
}
```

**Solutions:**

1. **Invalid Transition**
   ```
   Valid transitions:
   - confirm: Mark issue as confirmed
   - unconfirm: Mark as unconfirmed
   - resolve: Resolve the issue
   - reopen: Reopen resolved issue
   - falsepositive: Mark as false positive
   - wontfix: Mark as won't fix
   ```
   - Use valid transition names exactly
   - Some transitions may not be available for all issue types

2. **Insufficient Permissions**
   - Check token has issue modification permissions
   - Only project admins can change some statuses
   - Verify user role in SonarQube

3. **Issue Locked**
   - Issue may be locked for modification
   - Check issue isn't marked as read-only
   - Try reopening instead of changing status

4. **Invalid Issue Key**
   - Issue key format: `IDENTIFIER-NUMBER` (e.g., `AVm3-lx`)
   - Verify issue still exists (not deleted)
   - Use `get_sonarqube_issue_details()` to verify key

---

## Branch Issues

### Branch Not Found

**Symptoms:**
```json
{
  "success": false,
  "error": "Branch not found"
}
```

**Solutions:**

1. **Branch Not Analyzed**
   - Branch must have at least one analysis
   - Push code and run: `sonar-scanner -Dbranch.name=feature/x`
   - Analysis typically takes 1-5 minutes

2. **Wrong Branch Name**
   - Use `list_project_branches()` to see available branches
   - Branch names are case-sensitive
   - Match exactly (e.g., `feature/api` vs `Feature/API`)

3. **Branch Deleted**
   - Check if branch was deleted in Git
   - SonarQube keeps historical data
   - May need to delete old branch analysis manually

4. **Main Branch Issue**
   - Default main branch: `main` (not `master` in newer versions)
   - Check: **Project → Project Settings → Branches and Pull Requests**

---

## Rules and Configuration Issues

### "Rule Not Found" Error

**Symptoms:**
```json
{
  "success": false,
  "error": "Rule not found"
}
```

**Solutions:**

1. **Rule Not in Language**
   - Rule must exist for project's language
   - Use `search_rules_by_language()` to see available rules
   - Different languages have different rules

2. **Rule Disabled**
   - Rule must be active in quality profile
   - Check: **Quality Profiles → Active Rules**
   - Rule must be enabled in profile applied to project

3. **Custom Rules**
   - Custom rules have different key format
   - Ensure custom rules are installed
   - Check plugin providing the rule is installed

4. **SonarQube Version Compatibility**
   - Some rules only exist in newer versions
   - Check `get_sonarqube_version()`
   - Rule may have been deprecated or added

---

## Performance Issues

### Slow Response Times

**Symptoms:**
- Requests take 10+ seconds
- Timeouts on large projects
- Memory usage increasing

**Solutions:**

1. **Large Project**
   ```bash
   # Check project size
   get_project_quality_metrics("MyProject")
   # Look at "lines_of_code" - projects > 1M LOC may be slow
   ```
   - This is normal for very large projects
   - Consider analyzing branches instead of entire project
   - Use `compare_branches()` for incremental analysis

2. **Server Overloaded**
   ```bash
   # Check server health
   get_sonarqube_health_status()
   ```
   - Health should be `GREEN`
   - If `RED` or `YELLOW`, server is struggling
   - Check SonarQube logs: `/opt/sonarqube/logs/`

3. **Too Many Issues**
   - Getting statistics on projects with 10k+ issues is slow
   - Use pagination/filtering
   - Use `list_sonarqube_issues_by_severity()` instead of all issues

4. **Database Performance**
   - SonarQube performance depends on database
   - Check database connection
   - Increase server resources (RAM, CPU, disk I/O)

---

## Integration Issues

### MCP Server Not Starting

**Symptoms:**
```
Error: Failed to start MCP server
Module not found
```

**Solutions:**

1. **Missing Dependencies**
   ```bash
   # Install requirements
   pip install -r requirements.txt
   # Or in venv
   source venv/bin/activate
   pip install fastmcp python-sonarqube-api python-dotenv
   ```

2. **Python Version Issue**
   ```bash
   # Check Python version (need 3.10+)
   python --version
   # Use python3 if python not available
   python3 -m fastmcp dev src/main.py
   ```

3. **Environment Variables Not Set**
   ```bash
   # Check .env exists and has required variables
   cat .env
   
   # Must have:
   # SONARQUBE_HOST=http://localhost:9000
   # SONARQUBE_TOKEN=your-token
   ```

4. **Port Already in Use**
   ```bash
   # Default MCP port: 5000
   lsof -i :5000
   # Kill process using port or use different port
   ```

---

## VS Code Integration Issues

### Extension Can't Find MCP Server

**Symptoms:**
- "MCP server not found" error
- Tool prompts not appearing
- Connection timeout

**Solutions:**

1. **Server Not Running**
   ```bash
   # Start MCP server
   source venv/bin/activate
   python -m fastmcp dev src/main.py
   # Should show: "Server listening on..."
   ```

2. **Wrong Server Path in Settings**
   - Check VS Code settings: `File → Preferences → Settings`
   - Search for `mcp`
   - Ensure path matches your setup
   - Use full path: `/home/user/mcp-py-sonarqube/src/main.py`

3. **Extension Not Installed**
   - Install Claude or Copilot extension for VS Code
   - Ensure MCP support is enabled
   - Restart VS Code after installing

---

## Testing Issues

### Tests Failing

**Symptoms:**
```
FAILED tests/test_core_functionality.py::TestCacheModule::test_get_project_key_by_name_found
```

**Solutions:**

1. **Dependencies Not Installed**
   ```bash
   # Install test dependencies
   pip install pytest pytest-mock pytest-cov
   ```

2. **Import Errors**
   ```bash
   # Ensure PYTHONPATH includes src
   export PYTHONPATH=$PYTHONPATH:$(pwd)/src
   # Then run tests
   pytest tests/
   ```

3. **Environment Not Set**
   ```bash
   # Tests may need .env file
   cp .env.example .env
   # Add valid credentials to .env
   ```

---

## Getting Help

### Debug Information to Provide

When reporting issues, include:

1. **Version Information**
   ```bash
   # Check versions
   python --version
   python -c "import sonarqube_client; print(sonarqube_client.__version__)" || echo "python-sonarqube-api installed"
   cat .env | grep SONARQUBE_HOST
   ```

2. **Error Logs**
   ```bash
   # Run with verbose output
   source venv/bin/activate
   python -m fastmcp dev src/main.py 2>&1 | tee debug.log
   ```

3. **SonarQube Server Status**
   ```bash
   # Check server is responsive
   curl -v http://localhost:9000/api/server/version
   ```

4. **Error Message (full stack trace)**
   - Include complete error message
   - Note exact parameters used
   - Mention what you're trying to do

### Common Error Messages Reference

| Error | Cause | Solution |
|-------|-------|----------|
| `Connection refused` | Server not running | Start SonarQube |
| `401 Unauthorized` | Invalid/missing token | Check .env, regenerate token |
| `Project not found` | Wrong project name | Use list_sonarqube_projects() |
| `No metrics available` | Project not analyzed | Run sonar-scanner |
| `Cannot transition` | Invalid transition | Use valid transition name |
| `Module not found` | Missing dependency | pip install required packages |
| `Port already in use` | Port 5000 occupied | Kill process or change port |

---

## FAQ

**Q: How often is the project cache updated?**
A: Cache loads on server startup and must be manually refreshed with `update_projects_cache()`.

**Q: Can I use this with cloud SonarQube?**
A: Yes, use your cloud URL in `SONARQUBE_HOST` (e.g., `https://sonarcloud.io`).

**Q: What's the difference between issues and hotspots?**
A: Issues are confirmed problems. Hotspots are security-sensitive code requiring manual review.

**Q: Can I filter issues by custom criteria?**
A: Currently, filtering is by severity and type. Use `search_issues_by_file()` for file-specific filtering.

**Q: How long do analyses take?**
A: Typically 1-5 minutes for small projects, 10+ minutes for large projects.

**Q: Can I run multiple analyses in parallel?**
A: Yes, but they'll queue on the server. Check `get_sonarqube_health_status()`.

**Q: Is the token stored securely?**
A: Token is in `.env` (should be in `.gitignore`). Not stored in code or JSON configs.

**Q: Can I use CI/CD with this?**
A: Yes, set environment variables in CI/CD pipeline instead of .env file.

---

## Related Documentation

- [API Reference](API_REFERENCE.md) - Complete API documentation
- [Testing Guide](TESTING.md) - How to run tests
- [README](README.md) - Installation and quick start
- [GitHub Issues](https://github.com/your-repo/issues) - Report bugs or request features
