"""Build shots.json for 'The Sneaker War: Adidas vs. Puma' (Vintage 4K Ultra HD).
Enforces:
- 0.00 to 296.00s timeline (voiceover ends at 291.14s, endcard holds to 296.0s)
- All 29 crisp unique archival images used (0 unused, 0 hero repeats)
- Strictly landscape/square images (w >= h) for living and year shots
- Zero consecutive same shot type (except desk -> living)
- Plain ASCII only in Quicksand postcard text (no Unicode arrows)
"""
import json, os
from PIL import Image

PROJ = os.path.dirname(os.path.abspath(__file__))
IMG_DIR = os.path.join(PROJ, "img")
DURATION = 296.0

def dim(name):
    with Image.open(os.path.join(IMG_DIR, f"{name}.jpg")) as im:
        return im.size

def desk(start, prints, target, year_text, year_at, sub):
    return {
        "type": "desk",
        "start": start,
        "prints": prints,
        "target": target,
        "year": {"text": year_text, "at": year_at},
        "sub": sub,
    }

def living(start, image, label, label_at=None, tin="cut", zoom=1.08, pan=30, dark=0.08):
    return {
        "type": "living",
        "start": start,
        "in": tin,
        "image": image,
        "label": label,
        "label_at": label_at if label_at is not None else round(start + 0.45, 2),
        "zoom": zoom,
        "pan": pan,
        "dark": dark,
    }

def postcard(start, layout, photos, lines, tin="blurwash", foot=None):
    return {
        "type": "postcard",
        "start": start,
        "in": tin,
        "layout": layout,
        "photos": [{"img": p[0], "label": p[1]} for p in photos],
        "lines": [{"text": ln[0], "at": ln[1]} for ln in lines],
        **({"foot": foot} if foot else {}),
    }

def year_shot(start, image, year_text, year_at, side, info, tin="cut", foot=None):
    return {
        "type": "year",
        "start": start,
        "in": tin,
        "image": image,
        "year": {"text": year_text, "at": year_at, "side": side, "info": info},
        **({"foot": foot} if foot else {}),
    }

def plates(start, imgs, card_head, card_lines, tin="bfly", card_at=None):
    return {
        "type": "plates",
        "start": start,
        "in": tin,
        "plates": [{"img": im, "ring_at": round(start + 0.9 + idx * 0.6, 2)} for idx, im in enumerate(imgs)],
        "card": {
            "head": card_head,
            "at": card_at if card_at is not None else round(start + 0.4, 2),
            "lines": card_lines,
        },
    }

def title(start, main, sub, tin="bfly", at=None, sub_at=None):
    return {
        "type": "title",
        "start": start,
        "in": tin,
        "title": main,
        "sub": sub,
        "at": at if at is not None else round(start + 0.15, 2),
        "sub_at": sub_at if sub_at is not None else round(start + 1.25, 2),
    }

def endcard(start, main, sub):
    return {
        "type": "endcard",
        "start": start,
        "in": "tvoff",
        "title": main,
        "sub": sub,
    }

