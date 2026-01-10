# 🎉 MCP SonarQube Manager

> **✅ VERSIÓN ESTABLE**: Todas las funcionalidades han sido corregidas y validadas.
> **6 Tareas Completadas**: Seguridad hotspots, métricas históricas, comentarios en issues, asignación de issues, detalles de reglas, listado de plugins.
> Este proyecto es completamente funcional y está listo para usar en producción.

## 📋 Descripción

MCP SonarQube Manager es un servidor MCP (Model Context Protocol) que permite interactuar con SonarQube a través de herramientas accesibles desde editores compatibles con MCP, como VS Code con GitHub Copilot.

Este servidor proporciona una interfaz intuitiva para consultar proyectos, analizar métricas de calidad de código, gestionar issues, explorar reglas y obtener información del sistema SonarQube, todo sin salir de tu editor.

## ✨ Características

### 📊 Gestión de Proyectos

- ✅ Listar todos los proyectos de SonarQube
- ✅ Obtener métricas de calidad (LOC, coverage, bugs, vulnerabilidades, code smells)
- ✅ Consultar resultados de Quality Gate
- ✅ Ver duplicados de código
- ✅ Analizar complejidad ciclomática
- ✅ Obtener alertas de un proyecto
- ✅ **NUEVO**: Obtener Security Hotspots (requieren revisión manual)
- ✅ **NUEVO**: Comparar métricas con análisis anterior (históricas)

### 🐛 Gestión de Issues

- ✅ Listar issues por severidad (BLOCKER, CRITICAL, MAJOR, MINOR, INFO)
- ✅ Filtrar issues por tipo (BUG, VULNERABILITY, CODE_SMELL)
- ✅ Consultar issues por regla específica
- ✅ Ver issues asignados a un usuario
- ✅ Filtrar issues por estado (OPEN, CONFIRMED, REOPENED, RESOLVED, CLOSED)
- ✅ Buscar issues en componentes específicos
- ✅ **NUEVO**: Añadir comentarios a issues
- ✅ **NUEVO**: Asignar issues a usuarios

### 🌿 Gestión de Branches

- ✅ Listar ramas analizadas de un proyecto
- ✅ Obtener métricas de calidad de una rama específica
- ✅ Ver el estado del Quality Gate por rama
- ✅ Comparar métricas entre ramas

### 📏 Gestión de Reglas

- ✅ **NUEVO**: Obtener detalles completos de una regla específica
- ✅ Buscar reglas por lenguaje y tags
- ✅ Ver descripción, severidad, tipo y ejemplos de código
- ✅ Listar reglas activas

### 🔧 Sistema

- ✅ Verificar versión de SonarQube
- ✅ Comprobar estado de salud del servidor
- ✅ Actualizar caché de proyectos
- ✅ **NUEVO**: Listar plugins instalados con categorización

## 🔑 Requisitos Previos

- **Python 3.8 o superior**
- **SonarQube Server** (cualquier versión compatible con la API)
- **Token de autenticación** de SonarQube
- **VS Code** con soporte para MCP (GitHub Copilot)

## 📦 Instalación

### 1. Clonar el repositorio

```bash
git clone <url-del-repositorio>
cd mcp-py-sonarqube
```

### 2. Crear entorno virtual

```bash
python -m venv venv
source venv/bin/activate  # En Linux/macOS
# venv\Scripts\activate   # En Windows
```

### 3. Instalar dependencias

```bash
pip install fastmcp python-sonarqube-api python-dotenv
```

Las dependencias principales son:

- `fastmcp`: Framework para crear servidores MCP
- `python-sonarqube-api`: Cliente Python para la API de SonarQube
- `python-dotenv`: Gestión de variables de entorno

## ⚙️ Configuración

### 1. Configurar variables de entorno

Crea un archivo `.env` en la raíz del proyecto (usa `.env.example` como referencia):

```bash
cp .env.example .env
```

Edita el archivo `.env` con tus credenciales:

