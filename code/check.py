"""Consistency checks on the ATNF Pulsar Catalogue file. Usage: python check.py psrcat.db"""
import csv, math, os, re, sys

def read(path):
    out, r = [], {}
    for line in open(path, encoding="latin-1"):
        if line.startswith("@"):
            if r: out.append(r)
            r = {}
        elif line.strip() and not line.startswith("#"):
            t = line.split()
            r.setdefault(t[0], (t[1] if len(t) > 1 else "", t[-1] if len(t) > 2 else ""))
    return out

def num(r, k):
    try: return float(r[k][0])
    except (KeyError, ValueError): return None

def deg(s, h=1):
    p = [float(x) for x in s.lstrip("+-").split(":")]
    return (-1 if s.startswith("-") else 1) * h * sum(x / 60**i for i, x in enumerate(p))

R = read(sys.argv[1]); print(len(R), "pulsars"); flags = []; sky = []
for r in R:
    n = r["PSRJ"][0]; m = re.match(r"J(\d\d)(\d\d)([+-])(\d\d)(\d\d)?", n)
    if m and "RAJ" in r and "DECJ" in r:
        ra, de = deg(r["RAJ"][0], 15), deg(r["DECJ"][0]); s = -1 if m[3] == "-" else 1
        nra = 15 * (int(m[1]) + int(m[2]) / 60); nde = s * (int(m[4]) + int(m[5] or 0) / 60)
        if abs((ra - nra + 180) % 360 - 180) * math.cos(math.radians(de)) > 1.5 or abs(de - nde) > 1.5:
            flags.append((n, "name does not match position", r["RAJ"][0] + " " + r["DECJ"][0]))
        p = num(r, "P0") or (1 / num(r, "F0") if num(r, "F0") else None)
        if p: sky.append((n, ra, de, p, num(r, "DM")))
    if abs(num(r, "PBDOT") or 0) > 1e-9: flags.append((n, "large PBDOT", r["PBDOT"][0]))
    if abs(num(r, "H3") or 0) > 1e-4: flags.append((n, "large H3 (s)", r["H3"][0]))
    if "PB" in r and "T0" in r and (num(r, "T0") or 0) < 30000: flags.append((n, "T0 is not a date", r["T0"][0]))
    if any(r.get(k, ("", ""))[1] == "msk+24" for k in ("PMELONG", "PMELAT")):
        flags.append((n, "proper motion from msk+24: compare with Table 4", f'{r.get("PMELONG", ("",))[0]} {r.get("PMELAT", ("",))[0]}'))
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "results", "flags.csv")
with open(out, "w", newline="", encoding="utf8") as h:
    w = csv.writer(h); w.writerow(["pulsar", "flag", "value"]); w.writerows(flags)
for x in flags: print(*x, sep=" | ")
