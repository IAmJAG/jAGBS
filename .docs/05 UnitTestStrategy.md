# Unit Test Strategy

**Project:** jAGBS (JAG Bootstrap)  
**Version:** 0.1.0  
**Status:** Baseline Strategy  
**Date:** 2026-06-12

---

## 1. Testing Philosophy

The `jAGBS` project follows these testing principles:
- **Test behavior, not implementation:** Verify inputs produce expected outputs and side effects
- **Isolation:** Mock global state (builtins, filesystem) to ensure tests don't interfere
- **Fast execution:** All tests shall run in under 30 seconds total
- **Coverage target:** 80% statement coverage for Phase 1 baseline; 90% after Phase 3

---

## 2. Test Framework

| Component | Technology |
|-----------|-----------|
| Test runner | `pytest` |
| Assertion library | `pytest` built-in assertions |
| Mocking | `unittest.mock` (stdlib) |
| Fixtures | `pytest` fixtures |
| Coverage | `pytest-cov` |

---

## 3. Test Directory Structure

```
tests/
├── __init__.py
├── conftest.py            # Shared fixtures
├── test_bootstrap.py      # Tests for bootstrap.hook()
├── test_logger.py         # Tests for logger functions
├── test_helpers.py        # Tests for StripAnsi() and helpers
├── test_arguments.py      # Tests for CLI argument parser
├── test_clean_cache.py    # Tests for PyClean/PyCleanCache
├── test_create_requirements.py  # Tests for requirements generation
└── integration/
    ├── __init__.py
    └── test_tools_integration.py  # End-to-end tool tests
```

---

## 4. Module Test Strategies

### 4.1 `bootstrap.py` — `test_bootstrap.py`

**Test Focus:** Builtins injection and debugger detection

**Key Tests:**
| Test | Description |
|------|-------------|
| `test_hook_injects_constants` | Verify constants (`TAB`, `LF`, `EMPTY*`) are in builtins after hook() |
| `test_hook_injects_loggers` | Verify logger functions are available in builtins |
| `test_hook_injects_tools` | Verify utility functions are in builtins |
| `test_hook_detects_debugger` | Test debugger detection paths individually (mock `sys.modules`) |
| `test_hook_sets_debugger_state` | Verify `ISDEBUGGING` / `DEBUGGER` values |
| `test_hook_idempotent` | Calling hook() twice doesn't corrupt state |
| `test_logger_line_age` | Verify `_loggerLineAge` counter increments |

**Mocking Strategy:**
- Mock `sys.modules` to simulate debugger presence/absence
- Use `builtins` dict snapshot/restore pattern

---

### 4.2 `__logger.py` — `test_logger.py`

**Test Focus:** Log output behavior and error handling

**Key Tests:**
| Test | Description |
|------|-------------|
| `test_debug_output` | `debug()` prints message without exception |
| `test_info_output` | `info()` prints message |
| `test_warning_output` | `warning()` prints message |
| `test_error_with_exit` | `error(err=Exception(...))` with `EXITONERROR=True` raises SystemExit |
| `test_error_no_exit` | `error(err=None)` does not raise SystemExit |
| `test_error_exit_disabled` | `error(err=...)` with `EXITONERROR=False` does not raise |
| `test_critical_exits` | `critical()` with exception raises SystemExit |
| `test_fatal_exits` | `fatal()` with exception raises SystemExit |
| `test_error_exit_code` | Verify appropriate exit code (0 for no exception) |

**Mocking Strategy:**
- Mock `rich.print` to capture output
- Use `capsys` / `pytest-mock` for output capture
- Patch `builtins.EXITONERROR` to test both flag states

---

### 4.3 `__helpers.py` — `test_helpers.py`

**Test Focus:** Text utility correctness

**Key Tests:**
| Test | Description |
|------|-------------|
| `test_strip_ansi_with_escapes` | Remove ANSI escape sequences from string |
| `test_strip_ansi_plain` | Pass through plain text unchanged |
| `test_strip_ansi_empty_string` | Handle empty string |
| `test_strip_ansi_none` | Return `None` unchanged |
| `test_strip_ansi_int` | Return non-string unchanged |
| `test_strip_ansi_bytes` | Return bytes unchanged |

---

### 4.4 `tools/__arguments.py` — `test_arguments.py`

**Test Focus:** CLI argument parsing

