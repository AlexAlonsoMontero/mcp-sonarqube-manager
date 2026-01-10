# 🎯 PLAN CRÍTICO - mcp-sonarqube-manager (Optimizado para IA)

## 📊 Resumen

- **Proyecto:** mcp-sonarqube-manager
- **Issues Críticos:** 12
- **Tiempo:** 5-6 horas
- **Formato:** Compacto para consumo por IA

---

## ⚡ GRUPO 1A: REFACTORIZAR COMPLEJIDAD COGNITIVA

## TERMINADA

### Issue 1: src/tools/projects.py:8 t

**Problema:** Complejidad 198 → Reducir a 15
**Solución:** Dividir `register_project_tools()` en 3 funciones:

- `_register_project_listing_tools()` - list, search, update
- `_register_project_metrics_tools()` - metrics, gate, duplication, complexity
- `_register_project_analysis_tools()` - details, history, comparison, summary

**Cambios:** Mover bloques de código a funciones nuevas, mantener estructura @mcp.tool()

---

## TERMINADA

### Issue 2: src/tools/issues.py:7

**Problema:** Complejidad 93 → Reducir a 15
**Solución:** Dividir `register_issue_tools()` en 2 funciones:

- `_register_issue_listing_tools()` - list by severity/type, search by file
- `_register_issue_management_tools()` - details, statistics, comments, assignments, status

---

### Issue 3: src/tools/branches.py:7

**Problema:** Complejidad 63 → Reducir a 15
**Solución:** Dividir `register_branch_tools()` en 2 funciones:

- `_register_branch_listing_tools()` - list branches, get metrics
- `_register_branch_comparison_tools()` - compare branches

---

### Issue 4: src/tools/rules.py:6

**Problema:** Complejidad 42 → Reducir a 15
**Solución:** Dividir `register_rule_tools()` en 2 funciones:

- `_register_rule_search_tools()` - search by language, list active
- `_register_rule_details_tools()` - get details

---

### Issue 5: src/tools/system.py:6

**Problema:** Complejidad 16 → Reducir a 15 (casi listo)
**Solución:** Extraer 1 función helper:

- `_get_server_info()` - consolidar llamadas a server

---

## 🛡️ GRUPO 1B: EXCEPCIONES GENÉRICAS

### Issues 6-8: Especificar excepciones

| Archivo               | Línea | Cambio                                       |
| --------------------- | ----- | -------------------------------------------- |
| src/tools/projects.py | 395   | `except:` → `except Exception:` + log        |
| src/tools/projects.py | 202   | `except:` → `except (ValueError, KeyError):` |
| src/tools/projects.py | 574   | `except:` → `except (ValueError, KeyError):` |
| src/tools/projects.py | 582   | `except:` → `except (ValueError, KeyError):` |
| src/tools/issues.py   | 474   | `except:` → `except Exception:` + log        |
| src/tools/system.py   | ?     | `except:` → `except Exception:` + log        |

**Patrón a usar:**

```python
except (ValueError, KeyError) as e:
    return {"success": False, "error": f"Error: {str(e)}"}
except Exception as e:
    logger.error(f"Unexpected error: {e}")
    return {"success": False, "error": "Internal error"}
```

---

## 🚀 GRUPO 2A: CONDICIONALES ANIDADAS

### Issues 9-11: src/tools/branches.py:201

**Problema:** Expresiones condicionales anidadas
**Solución:** Extraer a variable intermedia

```python
# ANTES:
if a and (b or (c and d)):

# DESPUÉS:
is_condition_met = a and (b or (c and d))
if is_condition_met:
```

---

## 🐍 GRUPO 2B: TESTS Y CÓDIGO

### Issue 12: tests/test_core_functionality.py:213

**Problema:** Floating point comparison
**Solución:** Usar `math.isclose(a, b, rel_tol=1e-9)`

### Issue 13: tests/test_core_functionality.py:286

**Problema:** Generic Exception
**Solución:** Cambiar a excepción específica

### Issue 14: src/main.py (2x)

**Problema:** F-strings vacíos `f"text {}"`
**Solución:** Remover f y llaves: `"text {}"`

---

## 🟡 GRUPO 2C: PARÁMETROS SNAKE_CASE

### Issues 15-18: src/config.py

```python
# Línea 17: projectKey → project_key
# Línea 18: sinceLeakPeriod → since_leak_period
# Línea 18: onlyMine → only_mine
# Línea 164: projectKey → project_key
```

---

## 🧹 GRUPO 2D: VARIABLE NO USADA

### Issue 19: src/tools/issues.py:224

**Problema:** Variable `result` no usada
**Solución:** Remover línea

---

## 📋 ORDEN EJECUCIÓN

1. **Grupo 1A** (Refactor) - 4-5h
2. **Grupo 1B** (Excepciones) - 1h
3. **Grupo 2A** (Condicionales) - 30m
4. **Grupo 2B** (Tests) - 30m
5. **Grupo 2C** (Snake case) - 15m
6. **Grupo 2D** (Limpiar) - 5m

**Total:** 6-7 horas

---

## ✅ VALIDACIÓN FINAL

```bash
# Después de cada grupo:
pytest tests/ -v
pytest tests/ --cov=src --cov-report=term-missing

# Verificar en SonarQube:
sonar-scanner
```

---

## 📌 INSTRUCCIONES PARA IA

Cuando uses IA para resolver:

1. **Mostrar SOLO el código a cambiar** (no archivos enteros)
2. **Agrupar cambios por grupo** (Group 1A, 1B, etc)
3. **Proporcionar diffs** en lugar de archivos completos
4. **Usar comandos de búsqueda** antes de cambios
5. **Validar con tests** después de cada grupo

---

## 💾 COMMIT STRATEGY

Cada grupo = 1 commit:

```
Group 1A: refactor: reduce cognitive complexity in tools (198→15 LOC)
Group 1B: fix: specify exception types in error handlers
Group 2A: refactor: simplify nested conditionals in branches.py
Group 2B: fix: correct floating point comparison and empty f-strings
Group 2C: style: rename parameters to snake_case (PEP8)
Group 2D: refactor: remove unused variables
```
