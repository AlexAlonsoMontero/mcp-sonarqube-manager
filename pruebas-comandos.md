# 🧪 Pruebas Completas del MCP SonarQube Manager

## 📋 Tabla de Contenidos

- [Introducción](#introducción)
- [Prerrequisitos](#prerrequisitos)
- [Configuración del Entorno](#configuración-del-entorno)
- [📊 Gestión de Proyectos](#-gestión-de-proyectos)
- [🐛 Gestión de Issues](#-gestión-de-issues)
- [🌿 Gestión de Branches](#-gestión-de-branches)
- [📏 Gestión de Reglas](#-gestión-de-reglas)
- [🔧 Sistema](#-sistema)
- [❌ Pruebas de Error y Validación](#-pruebas-de-error-y-validación)
- [🔄 Escenarios Integrados](#-escenarios-integrados)
- [📊 Métricas y Reportes](#-métricas-y-reportes)

## 🎯 Introducción

Este documento contiene una batería completa de pruebas para todos los comandos disponibles en el MCP SonarQube Manager. El objetivo es verificar el correcto funcionamiento de cada herramienta, validar los parámetros de entrada y verificar las estructuras de retorno.

### Proyectos de Prueba Identificados

- `family-points` (key: AlexAlonsoMontero_family-points_3268c173-aaf5-49c8-a0fe-3bae1a83da6d)
- `texto-voz` (key: AlexAlonsoMontero_texto-por-voz_6a296159-c1b7-422c-91b9-99e8e28de3d6)

## 🚀 Prerrequisitos

### Variables de Entorno
```bash
SONARQUBE_SERVER_URL=https://tu-sonarqube.com
SONARQUBE_TOKEN=tu_token_de_autenticación
```

### Dependencias
- `fastmcp`
- `python-sonarqube-api`
- `python-dotenv`

### Permisos Requeridos
- Token de SonarQube con permisos de lectura
- Acceso a los proyectos de prueba
- Permisos para modificar issues (opcional para pruebas de escritura)

## ⚙️ Configuración del Entorno

### 1. Iniciar el MCP
```bash
cd /ruta/al/mcp-py-sonarqube
source venv/bin/activate
python src/main.py
```

### 2. Verificar Conexión
```bash
# Test básico de conexión
get_sonarqube_version
```

### 3. Actualizar Caché de Proyectos
```bash
# Cargar proyectos en caché
update_projects_cache
```

---

## 📊 Gestión de Proyectos (12 comandos)

### ✅ 1. `list_sonarqube_projects`
**Propósito**: Listar todos los proyectos disponibles

**Comando**:
```bash
list_sonarqube_projects
```

**Resultado Esperado**:
```json
{
  "projects": [
    {
      "name": "family-points",
      "key": "AlexAlonsoMontero_family-points_3268c173-aaf5-49c8-a0fe-3bae1a83da6d"
    },
    {
      "name": "texto-voz", 
      "key": "AlexAlonsoMontero_texto-por-voz_6a296159-c1b7-422c-91b9-99e8e28de3d6"
    }
  ],
  "total": 2
}
```

**Verificación**:
- [ ] `total` coincide con el número de proyectos
- [ ] Cada proyecto tiene `name` y `key`
- [ ] Los proyectos de prueba están presentes

---

### ✅ 2. `update_projects_cache`
**Propósito**: Actualizar el caché de proyectos

**Comando**:
```bash
update_projects_cache
```

**Resultado Esperado**:
```
✅ Caché de proyectos actualizada. Total: 2
```

**Verificación**:
- [ ] Mensaje de éxito con número correcto de proyectos
- [ ] No hay errores en la actualización

---

### ✅ 3. `get_project_quality_metrics`
**Propósito**: Obtener métricas de calidad de un proyecto

**Comando**:
```bash
get_project_quality_metrics(project_name="family-points")
```

**Resultado Esperado**:
```json
{
  "success": true,
  "project": "family-points",
  "metrics": {
    "lines_of_code": "1234",
    "coverage": "85.5%",
    "bugs": "0",
    "vulnerabilities": "1",
    "code_smells": "12",
    "technical_debt_minutes": "45",
    "maintainability_rating": "A",
    "reliability_rating": "1",
    "security_rating": "2",
    "duplicated_lines_density": "3.2%",
    "complexity": "67"
  }
}
```

**Verificación**:
- [ ] `success` es `true`
- [ ] Todas las métricas principales están presentes
- [ ] Los valores son numéricos o "N/A"
- [ ] Los porcentajes tienen el símbolo "%"

---

### ✅ 4. `get_project_quality_gate_status`
**Propósito**: Obtener estado del Quality Gate

**Comando**:
```bash
get_project_quality_gate_status(project_name="family-points")
```

**Resultado Esperado**:
```json
{
  "success": true,
  "project": "family-points",
  "quality_gate_status": "OK",
  "passed": true,
  "failed_conditions": [],
  "passed_conditions": [
    {
      "metric": "coverage",
      "operator": "GT",
      "error_threshold": "80",
      "actual_value": "85.5",
      "status": "OK"
    }
  ],
  "total_conditions": 5
}
```

**Verificación**:
- [ ] `success` es `true`
- [ ] `quality_gate_status` es uno de ["OK", "ERROR", "WARN"]
- [ ] `passed` coincide con el estado
- [ ] Las condiciones tienen estructura correcta

---

### ✅ 5. `get_project_details`
**Propósito**: Obtener detalles completos del proyecto

**Comando**:
```bash
get_project_details(project_name="family-points")
```

**Resultado Esperado**:
```json
{
  "success": true,
  "project": {
    "name": "family-points",
    "key": "AlexAlonsoMontero_family-points_3268c173-aaf5-49c8-a0fe-3bae1a83da6d",
    "qualifier": "TRK",
    "visibility": "public",
    "last_analysis_date": "2024-01-08T10:30:00+0000",
    "revision": "abc123def456",
    "tags": ["python", "web"]
  }
}
```

**Verificación**:
- [ ] `success` es `true`
- [ ] Todos los campos principales están presentes
- [ ] `qualifier` es "TRK" para proyectos
- [ ] `last_analysis_date` tiene formato ISO

---

### ✅ 6. `get_project_analysis_history`
**Propósito**: Obtener historial de análisis

**Comando**:
```bash
get_project_analysis_history(project_name="family-points", page_size=5)
```

**Resultado Esperado**:
```json
{
  "success": true,
  "project": "family-points",
  "analyses": [
    {
      "key": "AYZx1234",
      "date": "2024-01-08T10:30:00+0000",
      "project_version": "1.0.0",
      "events": ["VERSION", "QUALITY_GATE"]
    }
  ],
  "total": 1
}
```

**Verificación**:
- [ ] `success` es `true`
- [ ] `total` coincide con el número de análisis
- [ ] Cada análisis tiene `key`, `date`, `events`
- [ ] `page_size` limita los resultados

---

### ✅ 7. `get_project_duplication_metrics`
**Propósito**: Obtener métricas de duplicación

**Comando**:
```bash
get_project_duplication_metrics(project_name="family-points")
```

**Resultado Esperado**:
```json
{
  "success": true,
  "project": "family-points",
  "duplication": {
    "duplicated_lines_density": "3.2%",
    "duplicated_lines": "45",
    "duplicated_blocks": "3",
    "duplicated_files": "2"
  }
}
```

**Verificación**:
- [ ] `success` es `true`
- [ ] Todas las métricas de duplicación están presentes
- [ ] Los porcentajes tienen el símbolo "%"

---

### ✅ 8. `get_project_security_hotspots`
**Propósito**: Obtener hotspots de seguridad

**Comando**:
```bash
get_project_security_hotspots(project_name="family-points")
```

**Resultado Esperado**:
```json
{
  "success": true,
  "project": "family-points",
  "hotspots": [
    {
      "key": "AXZx1234",
      "component": "family-points:src/auth.py",
      "message": "Make this password generator salted",
      "status": "TO_REVIEW",
      "vulnerabilityProbability": "HIGH",
      "securityCategory": "authentication",
      "line": 45
    }
  ],
  "total": 1
}
```

**Verificación**:
- [ ] `success` es `true`
- [ ] `total` coincide con el número de hotspots
- [ ] Cada hotspot tiene todos los campos requeridos

---

### ✅ 9. `compare_project_metrics_with_previous`
**Propósito**: Comparar métricas con análisis anterior

**Comando**:
```bash
compare_project_metrics_with_previous(project_name="family-points")
```

**Resultado Esperado**:
```json
{
  "success": true,
  "project": "family-points",
  "comparison": {
    "bugs": {
      "current": "0",
      "variation": "-1",
      "trend": "improved"
    },
    "coverage": {
      "current": "85.5",
      "variation": "+2.3",
      "trend": "improved"
    }
  }
}
```

**Verificación**:
- [ ] `success` es `true`
- [ ] Cada métrica tiene `current`, `variation`, `trend`
- [ ] `trend` es uno de ["improved", "worsened", "unchanged"]

---

### ✅ 10. `search_projects_by_name`
**Propósito**: Buscar proyectos por nombre o key

**Comando**:
```bash
search_projects_by_name(search_term="family")
```

**Resultado Esperado**:
```json
{
  "success": true,
  "search_term": "family",
  "projects": [
    {
      "name": "family-points",
      "key": "AlexAlonsoMontero_family-points_3268c173-aaf5-49c8-a0fe-3bae1a83da6d"
    }
  ],
  "total": 1
}
```

**Verificación**:
- [ ] `success` es `true`
- [ ] Los resultados coinciden con el término de búsqueda
- [ ] La búsqueda es case-insensitive

---

### ✅ 11. `get_project_complexity_metrics`
**Propósito**: Obtener métricas de complejidad

**Comando**:
```bash
get_project_complexity_metrics(project_name="family-points")
```

**Resultado Esperado**:
```json
{
  "success": true,
  "project": "family-points",
  "complexity": {
    "cyclomatic_complexity": "67",
    "cognitive_complexity": "45",
    "function_complexity": "12",
    "file_complexity": "8"
  }
}
```

**Verificación**:
- [ ] `success` es `true`
- [ ] Todas las métricas de complejidad están presentes
- [ ] Los valores son numéricos o "N/A"

---

### ✅ 12. `get_project_summary_report`
**Propósito**: Generar reporte completo del proyecto

**Comando**:
```bash
get_project_summary_report(project_name="family-points")
```

**Resultado Esperado**:
```json
{
  "success": true,
  "project": "family-points",
  "quality_gate": {
    "status": "OK",
    "passed": true
  },
  "metrics": {
    "lines_of_code": "1234",
    "coverage": "85.5%",
    "bugs": "0"
  },
  "issues_summary": {
    "total": 15,
    "by_severity": {
      "MAJOR": 12,
      "MINOR": 3
    },
    "by_type": {
      "CODE_SMELL": 12,
      "VULNERABILITY": 1,
      "BUG": 2
    }
  }
}
```

**Verificación**:
- [ ] `success` es `true`
- [ ] Todas las secciones principales están presentes
- [ ] Los conteos en `issues_summary` son consistentes

---

## 🐛 Gestión de Issues (9 comandos)

### ✅ 1. `list_sonarqube_issues_by_severity`
**Propósito**: Listar issues por severidad

**Comando**:
```bash
list_sonarqube_issues_by_severity(project_name="family-points", severity="MAJOR")
```

**Resultado Esperado**:
```json
{
  "success": true,
  "project": "family-points",
  "severity": "MAJOR",
  "issues": [
    {
      "key": "AXZx1234",
      "component": "family-points:src/main.py",
      "message": "Remove this unused import",
      "severity": "MAJOR",
      "status": "OPEN",
      "type": "CODE_SMELL",
      "line": 12
    }
  ],
  "total": 12
}
```

**Verificación**:
- [ ] `success` es `true`
- [ ] Todos los issues tienen la severidad especificada
- [ ] Cada issue tiene todos los campos requeridos

---

### ✅ 2. `get_sonarqube_issue_details`
**Propósito**: Obtener detalles completos de un issue

**Comando**:
```bash
get_sonarqube_issue_details(issue_key="AXZx1234")
```

**Resultado Esperado**:
```json
{
  "success": true,
  "issue": {
    "key": "AXZx1234",
    "rule": "python:S1116",
    "severity": "MAJOR",
    "status": "OPEN",
    "type": "CODE_SMELL",
    "message": "Remove this unused import",
    "component": "family-points:src/main.py",
    "project": "family-points",
    "line": 12,
    "effort": "5min",
    "debt": "5min",
    "author": "john.doe",
    "creationDate": "2024-01-07T15:30:00+0000",
    "updateDate": "2024-01-07T15:30:00+0000"
  }
}
```

**Verificación**:
- [ ] `success` es `true`
- [ ] Todos los campos detallados están presentes
- [ ] `rule` tiene formato de lenguaje:key

---

### ✅ 3. `list_sonarqube_issues_by_type`
**Propósito**: Listar issues por tipo

**Comando**:
```bash
list_sonarqube_issues_by_type(project_name="family-points", issue_type="BUG")
```

**Resultado Esperado**:
```json
{
  "success": true,
  "project": "family-points",
  "issue_type": "BUG",
  "issues": [
    {
      "key": "AXZx5678",
      "component": "family-points:src/utils.py",
      "message": "Fix this potentially null pointer",
      "severity": "CRITICAL",
      "status": "OPEN",
      "type": "BUG",
      "line": 34
    }
  ],
  "total": 2
}
```

**Verificación**:
- [ ] `success` es `true`
- [ ] Todos los issues tienen el tipo especificado
- [ ] `issue_type` coincide con el parámetro

---

### ✅ 4. `change_sonarqube_issue_status`
**Propósito**: Cambiar estado de un issue

**Comando**:
```bash
change_sonarqube_issue_status(issue_key="AXZx1234", transition="resolve")
```

**Resultado Esperado**:
```json
{
  "success": true,
  "message": "Issue 'AXZx1234' actualizado con transición 'resolve'",
  "issue_key": "AXZx1234",
  "transition": "resolve"
}
```

**Verificación**:
- [ ] `success` es `true`
- [ ] Mensaje confirma la transición realizada
- [ ] `issue_key` y `transition` coinciden con los parámetros

---

### ✅ 5. `get_sonarqube_issues_statistics`
**Propósito**: Obtener estadísticas de issues

**Comando**:
```bash
get_sonarqube_issues_statistics(project_name="family-points")
```

**Resultado Esperado**:
```json
{
  "success": true,
  "project": "family-points",
  "total_issues": 15,
  "statistics": {
    "by_severity": {
      "BLOCKER": 0,
      "CRITICAL": 1,
      "MAJOR": 12,
      "MINOR": 2,
      "INFO": 0
    },
    "by_type": {
      "BUG": 2,
      "VULNERABILITY": 1,
      "CODE_SMELL": 12,
      "SECURITY_HOTSPOT": 0
    },
    "by_status": {
      "OPEN": 10,
      "CONFIRMED": 3,
      "RESOLVED": 2,
      "CLOSED": 0
    }
  }
}
```

**Verificación**:
- [ ] `success` es `true`
- [ ] `total_issues` coincide con la suma de categorías
- [ ] Todas las categorías principales están presentes

---

### ✅ 6. `add_comment_to_issue`
**Propósito**: Añadir comentario a un issue

**Comando**:
```bash
add_comment_to_issue(issue_key="AXZx1234", comment="Este issue será revisado en el próximo sprint")
```

**Resultado Esperado**:
```json
{
  "success": true,
  "message": "Comentario añadido al issue 'AXZx1234'",
  "issue_key": "AXZx1234"
}
```

**Verificación**:
- [ ] `success` es `true`
- [ ] Mensaje confirma la adición del comentario
- [ ] `issue_key` coincide con el parámetro

---

### ✅ 7. `assign_issue_to_user`
**Propósito**: Asignar issue a un usuario

**Comando**:
```bash
assign_issue_to_user(issue_key="AXZx1234", assignee="john.doe")
```

**Resultado Esperado**:
```json
{
  "success": true,
  "message": "Issue 'AXZx1234' asignado a 'john.doe'",
  "issue_key": "AXZx1234",
  "assignee": "john.doe"
}
```

**Verificación**:
- [ ] `success` es `true`
- [ ] Mensaje confirma la asignación
- [ ] `assignee` coincide con el parámetro

---

### ✅ 8. `search_issues_by_file`
**Propósito**: Buscar issues de un archivo específico

**Comando**:
```bash
search_issues_by_file(project_name="family-points", file_path="src/main.py")
```

**Resultado Esperado**:
```json
{
  "success": true,
  "project": "family-points",
  "file": "src/main.py",
  "issues": [
    {
      "key": "AXZx1234",
      "message": "Remove this unused import",
      "severity": "MAJOR",
      "status": "OPEN",
      "type": "CODE_SMELL",
      "line": 12,
      "rule": "python:S1116"
    }
  ],
  "total": 1
}
```

**Verificación**:
- [ ] `success` es `true`
- [ ] Todos los issues pertenecen al archivo especificado
- [ ] `file` coincide con el parámetro

---

### ✅ 9. `bulk_resolve_issues`
**Propósito**: Resolver múltiples issues

**Comando**:
```bash
bulk_resolve_issues(issue_keys=["AXZx1234", "AXZx5678"], comment="Resuelto en batch de limpieza")
```

**Resultado Esperado**:
```json
{
  "success": true,
  "resolved": ["AXZx1234", "AXZx5678"],
  "failed": [],
  "total_resolved": 2,
  "total_failed": 0
}
```

**Verificación**:
- [ ] `success` es `true`
- [ ] `total_resolved` + `total_failed` = total de issues
- [ ] `resolved` contiene los keys exitosos

---

## 🌿 Gestión de Branches (3 comandos)

### ✅ 1. `list_project_branches`
**Propósito**: Listar branches analizados

**Comando**:
```bash
list_project_branches(project_name="family-points")
```

**Resultado Esperado**:
```json
{
  "success": true,
  "project": "family-points",
  "branches": [
    {
      "name": "main",
      "is_main": true,
      "type": "LONG",
      "status": "OK",
      "analysis_date": "2024-01-08T10:30:00+0000"
    },
    {
      "name": "feature/new-auth",
      "is_main": false,
      "type": "SHORT",
      "status": "ERROR",
      "analysis_date": "2024-01-07T15:20:00+0000"
    }
  ],
  "total": 2
}
```

**Verificación**:
- [ ] `success` es `true`
- [ ] `total` coincide con el número de branches
- [ ] Al menos un branch tiene `is_main: true`

---

### ✅ 2. `get_branch_metrics`
**Propósito**: Obtener métricas de un branch

**Comando**:
```bash
get_branch_metrics(project_name="family-points", branch_name="main")
```

**Resultado Esperado**:
```json
{
  "success": true,
  "project": "family-points",
  "branch": "main",
  "metrics": {
    "lines_of_code": "1234",
    "coverage": "85.5%",
    "bugs": "0",
    "vulnerabilities": "1",
    "code_smells": "12",
    "technical_debt_minutes": "45",
    "duplicated_lines_density": "3.2%"
  }
}
```

**Verificación**:
- [ ] `success` es `true`
- [ ] `branch` coincide con el parámetro
- [ ] Todas las métricas principales están presentes

---

### ✅ 3. `compare_branches`
**Propósito**: Comparar métricas entre branches

**Comando**:
```bash
compare_branches(project_name="family-points", base_branch="main", compare_branch="feature/new-auth")
```

**Resultado Esperado**:
```json
{
  "success": true,
  "project": "family-points",
  "base_branch": "main",
  "compare_branch": "feature/new-auth",
  "comparison": {
    "bugs": {
      "main": 0,
      "feature/new-auth": 2,
      "difference": 2,
      "trend": "worsened"
    },
    "coverage": {
      "main": 85.5,
      "feature/new-auth": 82.1,
      "difference": -3.4,
      "trend": "worsened"
    }
  }
}
```

**Verificación**:
- [ ] `success` es `true`
- [ ] Cada métrica tiene valores para ambos branches
- [ ] `difference` y `trend` son calculados correctamente

---

## 📏 Gestión de Reglas (3 comandos)

### ✅ 1. `get_rule_details`
**Propósito**: Obtener detalles de una regla

**Comando**:
```bash
get_rule_details(rule_key="python:S1116")
```

**Resultado Esperado**:
```json
{
  "success": true,
  "rule": {
    "key": "python:S1116",
    "name": "Unused imports should be removed",
    "type": "CODE_SMELL",
    "severity": "MAJOR",
    "status": "READY",
    "language": "python",
    "description": "<p>Unused imports...</p>",
    "tags": ["unused", "clean-code"],
    "debt_remediation": "TIME_TO_FIX",
    "effort": "5min"
  }
}
```

**Verificación**:
- [ ] `success` es `true`
- [ ] `rule_key` coincide con el parámetro
- [ ] Todos los campos principales están presentes

---

### ✅ 2. `list_active_rules`
**Propósito**: Listar reglas activas

**Comando**:
```bash
list_active_rules(language="python", page_size=10)
```

**Resultado Esperado**:
```json
{
  "success": true,
  "language": "python",
  "rules": [
    {
      "key": "python:S1116",
      "name": "Unused imports should be removed",
      "language": "python",
      "type": "CODE_SMELL",
      "severity": "MAJOR",
      "status": "READY",
      "tags": ["unused", "clean-code"]
    }
  ],
  "total": 10,
  "total_available": 245
}
```

**Verificación**:
- [ ] `success` es `true`
- [ ] `language` coincide con el parámetro
- [ ] `total` no excede `page_size`
- [ ] `total_available` >= `total`

---

### ✅ 3. `search_rules_by_language`
**Propósito**: Buscar reglas por lenguaje

**Comando**:
```bash
search_rules_by_language(language="python", rule_type="CODE_SMELL")
```

**Resultado Esperado**:
```json
{
  "success": true,
  "language": "python",
  "rules_by_type": {
    "CODE_SMELL": [
      {
        "key": "python:S1116",
        "name": "Unused imports should be removed",
        "severity": "MAJOR"
      }
    ],
    "BUG": [],
    "VULNERABILITY": [],
    "SECURITY_HOTSPOT": []
  },
  "total": 1,
  "total_available": 156
}
```

**Verificación**:
- [ ] `success` es `true`
- [ ] `language` coincide con el parámetro
- [ ] Las reglas están agrupadas por tipo
- [ ] `total` coincide con la suma de reglas por tipo

---

## 🔧 Sistema (3 comandos)

### ✅ 1. `get_sonarqube_version`
**Propósito**: Obtener versión del servidor

**Comando**:
```bash
get_sonarqube_version
```

**Resultado Esperado**:
```
Conectado a SonarQube versión: 9.9.0.65466
```

**Verificación**:
- [ ] El mensaje contiene el número de versión
- [ ] No hay errores de conexión

---

### ✅ 2. `get_sonarqube_health_status`
**Propósito**: Obtener estado de salud del servidor

**Comando**:
```bash
get_sonarqube_health_status
```

**Resultado Esperado**:
```json
{
  "success": true,
  "status": "GREEN",
  "version": "9.9.0.65466",
  "healthy": true,
  "causes": []
}
```

**Verificación**:
- [ ] `success` es `true`
- [ ] `status` es uno de ["GREEN", "YELLOW", "RED"]
- [ ] `healthy` coincide con el estado
- [ ] `version` está presente

---

### ✅ 3. `list_sonarqube_plugins`
**Propósito**: Listar plugins instalados

**Comando**:
```bash
list_sonarqube_plugins
```

**Resultado Esperado**:
```json
{
  "success": true,
  "total_plugins": 15,
  "language_analyzers": [
    {
      "key": "python",
      "name": "Python Code Quality and Security",
      "version": "4.8.0.32292",
      "description": "Analyzes Python code",
      "license": "LGPL-3.0"
    }
  ],
  "other_plugins": [
    {
      "key": "git",
      "name": "Git",
      "version": "1.15.0.721",
      "description": "Git integration",
      "license": "LGPL-3.0"
    }
  ],
  "total_language_analyzers": 8,
  "total_other_plugins": 7
}
```

**Verificación**:
- [ ] `success` es `true`
- [ ] `total_plugins` = `total_language_analyzers` + `total_other_plugins`
- [ ] Los plugins están correctamente categorizados

---

## ❌ Pruebas de Error y Validación

### 📊 Proyectos - Casos de Error

#### 1. Proyecto no encontrado
```bash
get_project_quality_metrics(project_name="proyecto-inexistente")
```
**Resultado Esperado**:
```json
{
  "success": false,
  "error": "Proyecto 'proyecto-inexistente' no encontrado en el caché"
}
```

#### 2. Parámetro vacío
```bash
search_projects_by_name(search_term="")
```
**Resultado Esperado**:
```json
{
  "success": false,
  "error": "Debe proporcionar un término de búsqueda"
}
```

---

### 🐛 Issues - Casos de Error

#### 1. Severidad inválida
```bash
list_sonarqube_issues_by_severity(project_name="family-points", severity="INVALID")
```
**Resultado Esperado**:
```json
{
  "success": false,
  "error": "Severidad inválida. Use: BLOCKER, CRITICAL, MAJOR, MINOR, INFO",
  "issues": [],
  "total": 0
}
```

#### 2. Issue key no encontrado
```bash
get_sonarqube_issue_details(issue_key="INVALID_KEY")
```
**Resultado Esperado**:
```json
{
  "success": false,
  "error": "Issue 'INVALID_KEY' no encontrado"
}
```

#### 3. Transición inválida
```bash
change_sonarqube_issue_status(issue_key="AXZx1234", transition="invalid_transition")
```
**Resultado Esperado**:
```json
{
  "success": false,
  "error": "Transición inválida. Use: confirm, unconfirm, resolve, reopen, falsepositive, wontfix"
}
```

---

### 🌿 Branches - Casos de Error

#### 1. Branch no encontrado
```bash
get_branch_metrics(project_name="family-points", branch_name="branch-inexistente")
```
**Resultado Esperado**:
```json
{
  "success": false,
  "error": "No se pudieron obtener las métricas del branch"
}
```

#### 2. Parámetros vacíos
```bash
compare_branches(project_name="family-points", base_branch="", compare_branch="")
```
**Resultado Esperado**:
```json
{
  "success": false,
  "error": "Debe especificar ambos branches para comparar"
}
```

---

### 📏 Reglas - Casos de Error

#### 1. Rule key vacío
```bash
get_rule_details(rule_key="")
```
**Resultado Esperado**:
```json
{
  "success": false,
  "error": "El rule_key no puede estar vacío"
}
```

#### 2. Lenguaje no especificado
```bash
search_rules_by_language(language="")
```
**Resultado Esperado**:
```json
{
  "success": false,
  "error": "Debe especificar un lenguaje"
}
```

---

## 🔄 Escenarios Integrados

### Escenario 1: Flujo Completo de Análisis de Proyecto

**Objetivo**: Realizar un análisis completo de un proyecto desde la lista hasta el reporte final.

**Pasos**:
1. Listar todos los proyectos
2. Obtener métricas de calidad
3. Verificar estado del Quality Gate
4. Listar issues críticos
5. Generar reporte resumido

**Ejecución**:
```bash
# 1. Listar proyectos
list_sonarqube_projects

# 2. Métricas de calidad
get_project_quality_metrics(project_name="family-points")

# 3. Estado Quality Gate
get_project_quality_gate_status(project_name="family-points")

# 4. Issues críticos
list_sonarqube_issues_by_severity(project_name="family-points", severity="CRITICAL")

# 5. Reporte resumido
get_project_summary_report(project_name="family-points")
```

**Verificación**:
- [ ] Todos los comandos ejecutan con éxito
- [ ] Los datos son consistentes entre comandos
- [ ] El reporte final integra toda la información

---

### Escenario 2: Gestión de Issues End-to-End

**Objetivo**: Gestionar el ciclo de vida completo de un issue.

**Pasos**:
1. Buscar issues por tipo
2. Obtener detalles de un issue específico
3. Añadir comentario
4. Cambiar estado
5. Verificar estadísticas

**Ejecución**:
```bash
# 1. Buscar bugs
list_sonarqube_issues_by_type(project_name="family-points", issue_type="BUG")

# 2. Detalles de un bug
get_sonarqube_issue_details(issue_key="AXZx5678")

# 3. Añadir comentario
add_comment_to_issue(issue_key="AXZx5678", comment="Revisar urgente en producción")

# 4. Confirmar issue
change_sonarqube_issue_status(issue_key="AXZx5678", transition="confirm")

# 5. Verificar estadísticas
get_sonarqube_issues_statistics(project_name="family-points")
```

**Verificación**:
- [ ] El issue se encuentra en los listados
- [ ] Los detalles son completos y precisos
- [ ] Las transiciones se aplican correctamente
- [ ] Las estadísticas reflejan los cambios

---

### Escenario 3: Análisis Comparativo de Branches

**Objetivo**: Comparar la calidad entre branches antes de un merge.

**Pasos**:
1. Listar branches disponibles
2. Obtener métricas del branch principal
3. Obtener métricas del branch de feature
4. Comparar branches
5. Analizar diferencias

**Ejecución**:
```bash
# 1. Listar branches
list_project_branches(project_name="family-points")

# 2. Métricas main
get_branch_metrics(project_name="family-points", branch_name="main")

# 3. Métricas feature
get_branch_metrics(project_name="family-points", branch_name="feature/new-auth")

# 4. Comparar branches
compare_branches(project_name="family-points", base_branch="main", compare_branch="feature/new-auth")
```

**Verificación**:
- [ ] Los branches se listan correctamente
- [ ] Las métricas se obtienen para ambos branches
- [ ] La comparación muestra diferencias significativas
- [ ] Las tendencias se calculan correctamente

---

## 📊 Métricas y Reportes

### Métricas de Ejecución

Durante la ejecución de las pruebas, registrar:

| Categoría | Comandos Totales | Éxitos | Fallos | Tiempo Promedio |
|-----------|------------------|--------|--------|-----------------|
| 📊 Proyectos | 12 | | | |
| 🐛 Issues | 9 | | | |
| 🌿 Branches | 3 | | | |
| 📏 Reglas | 3 | | | |
| 🔧 Sistema | 3 | | | |
| **Total** | **30** | | | |

### Reporte de Cobertura

- [ ] **Comandos Positivos**: 30/30 (100%)
- [ ] **Casos de Error**: 15/15 (100%)
- [ ] **Escenarios Integrados**: 3/3 (100%)
- [ ] **Validación de Parámetros**: 100%

### Checklist Final de Calidad

#### Funcionalidad
- [ ] Todos los comandos ejecutan correctamente
- [ ] Los parámetros se validan adecuadamente
- [ ] Los errores se manejan de forma consistente
- [ ] Las estructuras de retorno son correctas

#### Rendimiento
- [ ] Los tiempos de respuesta son aceptables (< 5s)
- [ ] El caché de proyectos funciona correctamente
- [ ] No hay fugas de memoria evidentes

#### Usabilidad
- [ ] Los mensajes de error son claros
- [ ] La documentación de comandos es precisa
- [ ] Los parámetros opcionales tienen valores por defecto razonables

#### Seguridad
- [ ] No se exponen credenciales en los logs
- [ ] Las validaciones de entrada son robustas
- [ ] Los permisos se verifican correctamente

---

## 🎯 Conclusión

Esta batería de pruebas proporciona una cobertura completa del MCP SonarQube Manager, verificando:

1. **Funcionalidad Completa**: Todos los 30 comandos disponibles
2. **Manejo de Errores**: Validación robusta de parámetros y casos límite
3. **Integración**: Flujos de trabajo realistas y escenarios combinados
4. **Calidad**: Verificación de estructuras de datos y consistencia

La ejecución exitosa de todas estas pruebas garantiza que el MCP está listo para producción y puede manejar los casos de uso más comunes en la gestión de calidad de código con SonarQube.

---

## 📝 Notas de Mantenimiento

- Actualizar los proyectos de prueba si cambian en SonarQube
- Revisar los tokens de autenticación periódicamente
- Verificar la compatibilidad con nuevas versiones de SonarQube
- Añadir nuevos comandos a esta batería de pruebas según se implementen

**Última Actualización**: 08/01/2026
**Versión del MCP**: 1.0.0
**Versión de SonarQube**: 9.9.0+