# 🎉 MCP SonarQube Manager

> **✅ VERSIÓN ESTABLE**: Sistema de integración completo con SonarQube mediante protocolo MCP.
> **Funcionalidades**: Análisis de código, gestión de issues, métricas de calidad, security hotspots y más.
> **Estado**: Listo para producción.

## 📋 Descripción

MCP SonarQube Manager es un servidor que implementa el **Model Context Protocol (MCP)** para integrar SonarQube con asistentes de IA como GitHub Copilot o Claude Desktop. 

Permite a tu asistente de IA acceder, analizar y gestionar la calidad de tu código en tiempo real, consultar métricas, revisar issues de seguridad y explicar reglas de codificación sin salir de tu entorno de desarrollo.

## ✨ Características Principales

- **🔍 Análisis de Proyectos**: Métricas completas (coverage, bugs, code smells), Quality Gates, y comparativas históricas.
- **🛡️ Seguridad**: Gestión de Vulnerabilidades y Security Hotspots.
- **🐛 Gestión de Issues**: Listado, filtrado, asignación y resolución de incidencias.
- **📏 Reglas de Calidad**: Consulta detallada de reglas activas y explicaciones de "por qué es un problema".
- **🌿 Soporte Multirama**: Análisis y comparación entre diferentes ramas del proyecto.

## 🛠️ Herramientas Disponibles

El servidor expone las siguientes herramientas (tools) para el asistente de IA:

### 📊 Proyectos
| Herramienta | Descripción |
|-------------|-------------|
| `list_sonarqube_projects` | Lista todos los proyectos disponibles. |
| `get_project_quality_metrics` | Obtiene métricas clave (bugs, coverage, code smells, deuda técnica). |
| `get_project_quality_gate_status` | Verifica si el proyecto pasa los criterios de calidad (Quality Gate). |
| `get_project_details` | Información detallada del proyecto y último análisis. |
| `get_project_analysis_history` | Historial de análisis previos y eventos. |
| `compare_project_metrics_with_previous` | Compara métricas actuales con el análisis anterior (tendencias). |
| `get_project_duplication_metrics` | Analiza bloques y líneas de código duplicado. |
| `get_project_complexity_metrics` | Obtiene complejidad ciclomática y cognitiva. |
| `get_project_summary_report` | Genera un reporte ejecutivo completo del estado del proyecto. |
| `search_projects_by_name` | Busca proyectos por nombre parcial. |
| `update_projects_cache` | Fuerza una actualización del caché de proyectos local. |

### 🛡️ Seguridad
| Herramienta | Descripción |
|-------------|-------------|
| `get_project_security_hotspots` | Lista puntos críticos de seguridad que requieren revisión manual. |
| `get_project_security_issues` | Lista vulnerabilidades confirmadas en el proyecto. |

### 🐛 Issues (Incidencias)
| Herramienta | Descripción |
|-------------|-------------|
| `list_sonarqube_issues_by_severity` | Filtra issues por severidad (BLOCKER, CRITICAL, MAJOR, etc.). |
| `list_sonarqube_issues_by_type` | Filtra por tipo (BUG, VULNERABILITY, CODE_SMELL). |
| `search_issues_by_file` | Encuentra issues en un archivo específico. |
| `get_sonarqube_issue_details` | Detalles completos de una incidencia específica. |
| `get_sonarqube_issues_statistics` | Resumen estadístico de issues por tipo y severidad. |
| `add_comment_to_issue` | Añade un comentario a una incidencia. |
| `assign_issue_to_user` | Asigna una incidencia a un usuario de SonarQube. |
| `change_sonarqube_issue_status` | Cambia el estado (ej. de OPEN a RESOLVED, FALSE POSITIVE). |
| `bulk_resolve_issues` | Resuelve múltiples incidencias simultáneamente. |

### 🌿 Ramas (Branches)
| Herramienta | Descripción |
|-------------|-------------|
| `list_project_branches` | Lista todas las ramas analizadas de un proyecto. |
| `get_branch_metrics` | Obtiene métricas específicas para una rama. |
| `compare_branches` | Compara métricas entre dos ramas (ej. `feature` vs `main`). |

