"""python3 check_project.py FOLDER : does sort_files.py keep its promises? Says it in plain words."""
import csv, hashlib, json, shutil, subprocess, sys, tempfile
from pathlib import Path
F = Path(sys.argv[1] if len(sys.argv) > 1 else '.').resolve(); wrong = 0
def say(ok, good, bad):
    global wrong
    wrong += not ok; print('RIGHT  ' + good if ok else 'NOT YET  ' + bad)
def run(inbox=None):
    old = set((T / 'output').glob('*')); r = subprocess.run([sys.executable, str(T / 'sort_files.py'), *([str(inbox)] if inbox else [])], cwd=T.parent, capture_output=True, text=True); new = set((T / 'output').glob('*')) - old
    return r, (new.pop() if new else None)
def table(p): return list(csv.DictReader(open(p, encoding='utf-8-sig', newline=''))) if p and p.exists() else []
def prints(d): return {p.name: hashlib.md5(p.read_bytes()).hexdigest() for p in d.iterdir()}
with tempfile.TemporaryDirectory() as t:
    T = Path(t) / 'job'; shutil.copytree(F, T, ignore=shutil.ignore_patterns('output', '__pycache__')); before = prints(T / 'inbox'); r, out = run()
    good, bad = table(out and out / 'report.csv'), table(out and out / 'look_at.csv')
    say(r.returncode == 0 and out is not None, 'It runs, also from another folder.', 'It does not finish: ' + (r.stderr.strip().splitlines() or ['it made no output folder'])[-1])
    say(len(good) + len(bad) == 200, 'Every one of the 200 files is accounted for.', f'{len(good)} in the report and {len(bad)} put aside make {len(good) + len(bad)}, wanted 200.')
    say({b['file'][8:11] for b in bad} == {'007', '050', '077', '137', '150'}, 'Exactly the five unreadable files are put aside, with a reason.', f'Put aside: {[b["file"] for b in bad][:9]}. Wanted the files 007, 050, 077, 137 and 150.')
    say(abs(sum(float(g['amount']) for g in good) - 197850) < .01, 'The total is right: 197850.', f'The total is {sum(float(g["amount"]) for g in good)}, wanted 197850. Did you lose "1,200"?')
    d = {g['file'][8:11]: g for g in good}; say(d.get('003', {}).get('date') == '2026-04-04' and d.get('003', {}).get('city') == 'सूरत', 'Dates and Hindi letters are right.', f'File 003 should have 2026-04-04 and सूरत, I see {d.get("003", {}).get("date")} and {d.get("003", {}).get("city")}.')
    say(prints(T / 'inbox') == before, 'Your originals were not touched.', 'Files in inbox were changed. Work on a copy.')
    first = prints(out / 'work') if out else 0; r2, out2 = run(); say(bool(out) and out2 not in (None, out) and prints(out / 'work') == first, 'A second run keeps the first result.', 'A second run right after the first one overwrites it, or does not finish. Does every run get a folder name of its own, also in the same second?')
    odd = Path(t) / 'odd'; odd.mkdir(); (odd / 'broken.xlsx').write_text('no excel'); (odd / 'list.json').write_text('[]'); (odd / 'wrong.json').write_text('{"name": 5}'); (odd / 'half.json').write_text('{"na'); (odd / 'old.csv').write_bytes('name,city,date,amount\ncaf\xe9,x,01/01/2026,1\n'.encode('latin-1'))
    r3, out3 = run(odd); say(r3.returncode == 0 and len(table(out3 and out3 / 'look_at.csv')) == 5, 'Broken files are put aside, they do not stop the others.', 'One broken file stops everything: ' + (r3.stderr.strip().splitlines() or ['not all five broken files were put aside'])[-1])
print('ALL RIGHT' if not wrong else f'{wrong} still open'); sys.exit(bool(wrong))
