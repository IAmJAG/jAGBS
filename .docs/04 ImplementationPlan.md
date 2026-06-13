# Implementation Plan

**Project:** jAGBS (JAG Bootstrap)  
**Version:** 0.1.0  
**Status:** Baseline Plan  
**Date:** 2026-06-12

---

## 1. Overview

This implementation plan defines the work required to bring `jAGBS` from a scaffold to a production-ready baseline, organized into phases with clear acceptance criteria.

---

## 2. Current State

- Package scaffold exists with `src/` layout
- Core modules implemented: bootstrap, logger, helpers, tools
- No application entry point (`main.py`)
- No test suite
- Dependency mismatch between `requirements.txt` and `pyproject.toml`
- All files untracked in Git

---

## 3. Phase 1: Stabilize Foundation

**Goal:** Fix baseline issues, add missing infrastructure

### Tasks

| # | Task | File(s) | Status |
|---|------|---------|--------|
| 1.1 | Fix `requirements.txt` | `requirements.txt`, `.docs/requirements.txt` | pending |
| 1.2 | Fix stale package names in tools | `tools/__cleanCache.py` | pending |
| 1.3 | Align typings stubs with runtime | `typings/__builtins__.pyi`, `bootstrap.py` | pending |
| 1.4 | Initialize Git repository | — | pending |
| 1.5 | Add `.gitignore` for IDE | `.gitignore` | pending |

### Acceptance Criteria
- `requirements.txt` and `pyproject.toml` list consistent dependencies
- `PyClean()` removes correct package egg-info directories
- Type stubs accurately reflect runtime API

---

## 4. Phase 2: Application Entry Point

**Goal:** Provide a clear application entry point and application structure

### Tasks

| # | Task | File(s) | Status |
|---|------|---------|--------|
| 2.1 | Create `src/jAGBS/__main__.py` | `src/jAGBS/__main__.py` | pending |
| 2.2 | Create `src/main.py` (referenced by VS Code) | `src/main.py` | pending |
| 2.3 | Create `src/clean.py` (referenced by VS Code) | `src/clean.py` | pending |
| 2.4 | Update `.vscode/launch.json` to match actual code | `.vscode/launch.json` | pending |

### Acceptance Criteria
- `python -m jAGBS` executes successfully
- VS Code launch configurations work

---

## 5. Phase 3: Core Module Expansion

**Goal:** Expand the core module set beyond the current minimal scaffold

### Tasks

| # | Task | File(s) | Status |
|---|------|---------|--------|
| 3.1 | Add file utility module | `__files.py` | pending |
| 3.2 | Add path utility module | `__paths.py` | pending |
| 3.3 | Add string utility module | `__strings.py` | pending |
| 3.4 | Export utilities via `__init__.py` | `src/jAGBS/__init__.py` | pending |

### Acceptance Criteria
- New modules follow project naming conventions and coding style rules
- All exports are properly typed and documented

---

## 6. Phase 4: Test Infrastructure

**Goal:** Add test suite and CI integration

### Tasks

| # | Task | File(s) | Status |
|---|------|---------|--------|
| 4.1 | Add `pytest` and `pytest-cov` to dev dependencies | `pyproject.toml`, `requirements-dev.txt` | pending |
| 4.2 | Create `tests/` directory structure | `tests/` | pending |
| 4.3 | Write unit tests for bootstrap | `tests/test_bootstrap.py` | pending |
| 4.4 | Write unit tests for logger | `tests/test_logger.py` | pending |
| 4.5 | Write unit tests for helpers | `tests/test_helpers.py` | pending |
| 4.6 | Write unit tests for tools | `tests/test_tools.py` | pending |
| 4.7 | Configure test reporting | `pyproject.toml` | pending |

### Acceptance Criteria
- All existing functionality is covered by tests
- CI pipeline runs tests and reports coverage

---

## 7. Phase 5: Tool Improvements

**Goal:** Enhance existing tools for better reliability and usability

### Tasks

| # | Task | File(s) | Status |
|---|------|---------|--------|
| 5.1 | Add version pinning to requirements tool | `tools/__createRequirements.py` | pending |
| 5.2 | Improve argument parser to support `--flag=value` | `tools/__arguments.py` | pending |
| 5.3 | Add error handling for missing metadata | `tools/__createRequirements.py` | pending |
| 5.4 | Add progress reporting for large cleanups | `tools/__cleanCache.py` | pending |

### Acceptance Criteria
- Requirements tool writes pinned versions by default
- Argument parser supports standard CLI patterns
- Tools handle edge cases without crashes

---

## 8. Phase 6: GUI Foundation (Future)

**Goal:** Add GUI components per coding style rules (requires `jAGFx` / PySide6)

### Tasks

| # | Task | File(s) | Status |
|---|------|---------|--------|
| 6.1 | Add PySide6 to dependencies | `pyproject.toml` | pending |
| 6.2 | Create GUI bootstrap module | `gui/` | pending |
| 6.3 | Implement base window class | `gui/__windowBase.py` | pending |
| 6.4 | Create QSS processing utilities (per coding rules) | `__qss.py` | pending |

### Acceptance Criteria
- Basic window renders with custom jAGUI wrappers
- QSS variable/placeholder processing works

---

## 9. Dependencies Between Phases

```
Phase 1 → Phase 2 → Phase 3 ─┐
                               ├→ Phase 4 → Phase 5
                               └→ Phase 6 (parallel)
```

- Phase 1 (Stabilize) must complete before Phase 2
- Phase 2 must complete before Phase 3
- Phase 4 (Tests) can start after Phase 3
- Phase 6 (GUI) can start independently

---

## 10. Risk Assessment

| Risk | Likelihood | Impact | Mitigation |
|------|-----------|--------|------------|
| Existing dependencies (`jAGFx`, `mdurl` in `requirements.txt`) are needed | Medium | High | Verify with users before removal |
| `rich` import is required but missing from `requirements.txt` | High | Medium | Add to `requirements.txt` |
| Stale references to `eNuts` in tool | High | Low | Update to `jAGBS` |
| Type stub mismatch (`PyCacheClean` vs `PyClean`) | Medium | Medium | Align names |
| No existing tests mean regression risk | Medium | High | Write tests as part of Phase 4 |

---

## 11. Recommended Immediate Actions

1. **Sync dependencies:** Update `requirements.txt` to include `rich` and remove stale packages
2. **Initialize Git:** First commit with current scaffold
3. **Fix tool name:** Update `eNuts.egg-info` references to `jAGBS.egg-info`
4. **Add test infrastructure:** Begin Phase 4 early to enable safe refactoring