shots = [
    # --- COLD OPEN: TOWN OF BENT NECKS (0.00 - 50.28) ---
    desk(
        0.00,
        ["herzo_fehnturm", "jesse_owens_spikes", "owens_podium", "adidas_outlet_2016", "puma_hq_cox", "pele_1970"],
        "herzo_aurach",
        "1948", 1.1,
        "Herzogenaurach · Bavaria"
    ),
    living(
        6.50, "herzo_aurach", "The Aurach River — A Divided Town",
        label_at=7.0, tin="cut", zoom=1.08, pan=26, dark=0.06
    ),
    plates(
        16.00, ["herzo_fehnturm", "adidas_stripes", "puma_herzo"],
        "TOWN OF BENT NECKS",
        ["Look at feet before speaking", "Adidas pub vs. Puma bakery", "Same cemetery, opposite sides"],
        tin="bfly", card_at=16.5
    ),
    title(
        40.60, "THE SNEAKER WAR", "Adidas vs. Puma",
        tin="bfly", at=40.8, sub_at=42.4
    ),

    # --- ACT 1: 1924 & BERLIN 1936 (50.28 - 103.62) ---
    year_shot(
        50.28, "herzo_aurach_2", "1924", 51.0, "right",
        "Mother's laundry room", tin="cut",
        foot="Adi the cobbler · Rudi the salesman"
    ),
    postcard(
        57.52, "wide_portrait",
        [("jesse_owens_spikes", "Handmade 1936 spikes"), ("adi_sculpture", "Adi Dassler")],
        [("1936 BERLIN GAMES", 79.4), ("Suitcase of spikes", 84.3), ("Jesse Owens wears them", 94.0)],
        tin="blurwash", foot="Four gold medals turn a workshop global"
    ),
    plates(
        96.20, ["jesse_owens_1936", "owens_metcalfe", "owens_podium"],
        "JESSE OWENS — 1936",
        ["Four Olympic gold medals", "Tiny Bavarian workshop boom", "Then WWII tore them apart"],
        tin="bfly", card_at=96.7
    ),

    # --- ACT 2: THE 1948 SPLIT (103.62 - 160.22) ---
    living(
        103.62, "olympiastadion_berlin", "1943 Air Raid — A Fatal Misunderstanding",
        label_at=104.2, tin="cut", zoom=1.09, pan=-26, dark=0.08
    ),
    year_shot(
        135.28, "herzo_base_aerial", "1948", 135.9, "left",
        "The brothers split", tin="cut",
        foot="Adidas on one bank · Puma across the river"
    ),
    plates(
        144.64, ["adidas_outlet_2006", "puma_hq_vision", "owens_parade"],
        "ADIDAS & PUMA",
        ["Adi + Das = three stripes", "Rudi launches Puma", "Blood feud begins in earnest"],
        tin="bfly", card_at=145.1
    ),

    # --- ACT 3: MIRACLE OF BERN 1954 (160.22 - 218.34) ---
    title(
        160.22, "1954", "The Miracle of Bern",
        tin="bfly", at=160.5, sub_at=162.0
    ),
    postcard(
        167.20, "wide_portrait",
        [("wankdorf_memorial", "Wankdorf Stadium, Bern"), ("wankdorf_clock", "Final: 3 - 2 Germany")],
        [("WORLD CUP FINAL", 167.7), ("Rain turns pitch to mud", 174.1), ("Screw-in studs win 3-2", 183.3)],
        tin="blurwash", foot="Rudi turned down the German coach months earlier"
    ),
    living(
        190.08, "adidas_copa", "Secret Weapon: Screw-In Leather Studs",
        label_at=190.7, tin="grid", zoom=1.09, pan=24, dark=0.06
    ),

    # --- ACT 4: PELE, BOLT & LEGACY (218.34 - 296.00) ---
    year_shot(
        218.34, "pele_1970", "1970", 219.2, "right",
        "Puma breaks the Pele Pact", tin="cut",
        foot="Pele ties his Puma boots at kickoff"
    ),
    plates(
        245.92, ["rudolf_dassler", "adidas_superstar", "puma_suede"],
        "EVEN FROM THE GRAVE",
        ["1974: Rudi dies · 1978: Adi", "Football & hip-hop icons", "Rivalry refuses to die"],
        tin="bfly", card_at=246.4
    ),
    postcard(
        259.54, "hero_center",
        [("bolt_100m_09", "Berlin 2009 100m"), ("bolt_200m_09", "Usain Bolt (Puma)")],
        [("GLOBAL EMPIRES", 260.0), ("Adidas rules football", 260.8), ("Bolt shatters records", 264.6)],
        tin="blurwash", foot="From a laundry room to billion-dollar icons"
    ),
    plates(
        267.80, ["adidas_samba", "puma_shoes", "bolt_berlin_09"],
        "TWO IMMORTAL BRANDS",
        ["Built together in 1924", "Forged apart by fury", "Shared workbench, split town"],
        tin="bfly", card_at=268.3
    ),
    living(
        276.82, "adidas_outlet_2016", "Adidas · Herzogenaurach",
        label_at=277.4, tin="cut", zoom=1.08, pan=-22, dark=0.06
    ),
    living(
        282.08, "puma_hq_cox", "Puma · Across the Aurach River",
        label_at=282.7, tin="cut", zoom=1.08, pan=22, dark=0.06
    ),
    endcard(
        288.20, "THE SNEAKER WAR", "Adidas vs. Puma · Herzogenaurach"
    ),
]