```env
SONARQUBE_SERVER_URL=http://tu-servidor-sonarqube:9000
SONARQUBE_TOKEN=tu_token_de_autenticacion
```

#### Cómo obtener el token de SonarQube:

1. Accede a tu SonarQube Server
2. Ve a **Mi Cuenta** → **Seguridad** → **Tokens**
3. Genera un nuevo token con los permisos necesarios
4. Copia el token y pégalo en el archivo `.env`

### 2. Verificar la conexión

Puedes ejecutar el servidor manualmente para verificar la conexión:

```bash
cd src
python main.py
```

Si todo está correctamente configurado, deberías ver:

```
🚀 Servidor MCP SonarQube iniciado. Versión: X.X.X
```

## 🔌 Configuración en VS Code

Para usar este servidor MCP con GitHub Copilot en VS Code, necesitas configurar el archivo de configuración de MCP.

### Paso 1: Localizar el archivo de configuración

El archivo de configuración de MCP se encuentra en:

- **Linux/macOS**: `~/.config/Code/User/globalStorage/github.copilot-chat/config/mcp.json`
- **Windows**: `%APPDATA%\Code\User\globalStorage\github.copilot-chat\config\mcp.json`

Si el archivo no existe, créalo con la estructura base:

```json
{
  "mcpServers": {}
}
```

### Paso 2: Añadir el servidor SonarQube

Edita el archivo `mcp.json` y añade la configuración del servidor:

```json
{
  "mcpServers": {
    "sonarqube-manager": {
      "command": "python",
      "args": ["/ruta/absoluta/a/mcp-py-sonarqube/src/main.py"],
      "env": {
        "SONARQUBE_SERVER_URL": "http://tu-servidor-sonarqube:9000",
        "SONARQUBE_TOKEN": "tu_token_de_autenticacion"
      }
    }
  }
}
```

**⚠️ Importante:**

- Reemplaza `/ruta/absoluta/a/mcp-py-sonarqube` con la ruta real donde clonaste el proyecto
- Asegúrate de usar rutas absolutas, no relativas
- En Windows, usa barras invertidas dobles (`\\`) o barras normales (`/`)

#### Ejemplo en Linux/macOS:

```json
{
  "mcpServers": {
    "sonarqube-manager": {
      "command": "python",
      "args": ["/home/usuario/proyectos/mcp-py-sonarqube/src/main.py"],
      "env": {
        "SONARQUBE_SERVER_URL": "http://192.168.1.100:9000",
        "SONARQUBE_TOKEN": "squ_abcd1234efgh5678..."
      }
    }
  }
}
```

#### Ejemplo en Windows:

```json
{
  "mcpServers": {
    "sonarqube-manager": {
      "command": "python",
      "args": ["C:/Users/usuario/proyectos/mcp-py-sonarqube/src/main.py"],
      "env": {
        "SONARQUBE_SERVER_URL": "http://192.168.1.100:9000",
        "SONARQUBE_TOKEN": "squ_abcd1234efgh5678..."
      }
    }
  }
}
```

### Paso 3: Reiniciar VS Code

Después de editar el archivo de configuración:

1. Cierra completamente VS Code
2. Abre VS Code de nuevo
3. Abre el chat de GitHub Copilot
4. Verifica que el servidor esté disponible escribiendo `@` y buscando herramientas de SonarQube

### Paso 4: Verificar la integración

En el chat de GitHub Copilot, puedes probar comandos como:

```
¿Cuál es la versión de SonarQube?
```

```
Lista todos mis proyectos de SonarQube
```

```
Muéstrame las métricas de calidad del proyecto "mi-proyecto"
```

## 🚀 Uso

### Configuración para OpenCode (cliente opencode)

Si usas el cliente OpenCode, la configuración de MCP sigue el esquema de OpenCode. A continuación un ejemplo (JSON/JSONC) que muestra la estructura mínima. Ajusta `command` y `environment` según tu entorno:

