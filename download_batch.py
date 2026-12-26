import urllib.request, urllib.parse, json, re, time, io, os
from PIL import Image

OUT_DIR = "/home/antigravity/Documents/Documentary/sneaker_war/img"
CREDITS_PATH = "/home/antigravity/Documents/Documentary/sneaker_war/credits.json"
os.makedirs(OUT_DIR, exist_ok=True)

WANT = {
    "rudolf_dassler": "Rudolf-Dassler.jpg",
    "adi_sculpture": "Adi.dassler Skulptur.jpg",
    "herzo_aurach": "Herzogenaurach Aurach.jpg",
    "herzo_aurach_2": "Herzogenaurach - Mittlere Aurach - 01.jpg",
    "herzo_fehnturm": "Herzogenaurach Hauptstraße Fehnturm.jpg",
    "herzo_base_aerial": "Herzo Base (Herzogenaurach) Luftaufnahme (2021).jpg",
    "adidas_outlet_2016": "Herzogenaurach - Adidas - 2016.jpg",
    "adidas_outlet_2006": "Adidas-factory-outlet-Herzogenaurach.jpg",
    "adidas_stripes": "Adidas Mitarbeiterrestaurant Stripes Herzogenaurach.jpg",
    "puma_hq_cox": "Daniel Cox - Puma Headquarters in Herzogenaurach (DEU).jpg",
    "puma_hq_vision": "PUMAVision Headquarters Herzogenaurach.jpg",
    "puma_herzo": "Puma-herzogenaurach.JPG",
    "jesse_owens_1936": "Jesse Owens 1936.jpg",
    "jesse_owens_spikes": "Spikes from Jesse Owens, 1936.jpg",
    "owens_metcalfe": "Olympic sprinters Owens Metcalfe and Wykoff 1936.jpg",
    "owens_podium": "Bundesarchiv Bild 183-G00630, Sommerolympiade, Siegerehrung Weitsprung.jpg",
    "olympiastadion_berlin": "Berlin Jun 2012 070 (Olympiastadion).JPG",
    "owens_parade": "Canyon of Heroes - Sep 3 1936 - Jesse Owens & US Olympic Team.JPG",
    "wankdorf_clock": "Wankdorf 1954 world cup final match clock.jpg",
    "wankdorf_memorial": "Stade de Suisse, Wankdorf with 1954 World Cup memorial.jpg",
    "pele_1970": "Pele celebrating 1970.jpg",
    "bolt_berlin_09": "Usain Bolt Berlin 2009.JPG",
    "bolt_200m_09": "Usain Bolt, David Alerte 200 m final Berlin 2009.jpg",
    "bolt_100m_09": "100 m final Berlin 2009.JPG",
    "adidas_samba": "Adidas Samba original sneaker March- 2024.jpg",
    "adidas_superstar": "Adidas Superstar.JPG",
    "adidas_copa": "Adidas Copa Mundial.jpg",
    "puma_suede": "Puma Suede.jpg",
    "puma_shoes": "Puma shoes.jpg",
}

def clean(s): return re.sub(r"<[^>]+>", "", s or "").strip()[:80]
UA = {"User-Agent": "vintage-documentary-skill/1.0 (educational history video)"}

titles_list = list(WANT.values())
by_norm = {("File:" + v).replace("_", " "): k for k, v in WANT.items()}
meta_map = {}

for i in range(0, len(titles_list), 25):
    batch = titles_list[i:i+25]
    q = {
        "action": "query", "format": "json",
        "titles": "|".join("File:" + t for t in batch),
        "prop": "imageinfo", "iiprop": "url|size|extmetadata",
        "iiurlwidth": "1920", "redirects": "1"
    }
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(q)
    for attempt in range(5):
        try:
            raw = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30).read()
            data = json.loads(raw)
            break
        except Exception as e:
            print(f"Batch {i} attempt {attempt+1} err: {e}")
            time.sleep(8 * (attempt + 1))
    else:
        continue
    norm_map = {x["to"]: x["from"] for x in data.get("query", {}).get("normalized", [])}
    redir_map = {x["to"]: x["from"] for x in data.get("query", {}).get("redirects", [])}
    for p in data.get("query", {}).get("pages", {}).values():
        t = p.get("title", "")
        orig = t
        for _ in range(4):
            orig = redir_map.get(orig, norm_map.get(orig, orig))
        key = by_norm.get(orig.replace("_", " ")) or by_norm.get(t.replace("_", " "))
        if key and "imageinfo" in p:
            meta_map[key] = (t[5:], p["imageinfo"][0])
    time.sleep(2.0)

print(f"Resolved metadata for {len(meta_map)} / {len(WANT)} files")
credits = {}

for key, (title, ii) in meta_map.items():
    dest = os.path.join(OUT_DIR, f"{key}.jpg")
    dl_url = ii.get("thumburl") or ii.get("url")
    for attempt in range(4):
        try:
            b = urllib.request.urlopen(urllib.request.Request(dl_url, headers=UA), timeout=45).read()
            im = Image.open(io.BytesIO(b)).convert("RGB")
            if im.width > 1920:
                im = im.resize((1920, int(im.height * 1920 / im.width)), Image.LANCZOS)
            im.save(dest, quality=91)
            md = ii.get("extmetadata", {})
            credits[key] = {
                "file": title,
                "licence": clean(md.get("LicenseShortName", {}).get("value", "")),
                "author": clean(md.get("Artist", {}).get("value", "")),
                "source": ii.get("descriptionurl", ""),
                "size": list(im.size),
            }
            print(f"OK   {key:24s} {im.size[0]:4d}x{im.size[1]:<4d}  {credits[key]['licence']}")
            break
        except Exception as e:
            if "429" in str(e):
                time.sleep(8 * (attempt + 1))
            else:
                print(f"FAIL {key}: {e}")
                break
    time.sleep(0.55)

json.dump(credits, open(CREDITS_PATH, "w"), indent=1, ensure_ascii=False)
print(f"\nTotal saved in credits.json: {len(credits)}")
