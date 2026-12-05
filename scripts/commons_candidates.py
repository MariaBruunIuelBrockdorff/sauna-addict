"""Find openly licensed photos on Wikimedia Commons for the Nordic sauna guide.
Writes candidates/<key>_<n>.jpg and candidates/manifest.json (author, licence, source page)."""
import json, os, re, time, urllib.request, urllib.parse, urllib.error
UA = {"User-Agent": "sauna-guide-image-check/1.0 (static site build)"}
Q = {
 "loyly": ["Löyly Helsinki", "Löyly sauna Hernesaari"],
 "allas": ["Allas Sea Pool Helsinki"],
 "kulttuurisauna": ["Kulttuurisauna Helsinki"],
 "rajaportti": ["Rajaportin sauna", "Rajaportti sauna Tampere"],
 "arcticbath": ["Arctic Bath Harads"],
 "lithium": ["Lithium Crystal Sauna Skellefteå", "WasteLand Skellefteå sauna"],
 "solaregg": ["Solar Egg Kiruna", "Solar Egg sauna"],
 "ribersborg": ["Ribersborgs kallbadhus", "Ribersborgs kallbadhus Malmö"],
 "salt": ["SALT Oslo sauna", "SALT Langkaia Oslo"],
 "pust": ["Pust sauna Tromsø", "floating sauna Tromsø"],
 "skylagoon": ["Sky Lagoon Kópavogur", "Sky Lagoon Iceland"],
 "fontana": ["Fontana Laugarvatn", "Laugarvatn Fontana spa"],
}
OK = re.compile(r"^(CC BY(-SA)? [0-9.]+|CC0|Public domain|PD.*|CC BY(-SA)?.*)$", re.I)
def fetch(url):
    for i in range(6):
        try:
            time.sleep(2)
            return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60).read()
        except urllib.error.HTTPError as ex:
            if ex.code != 429: raise
            time.sleep(10 * (i + 1))
    raise SystemExit("rate limited: " + url)
def get(url):
    return json.loads(fetch(url))
os.makedirs("candidates", exist_ok=True)
man = {}
for key, qs in Q.items():
    seen, n = set(), 0
    for q in qs:
        u = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(dict(action="query", generator="search", gsrsearch=q + " filetype:bitmap", gsrnamespace=6, gsrlimit=8, prop="imageinfo", iiprop="url|extmetadata|size", iiurlwidth=960, format="json"))
        pages = get(u).get("query", {}).get("pages", {})
        for p in sorted(pages.values(), key=lambda x: x.get("index", 99)):
            if p["title"] in seen or n >= 3: continue
            seen.add(p["title"]); ii = p["imageinfo"][0]; md = ii.get("extmetadata", {})
            lic = md.get("LicenseShortName", {}).get("value", "")
            if not OK.match(lic.strip()): continue
            artist = re.sub("<[^>]+>", "", md.get("Artist", {}).get("value", "")).strip()
            n += 1; fn = f"candidates/{key}_{n}.jpg"
            open(fn, "wb").write(fetch(ii["thumburl"]))
            man[f"{key}_{n}"] = dict(title=p["title"], page=ii["descriptionurl"], license=lic, licenseurl=md.get("LicenseUrl", {}).get("value", ""), artist=artist, query=q, w=ii.get("width"), h=ii.get("height"))
json.dump(man, open("candidates/manifest.json", "w"), ensure_ascii=False, indent=1)
print(len(man), "candidates")
