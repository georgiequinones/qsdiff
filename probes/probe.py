import json, sys, urllib.parse as up
cases = json.load(open(sys.argv[1]))
K = "SAMLResponse"
def run(fn):
    out = {}
    for c in cases:
        try: v = fn(c["q"])
        except Exception as e: v = "ERROR: " + type(e).__name__
        out[c["id"]] = v
    return out
res = {
  "python parse_qs[k][0]": run(lambda q: up.parse_qs(q).get(K, [None])[0]),
  "python dict(parse_qsl)[k]": run(lambda q: dict(up.parse_qsl(q)).get(K)),
  "python parse_qs[k] (all)": run(lambda q: ",".join(up.parse_qs(q).get(K, [])) or None),
}
print(json.dumps(res))
