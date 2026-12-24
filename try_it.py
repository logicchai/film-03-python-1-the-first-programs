"""python3 try_it.py          all exercises, only the counts and the next one
python3 try_it.py 21       exercise 21, in plain words
python3 try_it.py hint 21  a hint, not the solution"""
import copy
import importlib.util
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
CASES = {c["n"]: c for c in json.loads((HERE / "cases.json").read_text(encoding="utf-8"))}
FOLDER = Path(sys.argv.pop()) if len(sys.argv) > 1 and Path(sys.argv[-1]).is_dir() else HERE / "exercises"


def plain(x):
    return [plain(y) for y in x] if isinstance(x, (list, tuple)) else x


def look(n):
    """an empty text if all is right, otherwise one sentence"""
    c = CASES[n]
    try:
        spec = importlib.util.spec_from_file_location("exercise", FOLDER / f"e{n:02d}_{c['name']}.py")
        module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module); function = getattr(module, c["name"])
    except Exception as e: return f"Python cannot read your file: {type(e).__name__}: {e}"
    for given, wanted in c["cases"]:
        call = f"{c['name']}({', '.join(repr(g) for g in given)})"; mine = copy.deepcopy(given)
        raises = wanted.get("raises") if isinstance(wanted, dict) else None
        try: got = function(*mine)
        except Exception as e:
            if type(e).__name__ == raises: continue
            return f"{call} stops with {type(e).__name__}: {e}"
        if raises: return f"{call} should stop with {raises}, but it gave {got!r}"
        if got is None and wanted is not None: return f"{call} gives nothing back. Did you print instead of return?"
        if plain(got) != wanted or isinstance(wanted, bool) != isinstance(got, bool): return f"{call} gives {got!r}, wanted {wanted!r}"
        if mine != given: return f"{call} is right, but you changed the list that was given to you. Make a new one."
    return ""


if __name__ == "__main__":
    a = sys.argv[1:]
    try: n = int(a[-1]) if a else 0
    except ValueError: sys.exit(__doc__)
    if n and n not in CASES: sys.exit("There are exercises 1 to 60.")
    if a and a[0] == "hint": print("Hint:", CASES[n]["hint"]); sys.exit()
    if n: r = look(n); print("NOT YET  " + r if r else f"RIGHT  exercise {n}"); sys.exit(bool(r))
    done = [k for k in CASES if not look(k)]; rest = [k for k in CASES if k not in done]
    print(f"{len(done)} of 60 right."); rest and print(f"Next: exercise {rest[0]}, file exercises/e{rest[0]:02d}_{CASES[rest[0]]['name']}.py")
    sys.exit(bool(rest))
