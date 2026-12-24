EPS = {}
for m in ("w1", "w2", "w3", "w4", "fm"):
    try: EPS.update(__import__(m).EPS)
    except ModuleNotFoundError as x:
        if x.name != m: raise