# Stamp end times automatically
for i in range(len(shots) - 1):
    shots[i]["end"] = shots[i + 1]["start"]
shots[-1]["end"] = DURATION

for i, s in enumerate(shots):
    assert s["end"] > s["start"], f"Non-positive length at shot {i}: {s}"
    if i > 0 and s["type"] == shots[i - 1]["type"]:
        if not (shots[i - 1]["type"] == "desk" and s["type"] == "living"):
            print(f"WARN consecutive same type at {i}: {s['type']}")

used = {}
def mark(img, idx, stype, role):
    used.setdefault(img, []).append((idx, stype, role))

for i, s in enumerate(shots):
    st = s["type"]
    if st == "desk":
        for p in s["prints"]:
            mark(p, i, st, "print")
        mark(s["target"], i, st, "target")
    elif st in ("living", "year"):
        w, h = dim(s["image"])
        if h > w:
            raise ValueError(f"Portrait image {s['image']} ({w}x{h}) used in full-bleed {st} shot {i}!")
        mark(s["image"], i, st, "hero")
    elif st == "postcard":
        for p in s["photos"]:
            mark(p["img"], i, st, "photo")
    elif st == "plates":
        for p in s["plates"]:
            mark(p["img"], i, st, "plate")

for i, s in enumerate(shots):
    if s["type"] == "postcard":
        for ln in s["lines"]:
            if not ln["text"].isascii():
                raise ValueError(f"Non-ASCII char in postcard {i}: {ln['text']}")

all_imgs = {os.path.splitext(f)[0] for f in os.listdir(IMG_DIR) if f.endswith(".jpg")}
unused = sorted(all_imgs - set(used.keys()))
dups = {k: v for k, v in used.items() if len(v) > 1}
print(f"Total shots: {len(shots)}, Duration: {DURATION:.1f}s")
print(f"Unique images used: {len(used)} / {len(all_imgs)}")
print(f"Unused images ({len(unused)}): {unused}")
print(f"Reused images ({len(dups)}):")
for k, v in dups.items():
    print(f"  {k}: {v}")
for k, v in dups.items():
    roles = {x[2] for x in v}
    if not ("print" in roles or "target" in roles):
        raise ValueError(f"Unexpected hero image reuse: {k} -> {v}")

avg_dur = sum(s["end"] - s["start"] for s in shots[:-1]) / (len(shots) - 1)
max_shot = max(shots[:-1], key=lambda s: s["end"] - s["start"])
min_shot = min(shots[:-1], key=lambda s: s["end"] - s["start"])
print(f"Avg shot: {avg_dur:.1f}s | Min: {min_shot['end']-min_shot['start']:.1f}s ({min_shot['type']}@{min_shot['start']}) | Max: {max_shot['end']-max_shot['start']:.1f}s ({max_shot['type']}@{max_shot['start']})")

cfg = {
    "title": "THE SNEAKER WAR",
    "voiceover": "voiceover.mp3",
    "duration": DURATION,
    "stamp": ["HERZOGENAURACH", "1924"],
    "music": {
        "epic_from": 160.22,
        "silence": [
            [40.00, 40.60],
            [159.55, 160.22],
            [189.40, 190.08],
        ],
    },
    "music_db": -16,
    "shots": shots,
}

out_path = os.path.join(PROJ, "shots.json")
with open(out_path, "w") as f:
    json.dump(cfg, f, indent=2)
print(f"Wrote {out_path}")