### 📏 Reglas y Sistema
| Herramienta | Descripción |
|-------------|-------------|
| `get_rule_details` | Explicación detallada de una regla, incluyendo ejemplos de código "Noncompliant" vs "Compliant". |
| `list_active_rules` | Lista reglas activas en el perfil de calidad. |
| `search_rules_by_language` | Busca reglas específicas por lenguaje (Python, TS, Java, etc.). |
| `list_sonarqube_plugins` | Lista plugins instalados en el servidor. |
| `get_sonarqube_health_status` | Verifica el estado de salud del servidor SonarQube. |
| `get_sonarqube_version` | Obtiene la versión del servidor. |

## 📦 Instalación

### Requisitos
- Python 3.10 o superior
- Acceso a un servidor SonarQube (Token de usuario)

### 1. Clonar repositorio
```bash
git clone <url-del-repositorio>
cd mcp-py-sonarqube
```

### 2. Crear entorno virtual
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate   # Windows
```

### 3. Instalar dependencias
```bash
pip install -r requirements.txt
```

## ⚙️ Configuración

### Variables de Entorno

Crea un archivo `.env` en la raíz del proyecto basándote en `.env.example`:

```bash
cp .env.example .env
```

Configura las siguientes variables:

```ini
# URL de tu servidor SonarQube
SONARQUBE_SERVER_URL=http://localhost:9000

# Token de autenticación (Generar en: My Account > Security > Tokens)
SONARQUBE_TOKEN=tu_token_aqui_squ_...
```

> **Nota**: El servidor MCP leerá automáticamente estas variables del archivo `.env`. No es necesario exponerlas en la configuración del cliente MCP si usas el entorno virtual configurado.

## 🔌 Integración con Clientes MCP

### VS Code (GitHub Copilot)

Edita tu archivo de configuración de MCP:
- **Linux/Mac**: `~/.config/Code/User/globalStorage/github.copilot-chat/config/mcp.json`
- **Windows**: `%APPDATA%\Code\User\globalStorage\github.copilot-chat\config\mcp.json`

Añade el servidor a la lista `mcpServers`. Como el entorno está configurado en el `.env` del proyecto, la configuración es muy limpia:

```json
{
  "mcpServers": {
    "sonarqube": {
      "command": "/ruta/absoluta/a/mcp-py-sonarqube/venv/bin/python",
      "args": ["/ruta/absoluta/a/mcp-py-sonarqube/src/main.py"]
    }
  }
}
```

> **Importante**: Usa siempre rutas absolutas para el ejecutable de Python (dentro del venv) y para el script `main.py`.

### Claude Desktop

Edita el archivo de configuración:
- **Mac**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`

```json
{
  "mcpServers": {
    "sonarqube": {
      "command": "/ruta/absoluta/a/mcp-py-sonarqube/venv/bin/python",
      "args": ["/ruta/absoluta/a/mcp-py-sonarqube/src/main.py"]
    }
  }
}
```

## 🚀 Ejemplos de Uso

Una vez conectado, puedes preguntar a tu asistente cosas como:

- *"¿Cuál es el estado de calidad del proyecto 'backend-api'?"*
- *"Lista los security hotspots del proyecto 'frontend' que debo revisar."*
- *"¿Hay alguna issue crítica en el archivo `auth.service.ts`?"*
- *"Explícame por qué falla la regla 'python:S1192' y dame un ejemplo de cómo corregirla."*
- *"Asigna el issue #AX7... al usuario 'dev_senior'."*
- *"Compara la cobertura de la rama 'feature/login' con 'main'."*

## 🏗️ Estructura del Proyecto

```
mcp-py-sonarqube/
├── src/
│   ├── main.py              # Punto de entrada del servidor
│   ├── config.py            # Cliente SonarQube extendido
│   ├── cache.py             # Gestión de caché de proyectos
│   └── tools/               # Módulos de herramientas
│       ├── projects.py      # Métricas y proyectos
│       ├── issues.py        # Gestión de incidencias
│       ├── rules.py         # Reglas de calidad
│       ├── branches.py      # Gestión de ramas
│       └── system.py        # Info del sistema
├── .env                     # Configuración local (no commitear)
├── requirements.txt         # Dependencias
└── README.md                # Documentación
```

## 🤝 Contribución

Las contribuciones son bienvenidas. Por favor, abre un issue primero para discutir qué te gustaría cambiar.

## 📝 Licencia

Este proyecto está licenciado bajo términos de uso **no comercial**.
- ✅ Uso personal y educativo permitido.
- ❌ Uso comercial o redistribución prohibida sin autorización.

---
**Desarrollado con FastMCP y Python SonarQube API**
