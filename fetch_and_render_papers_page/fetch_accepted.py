"""Read-only fetch of accepted Interp4Discovery papers from OpenReview API v2.
Credentials: env OPENREVIEW_USERNAME / OPENREVIEW_PASSWORD, or OPENREVIEW_TOKEN.
Only GET requests are made, apart from the /login call that obtains a token."""
import json, os, sys, urllib.request, urllib.parse
API = "https://api2.openreview.net"
VENUE = "NeurIPS.cc/2026/Workshop/Interp4Discovery"
out = sys.argv[1]

def req(path, params=None, body=None, token=None):
    url = API + path + ("?" + urllib.parse.urlencode(params) if params else "")
    data = json.dumps(body).encode() if body is not None else None
    r = urllib.request.Request(url, data=data, method="POST" if data else "GET",
                               headers={"Content-Type": "application/json", "User-Agent": "openreview-readonly-client"})
    if token: r.add_header("Authorization", "Bearer " + token)
    with urllib.request.urlopen(r) as resp:
        return json.load(resp)

token = os.environ.get("OPENREVIEW_TOKEN")
if not token:
    token = req("/login", body={"id": os.environ["OPENREVIEW_USERNAME"], "password": os.environ["OPENREVIEW_PASSWORD"]})["token"]

def get_all(params):
    notes, offset = [], 0
    while True:
        d = req("/notes", dict(params, limit=1000, offset=offset), token=token)
        notes += d["notes"]; offset += len(d["notes"])
        if not d["notes"] or offset >= d.get("count", 0): return notes

subs = get_all({"invitation": f"{VENUE}/-/Submission", "details": "replies"})
print("submissions:", len(subs))
accepted = []
for n in subs:
    venueid = n["content"].get("venueid", {}).get("value", "")
    decision = None
    for r in (n.get("details") or {}).get("replies", []):
        if any(i.endswith("/-/Decision") for i in r.get("invitations", [])):
            decision = r["content"].get("decision", {}).get("value")
    is_acc = venueid == VENUE or (decision and "accept" in decision.lower())
    if is_acc:
        accepted.append({"number": n["number"], "title": n["content"]["title"]["value"].strip(),
                         "authors": n["content"].get("authors", {}).get("value", []),
                         "decision": decision, "venueid": venueid})
print("accepted:", len(accepted))
from collections import Counter
print("venueids:", Counter(n["content"].get("venueid", {}).get("value") for n in subs))
json.dump(sorted(accepted, key=lambda x: x["number"]), open(out, "w"), indent=1, ensure_ascii=False)
