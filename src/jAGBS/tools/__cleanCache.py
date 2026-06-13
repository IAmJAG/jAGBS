# ==================================================================================
# src/jAGFx/tools/cleanCache.py
# ==================================================================================
import argparse
import shutil

# ========================================================================================================
from pathlib import Path

# ========================================================================================================
from rich import inspect, print

# ========================================================================================================
from .__arguments import parseSysArgs

# ========================================================================================================
CLEARNER_TARGET = ["__pycache__", "eNuts.egg-info"]
# ========================================================================================================


def PyCleanCache(dir=".", *args, **kwargs) -> dict:
    lPath = Path(dir)

    lFolderDeleted: int = 0
    lFileDeleted: int = 0

    for file in lPath.rglob("*.py[co]"):
        file.unlink()
        lFileDeleted += 1

    for pattern in CLEARNER_TARGET:
        for cacheDir in lPath.rglob(pattern):
            if cacheDir.is_dir():
                shutil.rmtree(cacheDir)
                lFolderDeleted += 1

    return {"Deleted Folders": lFolderDeleted, "Deleted Files": lFileDeleted}


def PyClean():
    args, kwArgs = parseSysArgs()
    lI = kwArgs.pop("i", False)

    result = PyCleanCache(*args, **kwArgs)

    if lI: print(result)
    else: return result


if __name__ == "__main__":
    PyCleanCache()