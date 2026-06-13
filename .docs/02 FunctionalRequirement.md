# Functional Requirement

**Project:** jAGBS (JAG Bootstrap)  
**Version:** 0.1.0  
**Status:** Baseline Specification  
**Date:** 2026-06-12

---

## 1. Introduction

This document specifies the functional requirements for the `jAGBS` personal Python library. The library serves as a bootstrap framework providing runtime utilities, logging abstraction, and developer convenience tools.

---

## 2. System Overview

`jAGBS` is a Python package that provides:
1. Runtime environment preparation via builtins injection
2. Terminal-enhanced logging abstraction
3. Developer utility tools for cache cleaning and dependency management
4. Type stub support for IDE integration

---

## 3. Functional Requirements

### 3.1 Runtime Bootstrap (FR-101)

**Description:** The system shall prepare the Python runtime by injecting commonly-used utilities into `builtins`, making them available project-wide without explicit imports.

**Requirements:**
- FR-101.1: Provide `hook()` function to initialize the runtime environment
- FR-101.2: Inject formatting constants (`TABSIZE`, `TAB`, `LF`, `EMPTY*`) into `builtins`
- FR-101.3: Inject logger functions (`debug`, `info`, `warning`, `error`, `critical`, `fatal`, `log`) into `builtins`
- FR-101.4: Inject utility functions (`PyClean`, `updateRequirements`, `StripAnsi`) into `builtins`
- FR-101.5: Set `EXITONERROR` flag to control whether logger exits on error
- FR-101.6: Set `LOGLEVELSTRINGS` for level-based filtering
- FR-101.7: Detect active debugger and set `ISDEBUGGING` / `DEBUGGER` state
- FR-101.8: Support debuggers: VS Code (`debugpy`), PyCharm (`pydevd`), generic fallback

---

### 3.2 Logging Abstraction (FR-102)

**Description:** The system shall provide a terminal-enhanced logging wrapper that supports multiple log levels and conditional process termination.

**Requirements:**
- FR-102.1: Provide log level functions — `debug`, `info`, `warning`, `error`, `critical`, `fatal`
- FR-102.2: Display messages with optional accompanying exceptions
- FR-102.3: Use `rich.print` for enhanced terminal output
- FR-102.4: Terminate process on `error`, `critical`, `fatal` if an exception is provided and `EXITONERROR` is `True`
- FR-102.5: Maintain `_loggerLineAge` counter for output tracking on the main thread

---

### 3.3 Utility Helpers (FR-103)

**Description:** The system shall provide small, focused utility functions for common text operations.

**Requirements:**
- FR-103.1: Provide `StripAnsi(text)` to remove ANSI escape sequences from strings
- FR-103.2: Return non-string inputs unchanged
- FR-103.3: Handle `None`, bytes, and other types gracefully

---

### 3.4 Cache Cleaning Tool (FR-104)

**Description:** The system shall provide a tool to clean Python cache artifacts from the project directory.

**Requirements:**
- FR-104.1: Remove `__pycache__/` directories recursively
- FR-104.2: Remove `*.pyc` and `*.pyo` files recursively
- FR-104.3: Remove egg-info directories (package-specific)
- FR-104.4: Return statistics: count of deleted folders and files
- FR-104.5: Support programmatic invocation via `PyCleanCache(dir)`
- FR-104.6: Support CLI invocation via `pyClean` entry point
- FR-104.7: Support `-i` / `--i` flag to print results in CLI mode

---

### 3.5 Requirements Management Tool (FR-105)

**Description:** The system shall provide a tool to synchronize `requirements.txt` with the current installed package environment.

**Requirements:**
- FR-105.1: Inspect installed distributions via `importlib.metadata`
- FR-105.2: Identify top-level packages (not dependencies of other packages)
- FR-105.3: Read existing `requirements.txt` if present
- FR-105.4: Append missing top-level packages to `requirements.txt`
- FR-105.5: Exclude the current project package and `pip` from results
- FR-105.6: Remove duplicates while preserving original order
- FR-105.7: Support CLI invocation via `updateRequirements` entry point

---

### 3.6 CLI Argument Parsing (FR-106)

**Description:** The system shall provide manual command-line argument parsing for internal tool usage.

**Requirements:**
- FR-106.1: Support flag prefixes: `--`, `-`, `/`
- FR-106.2: Parse `--flag value` into keyword arguments
- FR-106.3: Parse `--flag` (no value) into boolean `True`
- FR-106.4: Collect positional arguments
- FR-106.5: Return `(args, kwargs)` tuple

---

### 3.7 Type Stub Support (FR-107)

**Description:** The system shall provide `.pyi` stub files for builtins injections to enable IDE type checking.

**Requirements:**
- FR-107.1: Provide type declarations for injected constants (`EMPTY`, `TABSIZE`, etc.)
- FR-107.2: Provide type declarations for injected logger functions
- FR-107.3: Provide type declarations for injected utility functions
- FR-107.4: Maintain stub consistency with actual runtime implementations

---

## 4. User Roles

| Role | Description |
|------|-------------|
| Developer | Primary user who invokes bootstrap hook, uses utilities |
| CI System | Automated consumer of `pyClean` and `updateRequirements` tools |
| IDE | Provides type intelligence via stub files |

---

## 5. Out of Scope

The following are explicitly out of scope for this baseline:
- GUI application framework (planned for future phases)
- Structured logging system (replaces Python `logging`)
- Complex argument parsing (replaces CLI argument parser)
- Application entry point (`main.py`)
- Test infrastructure
- Database integration
- Network services

---

## 6. Acceptance Criteria

All functional requirements are considered met when:
1. `hook()` successfully injects all specified utilities into `builtins`
2. Logger functions display output and terminate process under specified conditions
3. `StripAnsi()` correctly removes ANSI sequences and handles edge cases
4. `PyClean()` removes cache artifacts and returns accurate statistics
5. `updateRequirements()` maintains `requirements.txt` without data loss
6. Type stubs enable accurate IDE autocomplete for injected builtins
7. Console scripts `pyClean` and `updateRequirements` execute correctly when installed
