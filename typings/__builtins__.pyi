# ==================================================================================
from sys import argv
from typing import Any

# ==================================================================================
# default values
# ==================================================================================
EMPTY: str 
EMPTYLIST: list
EMPTYDICT: dict
EMPTYSET: set
EMPTYTUPLE: tuple
TABSIZE: int
TAB: str 
LF: str

# constants ========================================================================
LOGLEVELSTRINGS: list
EXITONERROR: bool
# ==================================================================================

# flags ============================================================================
ISDEBUGGING: bool
DEBUGGER: str
# ==================================================================================

# ==================================================================================
# functions
# ==================================================================================
def PyCacheClean(directory=".") -> tuple[int, int]: ...

def StripAnsi(text): ...

def debug(message: str | tuple | list | dict, err: Exception): ...
def info(message: str | tuple | list | dict, err: Exception): ...
def warning(message: str | tuple | list | dict, err: Exception): ...
def error(message: str | tuple | list | dict, err: Exception): ...
def critical(message: str | tuple | list | dict, err: Exception): ...
def fatal(message: str | tuple | list | dict, err: Exception): ...
# ==================================================================================

# ==================================================================================
# types
# ==================================================================================
