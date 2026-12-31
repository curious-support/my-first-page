"""Print planned and actual hours for a weekly update. Standard library only.

Usage: hours.py <hours.xlsx> [week]
"""
import re
import sys
import zipfile
import xml.etree.ElementTree as ET
from datetime import date, timedelta

NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
HEADERS = ["Week", "Starts", "Task", "Planned hours", "Actual hours"]


def read_rows(path):
    """Return the first sheet as a list of {column letter: value}."""
    with zipfile.ZipFile(path) as z:
        names = z.namelist()
        shared = []
        if "xl/sharedStrings.xml" in names:
            root = ET.fromstring(z.read("xl/sharedStrings.xml"))
            shared = ["".join(t.text or "" for t in si.iterfind(".//m:t", NS))
                      for si in root.iterfind("m:si", NS)]
        sheet = ET.fromstring(z.read("xl/worksheets/sheet1.xml"))
    rows = []
    for row in sheet.iterfind(".//m:row", NS):
        out = {}
        for c in row.iterfind("m:c", NS):
            col = re.match(r"[A-Z]+", c.get("r")).group()
            v = c.find("m:v", NS)
            if c.get("t") == "inlineStr":
                out[col] = "".join(t.text or "" for t in c.iterfind(".//m:t", NS))
            elif v is not None and v.text:
                out[col] = shared[int(v.text)] if c.get("t") == "s" else v.text
        rows.append(out)
    return rows


def load(path):
    rows = read_rows(path)
    if not rows:
        sys.exit("The hours sheet is empty.")
    cols = {str(v).strip(): k for k, v in rows[0].items()}
    missing = [h for h in HEADERS if h not in cols]
    if missing:
        sys.exit(f"Missing columns: {', '.join(missing)}. Found: {', '.join(cols)}")
    weeks = []
    for r in rows[1:]:
        week, starts, task, planned, actual = (r.get(cols[h], "") for h in HEADERS)
        if not re.fullmatch(r"\d+(\.0+)?", str(week)):
            continue  # blank or total row
        try:
            start = (date(1899, 12, 30) + timedelta(days=float(starts))).isoformat()
        except ValueError:
            start = starts
        weeks.append((int(float(week)), start, task,
                      float(planned or 0), float(actual or 0)))
    return weeks


def diff(actual, planned):
    d = actual - planned
    return "on plan" if d == 0 else f"{abs(d):g} {'over' if d > 0 else 'under'}"


def main():
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    weeks = load(sys.argv[1])
    logged = [w[0] for w in weeks if w[4] > 0]
    if len(sys.argv) == 3:
        n = int(sys.argv[2])
    elif logged:
        n = max(logged)
    else:
        sys.exit("No actual hours are logged yet.")
    this = [w for w in weeks if w[0] == n]
    if not this:
        sys.exit(f"Week {n} is not in the sheet.")
    if n not in logged:
        sys.exit(f"Week {n} has no actual hours logged.")

    print("All weeks (week, starts, task, planned, actual, difference):")
    for num, start, task, p, a in weeks:
        print(f"  {num}  {start}  {task}  {p:g}  {a:g}  {diff(a, p) if num <= n else '-'}")
    tp, ta = sum(w[3] for w in this), sum(w[4] for w in this)
    sofar = [w for w in weeks if w[0] <= n]
    sp, sa = sum(w[3] for w in sofar), sum(w[4] for w in sofar)
    left = sum(w[3] for w in weeks if w[0] > n)
    budget = sum(w[3] for w in weeks)
    print(f"Week {n}: planned {tp:g}, actual {ta:g}, {diff(ta, tp)}")
    print(f"Weeks 1 to {n}: planned {sp:g}, actual {sa:g}, {diff(sa, sp)}")
    print(f"Planned for the weeks left: {left:g}")
    print(f"If the rest goes to plan: {sa + left:g} against a budget of {budget:g}")
    gaps = [w for w in range(1, n) if w not in logged]
    if gaps:
        print(f"WARNING: no actual hours for earlier weeks: {gaps}")


if __name__ == "__main__":
    main()
