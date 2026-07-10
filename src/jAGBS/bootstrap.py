# ==================================================================================
import os


def hook():
    # ==================================================================================
    import builtins
    import sys

    # ==================================================================================
    from threading import main_thread

    # ==================================================================================
    # default value
    # ==================================================================================
    setattr(builtins, "TABSIZE", 2)
    setattr(builtins, "TAB", " " * TABSIZE)
    setattr(builtins, "LF", "\n")

    setattr(builtins, "EMPTY", "")
    setattr(builtins, "EMPTYLIST", list())
    setattr(builtins, "EMPTYDICT", dict())
    setattr(builtins, "EMPTYSET", set())
    setattr(builtins, "EMPTYTUPLE", tuple())

    # constants ========================================================================
    from .__logger import critical, debug, error, fatal, info, log, warning
    from .tools import PyClean, WriteRequirements
    setattr(builtins, "EXITONERROR", True)
    setattr(
        builtins,
        "LOGLEVELSTRINGS",
        [
            "NOTSET",
            "STATUS",
            "DEBUG",
            "INFO",
            "WARNING",
            "ERROR",
            "CRITICAL",
        ],
    )

    # ==================================================================================

    # ==================================================================================
    # functions
    # ==================================================================================
    setattr(builtins, "PyClean", PyClean)
    setattr(builtins, "updateRequirements", WriteRequirements)
    # ==================================================================================

    # ==================================================================================
    from .__helpers import StripAnsi
    setattr(builtins, "StripAnsi", StripAnsi)

    # ==================================================================================

    # logger ===========================================================================
    setattr(builtins, "log", log)
    setattr(builtins, "debug", debug)
    setattr(builtins, "info", info)
    setattr(builtins, "warning", warning)
    setattr(builtins, "error", error)
    setattr(builtins, "critical", critical)
    setattr(builtins, "fatal", fatal)
    # ==================================================================================

    # # ==================================================================================
    # # RICH
    # # ==================================================================================
    # from rich import print as xprint
    # # ==================================================================================
    # setattr(builtins, "print", xprint)

    # ==================================================================================
    # DEBUGGER FLAGS
    # ==================================================================================    
    lIsEnvDebugpy = os.environ.get("DEBUGPY_RUNNING")
    lIsVSCDebugger = "debugpy" in sys.modules    
    lIsPyCharmDebugger = "pydevd" in sys.modules
    lIsDebbugger = lIsEnvDebugpy or lIsVSCDebugger or lIsPyCharmDebugger

    setattr(builtins, "ISDEBUGGING", lIsDebbugger)
    setattr(builtins, "DEBUGGER", "VSCODE" if lIsVSCDebugger else "PYCHARM" if lIsPyCharmDebugger else "UNKNOWN")    
    setattr(main_thread(), "_loggerLineAge", "root")

