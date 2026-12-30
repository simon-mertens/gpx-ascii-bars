import csv, sys
lines = (l for l in sys.stdin if l.strip() and not l.lstrip().startswith("#"))
for row in csv.reader(lines):
    if len(row) < 2:
        continue
    label, val = row[0].strip(), int(float(row[1]))
    bar = "#" * max(0, min(val, 40))
    print(f"{label:12} | {bar} ({val})")