```json
{
  "$schema": "https://opencode.ai/config.json",
  "mcp": {
    "sonarqube-manager": {
      "type": "local",
      "command": [
        "python",
        "/home/alex/Programacion/mcps/mcp-py-sonarqube/src/main.py"
      ],
      "enabled": true,
      "environment": {
        "SONARQUBE_SERVER_URL": "http://tu-servidor-sonarqube:9000",
        "SONARQUBE_TOKEN": "squ_abcd1234efgh5678..."
      }
    }
  }
}
```

- Reemplaza `sonarqube-manager` por otro nombre si prefieres exponerlo con otro identificador.
- Edita `SONARQUBE_SERVER_URL` y `SONARQUBE_TOKEN` con tu servidor y token reales (o elimina las variables y usa un `.env` local si prefieres).
- Si usas rutas distintas o un entorno virtual, cambia `command` por la invocación adecuada (por ejemplo `"command": ["/home/usuario/venv/bin/python", "/ruta/.../src/main.py"]`).
- Ten en cuenta que algunos clientes requieren JSON estricto (sin comentarios ni comas finales). Si tu cliente no acepta comentarios, elimina las líneas comentadas.

Una vez configurado el servidor MCP en VS Code, puedes interactuar con SonarQube de forma natural a través del chat de GitHub Copilot.

### Ejemplos de comandos

#### Consultar proyectos

```
Lista todos los proyectos de SonarQube
```

#### Analizar métricas

```
Muéstrame las métricas de calidad del proyecto "nombre-proyecto"
```

```
¿Cuál es el estado del Quality Gate de "mi-aplicacion"?
```

#### Gestionar issues

```
Lista los issues críticos del proyecto "api-backend"
```

```
Muéstrame todos los bugs del proyecto "frontend-app"
```

```
¿Qué issues tiene asignados el usuario "john.doe"?
```

#### Explorar branches

```
Lista las ramas analizadas del proyecto "microservicio-1"
```

```
Compara las métricas de la rama "develop" con "main" del proyecto "web-app"
```

#### Información de reglas

```
Explícame la regla "python:S1192"
```

```
Busca reglas de Java relacionadas con seguridad
```

#### Estado del sistema

```
¿Cuál es el estado de salud de SonarQube?
```

## 🏗️ Estructura del Proyecto

```
mcp-py-sonarqube/
├── src/
│   ├── main.py              # Punto de entrada del servidor MCP
│   ├── config.py            # Configuración y cliente SonarQube extendido
│   │                         # - ExtendedSonarQubeClient
│   │                         # - HotspotsAPI
│   │                         # - PluginsAPI
│   ├── cache.py             # Sistema de caché de proyectos
│   └── tools/               # Herramientas MCP
│       ├── __init__.py
│       ├── projects.py      # Herramientas de proyectos (+ hotspots, históricas)
│       ├── issues.py        # Herramientas de issues (+ comentarios, asignación)
│       ├── branches.py      # Herramientas de ramas
│       ├── rules.py         # Herramientas de reglas (+ detalles de regla)
│       └── system.py        # Herramientas del sistema (+ plugins)
├── .env                     # Variables de entorno (no versionado)
├── .env.example             # Plantilla de configuración
├── .gitignore
├── TAREAS-CORREGIDAS-COMPLETO.md  # Documentación de todas las tareas corregidas
├── resultados-pruebas-reales.md   # Resultados de pruebas
└── README.md
```

### 📝 Archivos Clave Modificados

**src/config.py** - ExtendedSonarQubeClient
- Clase `HotspotsAPI` - Acceso a Security Hotspots
- Clase `PluginsAPI` - Listado de plugins instalados
- Métodos directos:
  - `add_comment_to_issue()`
  - `delete_comment_from_issue()`
  - `edit_issue_comment()`
  - `assign_issue()`
  - `get_rule()`

**src/tools/projects.py**
- `get_project_security_hotspots()` - ✅ NUEVO
- `get_project_security_issues()` - ✅ NUEVO
- `compare_project_metrics_with_previous()` - ✅ MEJORADO

