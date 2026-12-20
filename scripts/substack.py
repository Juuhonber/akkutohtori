"""Hakee Substackin RSS-syötteen ja kirjoittaa 6 uusinta tekstiä substack.json-tiedostoon."""
import json, sys, urllib.request, xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
FEED = "https://juuhonber704461.substack.com/feed"
req = urllib.request.Request(FEED, headers={"User-Agent": "Mozilla/5.0 (akkutohtori-site)"})
try:
    root = ET.fromstring(urllib.request.urlopen(req, timeout=30).read())
except Exception as e:
    # Substack voi estää GitHubin palvelimet. Vanha substack.json jää silloin voimaan.
    print(f"::warning::Substackin syötettä ei saatu ({e}), substack.json jää ennalleen")
    sys.exit(0)
out = []
for it in root.iter("item"):
    d = it.findtext("pubDate")
    out.append({"t": it.findtext("title", "").strip(), "u": it.findtext("link", "").strip(),
                "d": parsedate_to_datetime(d).strftime("%-m/%Y") if d else ""})
with open("substack.json", "w", encoding="utf-8") as f:
    json.dump(out[:6], f, ensure_ascii=False, indent=1)
print(len(out), "items")
