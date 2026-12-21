"""Shrink Natural Earth 50m countries (public domain) to laender.json: one country per line,
ISO 3166 alpha-2 code for the flag, rings as delta-coded integers in 1/100 degree."""
import json, sys

def simplify(r, tol):
    keep = [r[0]]
    for p in r[1:-1]:
        if abs(p[0] - keep[-1][0]) + abs(p[1] - keep[-1][1]) >= tol:
            keep.append(p)
    return keep + [r[-1]] if len(keep) > 3 else r

out = []
for f in json.load(open(sys.argv[1], encoding="utf-8"))["features"]:
    p, g = f["properties"], f["geometry"]
    if p["ADM0_A3"] == "ATA":
        continue
    rings = []
    for poly in g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]:
        for ring in poly:
            flat, x, y = [], 0, 0
            for lon, lat in simplify(ring, 0.04):
                a, b = round(lon * 100), round(lat * 100)
                flat += [a - x, b - y]
                x, y = a, b
            rings.append(flat)
    iso = next((c for c in (p.get("ISO_A2_EH"), p.get("ISO_A2"), p.get("WB_A2")) if c and c != "-99"), "").lower()
    out.append(json.dumps({"n": p.get("NAME_DE") or p["NAME"], "e": p.get("NAME_EN") or p["NAME"], "i": iso, "r": rings}, ensure_ascii=False, separators=(",", ":")))
open("laender.json", "w", encoding="utf-8", newline="\n").write("[\n" + ",\n".join(out) + "\n]\n")
