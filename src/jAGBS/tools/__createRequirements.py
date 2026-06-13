# ==================================================================================
# src/jAGFx/tools/createRequirements.py
# ==================================================================================
import importlib.metadata
import os

# ==================================================================================
from pathlib import Path

# ==================================================================================
C_OUTPUT_FILE = "requirements.txt"
# ==================================================================================

def getProjectName():
    """Retrieves the current project directory name."""
    # Path.cwd() gets the current working directory
    lCurrentPath = Path.cwd()

    # .name returns the final component of the path
    return lCurrentPath.name


# ==================================================================================
def getTopLevelPackages():
    """Identifies top-level packages by finding those not listed as dependencies."""
    lAllDistributions = list(importlib.metadata.distributions())

    # Create a set of all packages that are listed as dependencies by others
    lDependencies = set()
    for lDist in lAllDistributions:
        lRequires = lDist.requires or []
        for lReq in lRequires:
            lDependencies.add(lReq.split(";")[0].split(">=")[0].split("==")[0].split("(")[0].strip().lower())

    # Filter: Keep only distributions that are NOT in the dependency set    
    lTopLevel = []
    for lDist in lAllDistributions:
        lName = lDist.metadata["Name"]
        if lName.lower() not in lDependencies:
            lTopLevel.append(f"{lName}")

    return sorted(lTopLevel)

# ==================================================================================
def WriteRequirements():
    lPackages = getTopLevelPackages()
    lPName = getProjectName()
    
    lList: list[str]
    if os.path.exists(C_OUTPUT_FILE):
        with open(C_OUTPUT_FILE, "r") as lFile:
            lList = lFile.read().splitlines()
    else:
        lList = []

    for lEntry in lPackages:
        if lEntry in lList or lEntry == "pip" or lEntry == lPName: continue
        lList.append(lEntry)

    seen: set[str] = set()
    lList = [x for x in lList if not (x in seen or seen.add(x))]

    with open(C_OUTPUT_FILE, "w") as lFile:
        lFile.write("\n".join(lList))


if __name__ == "__main__":
    WriteRequirements()
