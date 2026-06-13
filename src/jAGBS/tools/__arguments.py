# ==================================================================================
# src/jAGFx/tools/__arguments.py
# ==================================================================================
from sys import argv

ARG_PREFICES = ("--", "-", "/")

# ==================================================================================
def parseSysArgs():
    kwArgs = {}
    args = []
    prevArg = None

    for arg in range(1, len(argv)):
        if argv[arg].startswith(ARG_PREFICES): 
            if prevArg is not None: kwArgs[prevArg] = True                
            prevArg = argv[arg].replace(ARG_PREFICES[0], "").replace(ARG_PREFICES[1], "").replace(ARG_PREFICES[2], "")

        else: 
            if prevArg is not None:
                kwArgs[prevArg] = argv[arg]
                prevArg = None
                continue

            args.append(argv[arg])

    if prevArg is not None: 
        kwArgs[prevArg] = True

    return args, kwArgs
            
        
