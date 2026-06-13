# ==================================================================================
# src/jAGBS/__logger.py
# ==================================================================================
from rich import print


# ==================================================================================
def log(message: str | tuple | list | dict, err: Exception):
    print(message, err)

# DEBUG ============================================================================
def debug(message: str | tuple | list | dict, err: Exception = None):
    print(message, err)


# INFO  ============================================================================
def info(message: str | tuple | list | dict, err: Exception = None):
    print(message, err)


def warning(message: str | tuple | list | dict, err: Exception = None):
    print(message, err)


def error(message: str | tuple | list | dict, err: Exception = None):
    print(message, err)
    if err:
        _exitOnError(err)


def critical(message: str | tuple | list | dict, err: Exception = None):
    print(message, err)
    if err:
        _exitOnError(err)


def fatal(message: str | tuple | list | dict, err: Exception = None):
    print(message, err)
    if err:
        _exitOnError(err)


def _exitOnError(err: Exception):
    if EXITONERROR:
        lExitCode: int = -1
        if hasattr(err, "errno"):
            lExitCode = err.errno

        exit(lExitCode)