**Key Tests:**
| Test | Description |
|------|-------------|
| `test_parse_single_flag` | `--flag value` → `kwArgs["flag"] = "value"` |
| `test_parse_boolean_flag` | `--flag` → `kwArgs["flag"] = True` |
| `test_parse_positional` | `"value"` → `args.append("value")` |
| `test_parse_dash_prefix` | `-flag value` works |
| `test_parse_slash_prefix` | `/flag value` works |
| `test_parse_mixed` | Positional and flags together |
| `test_parse_no_args` | Empty sys.argv returns empty lists |

**Mocking Strategy:**
- Patch `sys.argv` before calling `parseSysArgs()`
- Restore original `sys.argv` in teardown

---

### 4.5 `tools/__cleanCache.py` — `test_clean_cache.py`

**Test Focus:** Cache cleanup behavior

**Key Tests:**
| Test | Description |
|------|-------------|
| `test_clean_pycache` | Removes `__pycache__/` directories |
| `test_clean_pyc_files` | Removes `*.pyc` and `*.pyo` |
| `test_clean_egg_info` | Removes egg-info directories |
| `test_returns_stats` | Returns correct `Deleted Files` and `Deleted Folders` counts |
| `test_case_insensitive` | Handles case variations |
| `test_pyclean_cli_in_flag` | `-i` flag prints result |
| `test_pyclean_cli_no_flag` | Without `-i`, result not printed |
| `test_recursive_clean` | Cleans nested directories |

**Mocking Strategy:**
- Use `tmp_path` fixture to create controlled test directories
- Create mock `__pycache__` dirs and `.pyc`/`.pyo` files
- Verify counts in result dict

**Current Issues to Test-Cover:**
- Stale `eNuts.egg-info` reference (will fail with `jAGBS.egg-info`)

---

### 4.6 `tools/__createRequirements.py` — `test_create_requirements.py`

**Test Focus:** Requirements generation and synchronization

**Key Tests:**
| Test | Description |
|------|-------------|
| `test_identifies_top_level` | Correctly identifies packages not required by others |
| `test_excludes_pip` | `pip` is never included |
| `test_excludes_current_project` | Current project package is excluded |
| `test_removes_duplicates` | No duplicate entries in output |
| `test_preserves_order` | Original order maintained |
| `test_appends_missing` | Missing packages appended to existing file |
| `test_handles_missing_metadata` | Graceful handling of distributions missing `Name` metadata |
| `test_no_pin_versions` | Output uses package names only (current limitation) |

**Mocking Strategy:**
- Mock `importlib.metadata.distributions()` to return controlled distributions
- Mock `Path` and file operations using `tmp_path`

---

## 5. Fixtures (`conftest.py`)

**Shared Fixtures:**

```python
@pytest.fixture
def hook():
    """Fresh builtins state for each test."""
    original_builtins = dict(builtins.__dict__)
    yield
    # Restore builtins state after test

@pytest.fixture
def temp_project(tmp_path):
    """Create a temporary project directory."""
    yield tmp_path

@pytest.fixture
def capture_stdout(capsys):
    """Capture and return stdout output."""
    return capsys.readouterr()
```

---

## 6. CI Integration (Phase 4)

### 6.1 Test Commands

```bash
# Run all tests
pytest tests/

# Run with coverage
pytest tests/ --cov=jAGBS --cov-report=term-missing --cov-report=html

# Run specific test file
pytest tests/test_bootstrap.py -v
```

### 6.2 Quality Gates

| Gate | Threshold |
|------|-----------|
| Unit tests | All pass |
| Coverage | >=80% statements |
| Linting | `ruff check src/ tests/` passes |
| Formatting | `black --check src/ tests/` passes |
| Type checking | `pyright src/ tests/` passes |

---

## 7. Acceptance Criteria for Test Strategy

All criteria are met when:
1. Test suite runs in `pytest` with zero failures
2. Coverage meets threshold for each module
3. Zero `builtins` pollution leaks between tests
4. Tests run on Python 3.10, 3.11, 3.12 (if CI configured)
5. Tests idiomatically separate happy path, edge cases, and error scenarios
6. Global state and I/O are properly abstracted via fixtures

---

## 8. Testing Anti-Patterns to Avoid

| Anti-Pattern | Why Avoid |
|---|---|
| Test against real `sys.modules` | Causes state leaks between tests |
| Test `builtins` pollution without cleanup | Corrupts subsequent tests |
| Use `subprocess` when mocking suffices | Slower, more brittle |
| Accept `ExitCode` 0 for `SystemExit` | Mask failures in CI |
| Only happy-path tests | Miss edge cases that cause production issues |
| Test implementation details | Breaks on refactoring |
| Skip error cases | Missing coverage for critical failure modes |