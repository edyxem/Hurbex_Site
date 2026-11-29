"""Turns the raw images of sources/ into light images for the website, in public/.

Run it again only when an image of sources/ changes:  python scripts/prepare_images.py
Needs Python 3 with Pillow (pip install pillow).

- sources/jaquettes/*.jpg   -> public/jaquettes/*.webp   (the drifting cover wall)
                            -> src/data/covers.json      (their order on the wall)
- sources/captures/fr|en/*.png -> public/captures/fr|en/<name>-1600.webp and -960.webp
- sources/amis/av, cv       -> public/amis/av, cv (*.webp)
- sources/brand             -> public/brand + public/favicon.png
"""
import json
import pathlib

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "sources"
PUB = ROOT / "public"

# Online games that should show up all over the wall (same list as the mockup, maquette/gen_pages.py).
ONLINE = {"2767030", "1203220", "2507950", "2074920", "236390", "291550", "444090", "594650",
          "1172620", "548430", "582660", "1063730", "761890", "2429640", "306130", "1962663",
          "2669320", "2437170"}


def save_webp(img, path, quality=78):
    path.parent.mkdir(parents=True, exist_ok=True)
    img.save(path, "WEBP", quality=quality, method=6)


def covers():
    ids = sorted(p.stem for p in (SRC / "jaquettes").glob("*.jpg"))
    for i in ids:
        save_webp(Image.open(SRC / "jaquettes" / f"{i}.jpg").convert("RGB"), PUB / "jaquettes" / f"{i}.webp", 72)
    online = [i for i in ids if i.startswith("x-") or i in ONLINE]
    rest = [i for i in ids if i not in online]
    order = []
    while online or rest:  # one online game, then four others, like the mockup
        if online:
            order.append(online.pop(0))
        order.extend(rest[:4])
        rest = rest[4:]
    (ROOT / "src" / "data" / "covers.json").write_text(json.dumps(order), encoding="utf-8")
    print(len(order), "covers")


def captures():
    for lang in ("fr", "en"):
        for png in sorted((SRC / "captures" / lang).glob("*.png")):
            img = Image.open(png).convert("RGB")
            for w in (1600, 960):
                h = round(img.height * w / img.width)
                save_webp(img.resize((w, h), Image.LANCZOS), PUB / "captures" / lang / f"{png.stem}-{w}.webp", 80)
    print("captures done")


def friends():
    for p in (SRC / "amis" / "av").glob("*.jpg"):
        img = Image.open(p).convert("RGB")
        side = min(img.size)
        img = img.crop(((img.width - side) // 2, (img.height - side) // 2,
                        (img.width + side) // 2, (img.height + side) // 2)).resize((96, 96), Image.LANCZOS)
        save_webp(img, PUB / "amis" / "av" / f"{p.stem}.webp", 82)
    for p in (SRC / "amis" / "cv").glob("*.jpg"):
        save_webp(Image.open(p).convert("RGB"), PUB / "amis" / "cv" / f"{p.stem}.webp", 78)
    # The mockup shows Valorant, which has no vertical cover in sources/amis/cv:
    # cut it from the middle of its banner (the banner is the cover on a blurred background).
    ban = Image.open(SRC / "jaquettes" / "x-valorant.jpg").convert("RGB")
    w = round(ban.height * 2 / 3)
    left = (ban.width - w) // 2
    save_webp(ban.crop((left, 0, left + w, ban.height)), PUB / "amis" / "cv" / "valorant.webp", 82)
    print("friends done")


def brand():
    (PUB / "brand").mkdir(parents=True, exist_ok=True)
    Image.open(SRC / "brand" / "hurbex-logo.png").save(PUB / "brand" / "hurbex-logo.png", optimize=True)
    mark = Image.open(SRC / "brand" / "hurbex-mark.png").convert("RGBA")
    side = max(mark.size)
    square = Image.new("RGBA", (side, side), (0, 0, 0, 0))
    square.paste(mark, ((side - mark.width) // 2, (side - mark.height) // 2))
    square.resize((64, 64), Image.LANCZOS).save(PUB / "favicon.png", optimize=True)
    square.resize((180, 180), Image.LANCZOS).save(PUB / "apple-touch-icon.png", optimize=True)
    print("brand done")


if __name__ == "__main__":
    covers()
    captures()
    friends()
    brand()
