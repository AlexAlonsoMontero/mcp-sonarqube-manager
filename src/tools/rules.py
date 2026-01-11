from fastmcp import FastMCP

from config import sonar


def _register_active_rules_tool(mcp: FastMCP):
    """Registra herramienta para listar reglas activas"""
    
    @mcp.tool()
    def list_active_rules(language: str = "", page_size: int = 50) -> dict:
        """
        Lista las reglas activas en el servidor.
        
        Opcionalmente filtra por lenguaje (java, python, js, etc.).
        """
        try:
            params = {
                "activation": "true",
                "ps": page_size
            }
            
            if language and language.strip():
                params["languages"] = language.lower()
            
            rules = sonar.rules.search_rules(**params)
            
            if not rules or 'rules' not in rules:
                return {
                    "success": False,
                    "error": "No se pudieron obtener las reglas"
                }
            
            rules_list = []
            for rule in rules['rules']:
                rules_list.append({
                    "key": rule.get('key', 'N/A'),
                    "name": rule.get('name', 'N/A'),
                    "language": rule.get('lang', 'N/A'),
                    "type": rule.get('type', 'N/A'),
                    "severity": rule.get('severity', 'N/A'),
                    "status": rule.get('status', 'N/A'),
                    "tags": rule.get('tags', [])
                })
            
            return {
                "success": True,
                "language": language if language else "all",
                "rules": rules_list,
                "total": len(rules_list),
                "total_available": rules.get('total', len(rules_list))
            }
        except Exception as e:
            return {
                "success": False,
                "error": f"Error al listar reglas: {str(e)}"
            }


def _register_search_by_language_tool(mcp: FastMCP):
    """Registra herramienta para buscar reglas por lenguaje"""
    
    @mcp.tool()
    def search_rules_by_language(language: str, rule_type: str = "") -> dict:
        """
        Busca reglas por lenguaje de programación.
        
        Lenguajes comunes: java, python, js, ts, go, php, cs, kotlin, etc.
        Tipos opcionales: BUG, VULNERABILITY, CODE_SMELL, SECURITY_HOTSPOT
        """
        if not language or not language.strip():
            return {
                "success": False,
                "error": "Debe especificar un lenguaje"
            }
        
        try:
            params = {
                "languages": language.lower(),
                "ps": 100
            }
            
            if rule_type and rule_type.strip():
                valid_types = ["BUG", "VULNERABILITY", "CODE_SMELL", "SECURITY_HOTSPOT"]
                type_upper = rule_type.upper()
                
                if type_upper in valid_types:
                    params["types"] = type_upper
            
            rules = sonar.rules.search_rules(**params)
            
            if not rules or 'rules' not in rules:
                return {
                    "success": False,
                    "error": "No se pudieron obtener las reglas"
                }
            
            # Agrupar por tipo
            rules_by_type = {}
            for rule in rules['rules']:
                rule_type_key = rule.get('type', 'UNKNOWN')
                if rule_type_key not in rules_by_type:
                    rules_by_type[rule_type_key] = []
                
                rules_by_type[rule_type_key].append({
                    "key": rule.get('key', 'N/A'),
                    "name": rule.get('name', 'N/A'),
                    "severity": rule.get('severity', 'N/A')
                })
            
            return {
                "success": True,
                "language": language,
                "rules_by_type": rules_by_type,
                "total": len(rules['rules']),
                "total_available": rules.get('total', len(rules['rules']))
            }
        except Exception as e:
            return {
                "success": False,
                "error": f"Error al buscar reglas: {str(e)}"
            }


def _register_rule_search_tools(mcp: FastMCP):
    """Registra herramientas de búsqueda de reglas"""
    _register_active_rules_tool(mcp)
    _register_search_by_language_tool(mcp)


def _register_rule_detail_tool(mcp: FastMCP):
    """Registra herramienta para obtener detalles de una regla"""
    
    @mcp.tool()
    def get_rule_details(rule_key: str) -> dict:
        """
        Obtiene la explicación completa de una regla.
        
        Muestra qué hace la regla, por qué es importante, ejemplos de código
        incorrecto y correcto, y cómo solucionarlo.
        """
        if not rule_key or not rule_key.strip():
            return {
                "success": False,
                "error": "El rule_key no puede estar vacío"
            }
        
        try:
            # Usar el método extendido del cliente SonarQube
            result = sonar.get_rule(key=rule_key)
            
            # Verificar si hay error en la respuesta
            if isinstance(result, dict) and 'errors' in result:
                return {
                    "success": False,
                    "error": f"Error del servidor: {result['errors']}"
                }
            
            # Extraer la regla del resultado
            if not result or 'rule' not in result:
                return {
                    "success": False,
                    "error": f"Regla '{rule_key}' no encontrada"
                }
            
            rule = result['rule']
            
            return {
                "success": True,
                "rule": {
                    "key": rule.get('key', 'N/A'),
                    "name": rule.get('name', 'N/A'),
                    "type": rule.get('type', 'N/A'),
                    "severity": rule.get('severity', 'N/A'),
                    "status": rule.get('status', 'N/A'),
                    "language": rule.get('lang', 'N/A'),
                    "description": rule.get('htmlDesc', rule.get('mdDesc', 'N/A')),
                    "tags": rule.get('tags', []),
                    "debt_remediation": rule.get('defaultDebtRemFnType', 'N/A'),
                    "effort": rule.get('gapDescription', 'N/A')
                }
            }
        except Exception as e:
            return {
                "success": False,
                "error": f"Error al obtener regla: {str(e)}"
            }


def _register_rule_details_tools(mcp: FastMCP):
    """Registra herramientas de detalles de reglas"""
    _register_rule_detail_tool(mcp)


def register_rule_tools(mcp: FastMCP):
    """Registra las herramientas relacionadas con reglas"""
    _register_rule_search_tools(mcp)
    _register_rule_details_tools(mcp)
