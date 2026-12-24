"""Sorts the company files of one folder and writes a report.

python3 sort_files.py            folder inbox next to this file
python3 sort_files.py FOLDER     another folder

The original files are only read. Every run makes its own new folder in output/."""
import csv
import json
import re
import shutil
import sys
import zipfile
from datetime import datetime
from pathlib import Path

from openpyxl import load_workbook

HERE = Path(__file__).resolve().parent
FIELDS = ["name", "clean_name", "city", "date", "amount", "file"]


def read(path):
    """one company file -> dictionary, no matter which kind of file it is"""
    kind = path.suffix.lower()
    if kind == ".csv":
        with open(path, encoding="utf-8-sig", newline="") as file:
            rows = list(csv.DictReader(file))
    elif kind == ".json":
        found = json.loads(path.read_text(encoding="utf-8-sig"))
        rows = found if isinstance(found, list) else [found]
    elif kind == ".xlsx":
        heading, *lines = load_workbook(path, data_only=True).active.values
        rows = [dict(zip(heading, line)) for line in lines]
    else:
        raise ValueError(f"unknown kind of file: {kind or 'no ending'}")
    if len(rows) != 1:
        raise ValueError(f"{len(rows)} companies in the file, wanted 1")
    return rows[0]


def to_amount(value):
    if value is None or str(value).strip() == "":
        raise ValueError("amount is empty")
    return float(str(value).replace(",", ""))


def to_date(value):
    """day/month/year, as agreed with the sender"""
    if isinstance(value, datetime):
        return value.strftime("%Y-%m-%d")
    return datetime.strptime(str(value).strip(), "%d/%m/%Y").strftime("%Y-%m-%d")


def clean_name(name):
    """only for comparing; the real name is kept too"""
    name = re.sub(r"[.,()]", "", name.lower())          # name the signs: \w would take away Hindi vowel signs
    name = re.sub(r"\bprivate\b", "pvt", name)
    name = re.sub(r"\blimited\b", "ltd", name)
    return " ".join(name.split())


def one_shape(row, file_name):
    return {"name": row["name"].strip(), "clean_name": clean_name(row["name"]), "city": row["city"].strip(),
            "date": to_date(row["date"]), "amount": to_amount(row["amount"]), "file": file_name}


def write_csv(path, fields, rows):
    with open(path, "w", encoding="utf-8-sig", newline="") as file:     # -sig: so that Excel shows Hindi rightly
        writer = csv.DictWriter(file, fields)
        writer.writeheader()
        writer.writerows(rows)


def main():
    inbox = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "inbox"
    if not inbox.is_dir():
        sys.exit(f"There is no folder {inbox}")
    out = HERE / "output" / datetime.now().strftime("%Y-%m-%d_%H-%M-%S-%f")
    work = out / "work"
    shutil.copytree(inbox, work)
    files = sorted(p for p in work.iterdir() if p.is_file() and not p.name.startswith("."))
    good, bad = [], []
    for path in files:
        try:
            good.append(one_shape(read(path), path.name))
        except (ValueError, TypeError, KeyError, AttributeError, OSError, zipfile.BadZipFile) as error:
            bad.append({"file": path.name, "reason": f"{type(error).__name__}: {error}"})
            continue
        folder = out / "sorted" / path.suffix.lower()[1:]
        folder.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, folder)
    if len(good) + len(bad) != len(files):
        sys.exit("COUNT IS WRONG, no report written")
    write_csv(out / "report.csv", FIELDS, sorted(good, key=lambda row: (row["city"], row["clean_name"])))
    write_csv(out / "look_at.csv", ["file", "reason"], bad)
    print(f"{len(files)} files: {len(good)} good, {len(bad)} to look at")
    print(f"Total: {sum(row['amount'] for row in good):.2f}")
    for row in bad:
        print("  ", row["file"], "|", row["reason"])
    print("Everything is in", out.relative_to(HERE))


if __name__ == "__main__":
    main()
