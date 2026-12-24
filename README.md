# Film 3: Python 1, the first programs

200 invented company files, a program that sorts them, and 60 exercises. Costs nothing.

| File | What it is |
|---|---|
| `inbox/` | 200 files: CSV, Excel, JSON and two that do not belong there |
| `sort_files.py` | here you write the program of part 10 |
| `exercises/` | 60 small tasks, one file each |
| `try_it.py` | says whether an exercise is right, and gives hints |
| `check_project.py` | says whether your `sort_files.py` keeps its promises |

## Begin
**Browser workplace:** Code, Codespaces, Create. The package is installed for you.

**Mac**, in the terminal of VS Code, inside this folder:
```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```
**Windows** (PowerShell):
```
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```
If Windows forbids `activate`, use `.venv\Scripts\python` instead of `python3` in all lines below. When the environment is active you see `(.venv)` in front of the line.

## The commands
```
python3 try_it.py             how many exercises are right, and which is next
python3 try_it.py 21          look at exercise 21
python3 try_it.py hint 21     a hint, not the solution
python3 sort_files.py         your program; its results go to output/
python3 check_project.py      does your program keep its promises?
```
On Windows write `python` instead of `python3` while the environment is active.

## What sort_files.py must do
1. Read all files of `inbox`, never change them.
2. Write a new folder in `output/` for each run, also when two runs begin in the same second. In it stands `work/`, a copy of the files, for example `output/2026-12-24_07-48-57-601795/work/`.
3. `report.csv`: columns name, clean_name, city, date (2026-04-03), amount, file. `clean_name` is the name for comparing: small letters, no dots or commas, private = pvt, limited = ltd, single spaces. City names stay as they are written.
4. `look_at.csv`: columns file, reason. Here stands every file that gives no complete company: another kind of file, a broken file, an amount that is empty or no number.
5. Dates in the files are day/month/year. `1,200` is one thousand two hundred.
6. Files read + files put aside = files found. Otherwise no report.
