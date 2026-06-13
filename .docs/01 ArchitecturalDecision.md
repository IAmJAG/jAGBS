# Architectural Decision

## Project: jAGBS (JAG Bootstrap)

**Version:** 0.1.0  
**Date:** 2026-06-12  
**Status:** Baseline

---

## 1. Overview

`jAGBS` is a personal Python utility library and bootstrap framework. It provides runtime environment preparation, logging abstraction, and developer convenience tools for Python applications.

---

## 2. Technology Stack

| Layer | Technology | Rationale |
|-------|-----------|-----------|
| Language | Python 3.10+ | Modern Python features, typing support |
| Packaging | `setuptools` + `wheel` | Standard Python packaging, `src/` layout |
| Build system | `pyproject.toml` | PEP 517/518 compliant, modern standard |
| Logging/Output | `rich` | Colored terminal output, enhanced readability |
| Type checking | Pylance (VSCode) | Fast, integrated type analysis |
| Linting/Formatting | Ruff + Black | Consistent code style, line length 180 |

---

## 3. Source Layout

```
src/
  jAGBS/
    __init__.py
    __helpers.py
    __logger.py
    bootstrap.py
    tools/
      __init__.py
      __arguments.py
      __cleanCache.py
      __createRequirements.py
```

The `src/` layout isolates package code from project root files.

---

## 4. Module Responsibilities

### 4.1 `bootstrap.py` — Runtime Bootstrap

**Responsibility:** Prepare the Python runtime by injecting commonly-used utilities into `builtins`.

**Exports:**
- `hook()` — Main entry point for bootstrap

**Injects into `builtins`:**
- Constants: `TABSIZE`, `TAB`, `LF`, `EMPTY`, `EMPTYLIST`, `EMPTYDICT`, `EMPTYSET`, `EXITONERROR`
- Logger functions: `log`, `debug`, `info`, `warning`, `error`, `critical`, `fatal`
- Utility tools: `PyClean`, `updateRequirements`, `StripAnsi`
- State: `LOGLEVELSTRINGS`, `ISDEBUGGING`, `DEBUGGER`

**Design Principle:** Global utility injection avoids repeated imports across modules.

### 4.2 `__logger.py` — Logging Abstraction

**Responsibility:** Minimal logging wrapper with terminal output via `rich.print`.

**Key Behavior:**
- `error`, `critical`, `fatal` exit the process if `EXITONERROR` is `True` and an exception is provided
- Debugger detection supports VS Code (`debugpy`), PyCharm (`pydevd`), and unknown

### 4.3 `__helpers.py` — Utility Helpers

**Responsibility:** Small, focused helper utilities.

**Current Functionality:** `StripAnsi()` — removes ANSI escape sequences from strings.

### 4.4 `tools/__arguments.py` — CLI Argument Parsing

**Responsibility:** Manual command-line argument parsing.

**Supports:** `--`, `-`, `/` prefixes, flags with values, positional args.

### 4.5 `tools/__cleanCache.py` — Cache Maintenance

**Responsibility:** Delete Python cache artifacts and build artifacts.

**Removes:** `__pycache__/`, `*.pyc`, `*.pyo`, egg-info directories.

**Entry Points:** `PyClean()` (CLI), `PyCleanCache()` (programmatic)

### 4.6 `tools/__createRequirements.py` — Requirements Sync

**Responsibility:** Generate or update `requirements.txt` from installed distributions.

**Strategy:** Inspects `importlib.metadata.distributions()`, identifies top-level packages, appends missing entries.

**Limitation:** Writes package names only; no version pinning.

---

## 5. Design Patterns

### 5.1 Builtins Injection Pattern

`bootstrap.hook()` modifies Python's `builtins` module to make utilities globally available without explicit imports.

```python
from jAGBS.bootstrap import hook
hook()
# Now available everywhere:
log("message")
PyClean()
```

**Trade-off:** Convenience vs. implicit dependencies. Global names are not discoverable via IDE static analysis alone.

### 5.2 Console Script Pattern

`pyproject.toml` defines entry points that map to functions in the `tools` package:

```toml
[project.scripts]
pyClean = "jAGBS.tools:PyClean"
updateRequirements = "jAGBS.tools:WriteRequirements"
```

### 5.3 Stub File Pattern

`typings/__builtins__.pyi` provides type stubs for builtins injections, enabling IDE support for globally-injected names.

---

## 6. Current State & Gaps

| Component | Status | Gap |
|-----------|--------|-----|
| Source layout | ✅ Implemented | — |
| Bootstrap hook | ✅ Implemented | — |
| Logger | ✅ Implemented | Uses `rich` |
| Helper utilities | ⚠️ Minimal | Only `StripAnsi` |
| CLI tools | ✅ Implemented | Stale package name (`eNuts` vs `jAGBS`) |
| Requirements generation | ✅ Implemented | No version pinning, potential `KeyError` |
| Application entry point | ❌ Missing | `src/main.py` does not exist |
| Test suites | ❌ Missing | No test infrastructure |
| Documentation | ❌ Missing | This document |
| Git history | ❌ Uncommitted | All files untracked |
| CI/CD | ❌ Missing | No pipelines |

---

## 7. Naming Conventions

The project follows Kilo coding rules:

- **Modules:** dunder prefix (`__helpers.py`)
- **Classes:** PascalCase
- **Public functions:** camelCase (`GetFrame()`)
- **Private functions:** `_` + camelCase (`_getFrame()`)
- **Constants:** `C_` prefix + UPPERCASE (`C_MAX_FRAMES`)
- **Local variables:** `l` prefix + TitleCase (`lLocalVariable`)
- **Non-instance variables:** `nl` prefix + TitleCase (`nlTotalFrames`)
- **Global variables:** `G_` prefix + UPPERCASE (`G_GLOBAL_CONFIG`)

**Note:** The current implementation does not fully adhere to these conventions (e.g., `PyClean` uses PascalCase for a function). This will be addressed as the codebase matures.

---

## 8. Strategic Direction

- **Phase 1 (Current):** Bootstrap foundation, utility tools, project setup
- **Phase 2:** Application entry point, core module expansion, test infrastructure
- **Phase 3:** PySide6/Qt GUI components (per coding style rules), advanced features