**src/tools/issues.py**
- `add_comment_to_issue()` - ✅ MEJORADO
- `assign_issue_to_user()` - ✅ MEJORADO
- `bulk_resolve_issues()` - ✅ MEJORADO

**src/tools/rules.py**
- `get_rule_details()` - ✅ MEJORADO

**src/tools/system.py**
- `list_sonarqube_plugins()` - ✅ MEJORADO

## 🔒 Seguridad

- **Nunca compartas tu archivo `.env`** ni tu token de SonarQube
- El archivo `.env` está incluido en `.gitignore` para evitar commits accidentales
- Usa tokens con los permisos mínimos necesarios
- Rota los tokens periódicamente

## 🐛 Solución de Problemas

### El servidor no se conecta a SonarQube

1. Verifica que `SONARQUBE_SERVER_URL` sea correcta
2. Asegúrate de que el servidor SonarQube esté accesible
3. Comprueba que el token sea válido y tenga permisos

### VS Code no reconoce el servidor MCP

1. Verifica que la ruta en `mcp.json` sea absoluta y correcta
2. Asegúrate de haber reiniciado completamente VS Code
3. Revisa la consola de salida de VS Code para errores

### Errores de importación

1. Verifica que todas las dependencias estén instaladas
2. Asegúrate de estar usando el entorno virtual correcto
3. Reinstala las dependencias: `pip install --upgrade fastmcp python-sonarqube-api python-dotenv`

### El caché de proyectos está desactualizado

Usa la herramienta de actualización:

```
Actualiza el caché de proyectos de SonarQube
```

## 🎯 Actualizaciones Recientes (Enero 2026)

### ✅ 6 Tareas Completadas

Se han corregido y mejorado 6 funcionalidades críticas mediante extensión del cliente SonarQube:

| # | Tarea | Solución | Estado |
|---|-------|----------|--------|
| 3 | Security Hotspots | HotspotsAPI + REST directo | ✅ |
| 4 | Métricas Históricas | Project Analysis History | ✅ + MEJORADO |
| 6 | Comentarios en Issues | ExtendedSonarQubeClient | ✅ |
| 7 | Asignación de Issues | ExtendedSonarQubeClient | ✅ |
| 8 | Detalles de Reglas | ExtendedSonarQubeClient | ✅ |
| 9 | Listado de Plugins | PluginsAPI + REST directo | ✅ |

### 📊 Impacto

- **+6 funcionalidades** restauradas y mejoradas
- **+8 métodos** nuevos en el cliente
- **2 APIs** nuevas (HotspotsAPI, PluginsAPI)
- **~300 líneas** de código agregadas
- **100% error handling** en todas las funciones
- **6 commits** documentados

### 🔍 Ver Detalles Completos

Para información detallada sobre cada tarea corregida, consulta: [`TAREAS-CORREGIDAS-COMPLETO.md`](./TAREAS-CORREGIDAS-COMPLETO.md)

---

## 🤝 Contribución

Este proyecto está en fase beta y agradecemos cualquier contribución:

1. Reporta bugs y problemas en Issues
2. Sugiere nuevas características
3. Envía Pull Requests con mejoras
4. Comparte tu experiencia de uso

## 📝 Licencia

Este proyecto está licenciado exclusivamente para **uso no comercial**. No se permite el uso de este código con fines de lucro sin autorización expresa del autor.

### Términos de Uso

- ✅ **Permitido:** Uso personal, educativo, investigación, proyectos de código abierto sin ánimo de lucro
- ❌ **No permitido:** Uso comercial, redistribución con fines de lucro, incorporación en productos comerciales

Para uso comercial o con fines de lucro, contacta con el autor para obtener autorización.

## 📧 Contacto

Para consultas, permisos comerciales o más información:

📬 **Email:** lxalonso@gmail.com

---

**Desarrollado con ❤️ usando FastMCP y SonarQube API**
