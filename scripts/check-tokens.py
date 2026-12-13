"""Verify every market-panel token is covered and the package references are coherent."""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIENT = os.path.join(ROOT, "client.js")
MARKET = os.path.expandvars(os.path.join(os.environ.get("USERPROFILE", ""), ".dsh", "profiles", "desktop", "node_modules", "dshmarket", "client", "client.js"))

problems = []
src = open(CLIENT, encoding="utf-8").read()
palette = set(re.findall(r"'(--dsw-[a-z0-9-]+)': \['", src))

if os.path.exists(MARKET):
    market = open(MARKET, encoding="utf-8").read()
    used = set(re.findall(r"--dsw-(?:alias|specific)-[a-z0-9-]+", market))
    missing = sorted(t for t in used if t.startswith("--dsw-alias-") and t not in palette)
    print(f"market tokens used: {len(used)}; covered by theme: {len(used) - len(missing)}")
    if missing:
        problems.append("missing market tokens: " + ", ".join(missing))
else:
    print("market bundle not found; skipped live token comparison")

for required in ("--dshm-sticky-bg", "--dshm-stuck-bg"):
    if required not in src:
        problems.append("missing " + required)
if "background-color: #FFFDF8" not in src or "background-color: #0D1220" not in src:
    problems.append("market dialog surface is not opaque per mode")
if "data-columbina-theme" not in src or "dataset[MARKER]" not in src:
    problems.append("marker attribute mismatch")

pkg = json.load(open(os.path.join(ROOT, "package.json"), encoding="utf-8"))
for field in ("name", "version", "exports", "dsh"):
    if field not in pkg:
        problems.append("package.json missing " + field)
exports = pkg["exports"]
if exports.get("./assets/*") != "./lib/assets/*":
    problems.append("assets export must map ./assets/* to ./lib/assets/*")
client_manifest = pkg["dsh"]["client"]
if client_manifest.get("platform") != "web" or not client_manifest.get("immediately"):
    problems.append("dsh.client needs platform=web and immediately=true")

for url in ("wallpaper-light.webp", "wallpaper-dark.webp", "cover.webp", "portrait.webp"):
    if not os.path.exists(os.path.join(ROOT, "lib", "assets", url)):
        problems.append("missing asset " + url)
    if url.startswith("wallpaper") and url not in src:
        problems.append("client.js does not reference " + url)

for remote in re.findall(r"https?://[^\"'\s)]+", src):
    problems.append("runtime remote reference: " + remote)

skin = json.load(open(os.path.join(ROOT, "skin.json"), encoding="utf-8"))
if skin.get("id") != "columbina":
    problems.append("skin.json id must be columbina")

print("palette tokens:", len(palette))
if problems:
    print("FAIL")
    for p in problems:
        print(" -", p)
    sys.exit(1)
print("OK: package coherent, market tokens covered")
