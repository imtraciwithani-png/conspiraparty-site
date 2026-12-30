#!/usr/bin/env python3
"""Weekly refresh for tiktoks.html.

Checks every video in data/tiktoks.json, updates view counts, and saves fresh
thumbnails locally (TikTok's thumbnail URLs expire). Can also vet new candidate
URLs before you add them.

Usage:
  python3 scripts/refresh_tiktoks.py                 # check + update data/tiktoks.json
  python3 scripts/refresh_tiktoks.py --dry-run       # report only, change nothing
  python3 scripts/refresh_tiktoks.py --check URL ... # vet candidate URLs (prints stats)
  python3 scripts/refresh_tiktoks.py --no-thumbs     # skip thumbnail downloads

How "live" is decided: TikTok's oEmbed endpoint (https://www.tiktok.com/oembed?url=...)
is called for every video, but as of Dec 2026 it returns HTTP 200 with a generic
player even for deleted or made-up IDs, and no title/author/thumbnail. So a video
is marked live only when oEmbed answers AND the public video page's embedded data
reports statusCode 0 with the video present. Dead videos get "live": false and the
page hides them; swap in a replacement and delete the entry.

Only public pages are read. No login, no paid API.
"""
import argparse, datetime, json, os, re, subprocess, sys, urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data", "tiktoks.json")
THUMBS = os.path.join(ROOT, "assets", "tiktoks")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36"
BLOCKED_CREATORS = {"happyplaceink"}


def get(url, binary=False):
    r = subprocess.run(["curl", "-sL", "-A", UA, "--max-time", "30", "-w", "\n%{http_code}", url], capture_output=True)
    body = r.stdout
    nl = body.rfind(b"\n")
    code = body[nl + 1:].decode(errors="ignore").strip()
    body = body[:nl] if nl >= 0 else b""
    return code, (body if binary else body.decode("utf-8", errors="ignore"))


def check(url):
    url = url.split("?")[0]
    m = re.search(r"tiktok\.com/@([\w.]+)/(?:video|photo)/(\d+)", url)
    if not m:
        return {"url": url, "live": False, "error": "not a TikTok video URL"}
    user, vid = m.group(1), m.group(2)
    oe_code, oe_body = get("https://www.tiktok.com/oembed?url=" + urllib.parse.quote(url, safe=""))
    try:
        oe = json.loads(oe_body)
    except Exception:
        oe = {}
    oembed_ok = oe_code == "200" and str(oe.get("embed_product_id", "")) == vid
    _, page = get(url)
    info = {"url": url, "id": vid, "creator": "@" + user, "oembedOk": oembed_ok}
    mm = re.search(r'id="__UNIVERSAL_DATA_FOR_REHYDRATION__"[^>]*>(.*?)</script>', page, re.S)
    vd = {}
    if mm:
        try:
            vd = json.loads(mm.group(1)).get("__DEFAULT_SCOPE__", {}).get("webapp.video-detail", {})
        except Exception:
            vd = {}
    item = (vd.get("itemInfo") or {}).get("itemStruct") or {}
    status = vd.get("statusCode")
    info["pageStatus"] = status
    info["live"] = bool(oembed_ok and status == 0 and item)
    if user.lower() in BLOCKED_CREATORS:
        info["live"] = False
        info["error"] = "blocked creator"
    if item:
        stats = item.get("stats") or {}
        info["views"] = stats.get("playCount")
        info["likes"] = stats.get("diggCount")
        info["caption"] = item.get("desc")
        author = item.get("author") or {}
        info["authorName"] = author.get("nickname")
        v = item.get("video") or {}
        info["_covers"] = [v.get(k) for k in ("originCover", "cover", "dynamicCover") if isinstance(v.get(k), str)]
        if isinstance(oe.get("thumbnail_url"), str):
            info["_covers"].insert(0, oe["thumbnail_url"])
    if oe.get("title"):
        info["oembedTitle"] = oe["title"]
    return info


def save_thumb(vid, covers):
    try:
        from PIL import Image
    except ImportError:
        Image = None
    os.makedirs(THUMBS, exist_ok=True)
    tmp = os.path.join(THUMBS, vid + ".tmp")
    for c in covers or []:
        code, body = get(c, binary=True)
        if code != "200" or len(body) < 1000:
            continue
        with open(tmp, "wb") as f:
            f.write(body)
        out = os.path.join(THUMBS, vid + ".webp")
        try:
            if Image:
                im = Image.open(tmp).convert("RGB")
                w = 480
                im = im.resize((w, int(im.height * w / im.width)))
                im.save(out, "WEBP", quality=72)
            else:
                os.replace(tmp, os.path.join(THUMBS, vid + ".jpg"))
                return "assets/tiktoks/" + vid + ".jpg"
        except Exception:
            continue
        finally:
            if os.path.exists(tmp):
                os.remove(tmp)
        return "assets/tiktoks/" + vid + ".webp"
    return None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--no-thumbs", action="store_true")
    ap.add_argument("--check", nargs="+", metavar="URL")
    a = ap.parse_args()

    if a.check:
        for u in a.check:
            info = check(u)
            info.pop("_covers", None)
            print(json.dumps(info, ensure_ascii=False))
        return

    data = json.load(open(DATA, encoding="utf-8"))
    today = datetime.date.today()
    dead, changed = [], 0
    for v in data.get("videos", []):
        info = check(v["url"])
        was = v.get("live", True)
        v["oembedOk"] = info.get("oembedOk", False)
        v["live"] = info["live"]
        if info["live"]:
            if isinstance(info.get("views"), int):
                if v.get("views") != info["views"]:
                    changed += 1
                v["views"] = info["views"]
                v["viewsChecked"] = today.isoformat()
            if not a.no_thumbs and not a.dry_run:
                t = save_thumb(v["id"], info.get("_covers"))
                if t:
                    v["thumbnail"] = t
        else:
            dead.append(v)
        flag = "LIVE" if info["live"] else "DEAD"
        print(f"{flag}  {v['section']:<9} {v['creator']:<26} views={info.get('views')}  {v['title'][:60]}")
    if not a.dry_run:
        data["updated"] = today.isoformat()
        data["updatedLabel"] = f"{today:%B} {today.day}, {today.year}"
        with open(DATA, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
            f.write("\n")
    print(f"\n{len(data.get('videos', []))} videos checked, {len(dead)} dead, {changed} view counts changed."
          + (" (dry run, nothing written)" if a.dry_run else " data/tiktoks.json updated."))
    if dead:
        print("Replace these (live: false, hidden on the page):")
        for v in dead:
            print("  -", v["url"])


if __name__ == "__main__":
    sys.exit(main())
