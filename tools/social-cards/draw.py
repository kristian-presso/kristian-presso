#!/usr/bin/env python3
"""Draw one wordless cartoon panel with OpenAI's image model, keeping the brand mascot on model.

WHY THIS EXISTS (Kristian, 28/10/2026): "use ChatGPT to make these carousel images, so they look
good and like real cartoons, and then mix it up with the infographic types you can make yourself."
The hand-drawn SVG mascots in cast.py are fine for infographic slides; a story slide needs a real
cartoon scene. This draws that scene, and comic.py typesets our own words over it.

ON MODEL. The mascot sheet in ref/<brand>.png goes to the edits endpoint as a reference image, so
the sprout and the phone keep their shape, colours and face style from panel to panel. A text-only
prompt drifts: by panel three the sprout has grown a stalk and the phone has become a tablet.

NO TEXT IN THE ART. Image models misspell, and our no-invention rule forbids the model writing
copy we did not approve. Every word on a slide is ours, set by comic.py in HTML.

CACHED. An existing output is never redrawn: regenerating is where the money goes.

Usage:
  OPENAI_IMAGE_API_KEY=... draw.py <brand pe|co|kp> "<scene>" <out.jpg> [--size 1024x1536]
  OPENAI_IMAGE_API_KEY=... draw.py --missing      # every spec's cartoon slides without art yet

--missing is what the "Draw cartoon art" GitHub Action runs on every push of a spec: it draws
art/<key>/<n>.jpg for each slide that carries a "scene", at most MAX_PER_RUN images a run, four at
a time, and the Action commits them back. The weekly writer waits for those files, then renders.
Art is stored as JPEG (about a tenth of the PNG) because it is committed to the branch.
"""
import glob, io
import base64, json, mimetypes, os, sys, urllib.error, urllib.request, uuid

HERE = os.path.dirname(os.path.abspath(__file__))
# gpt-image-2 drew every cartoon to 11/11/2026. OpenAI deprecated it on 10/11/2026 and names the 2.6
# models as its replacement (developers.openai.com/api/docs/deprecations, read 25/12/2026).
MODEL = os.environ.get("CARTOON_MODEL", "gpt-image-2.6-flare")
QUALITY = os.environ.get("CARTOON_QUALITY", "medium")

CAST = {
    "co": ("Corey", "sprout.png",
           "a small round lime-green seed character with two leaves on top, a thick dark-green "
           "outline, rosy cheeks, simple dot eyes and two small leaf-like arms"),
    "pe": ("Phoney", "phone.png",
           "a friendly bright-blue smartphone character with a dark-navy outline, a face on its "
           "screen, a small white chevron logo low on the screen, thin arms with round hands and "
           "two short legs with oval feet"),
    "kp": ("the pair of robots", "robots.png",
           "an orange, easily flustered robot with a round antenna and big worried eyes, and a calm "
           "silver-grey robot butler with a black bow tie. Both have thick dark outlines, bendy grey "
           "arms and big round boots"),
}

# US dollars per million tokens, OpenAI's price list, read 25/12/2026: image in, text in, image out.
PRICE = (8.0, 5.0, 30.0)


def cost(usage):
    """What one image cost, from the token counts the API returns, or None when it returns none."""
    if not usage or usage.get("output_tokens") is None:
        return None
    d = usage.get("input_tokens_details") or {}
    img, txt = d.get("image_tokens", 0), d.get("text_tokens", usage.get("input_tokens", 0))
    return (img * PRICE[0] + txt * PRICE[1] + usage["output_tokens"] * PRICE[2]) / 1e6

STYLE = (
    "A polished, funny 2D cartoon panel, like a great newspaper comic or a Pixar storyboard frame: "
    "bold clean outlines, bright saturated colours, cel shading, expressive exaggerated reactions "
    "and a visual gag in the background that rewards a second look. Simple bold-colour background "
    "so it pops on a phone. Leave the top quarter of the frame calm and uncluttered, because a "
    "caption will be set there. No photorealism, no 3D render."
)
BANNED = (
    "Absolutely no text, letters, words, numbers, digits, logos other than the mascot's own screen "
    "chevron, brand names, watermarks, signatures, speech bubbles or captions. Any screen, sign, "
    "paper or chart shows abstract shapes only."
)


def _multipart(fields, files):
    b = uuid.uuid4().hex
    out = []
    for k, v in fields.items():
        out += [f"--{b}\r\nContent-Disposition: form-data; name=\"{k}\"\r\n\r\n{v}\r\n".encode()]
    for k, path in files:
        ct = mimetypes.guess_type(path)[0] or "application/octet-stream"
        out += [f"--{b}\r\nContent-Disposition: form-data; name=\"{k}\"; filename=\"{os.path.basename(path)}\"\r\n"
                f"Content-Type: {ct}\r\n\r\n".encode(), open(path, "rb").read(), b"\r\n"]
    out.append(f"--{b}--\r\n".encode())
    return b"".join(out), f"multipart/form-data; boundary={b}"


def draw(brand, scene, out, size="1024x1536"):
    if os.path.exists(out) and os.path.getsize(out) > 0:
        return "cached"
    key = os.environ.get("OPENAI_IMAGE_API_KEY")
    if not key:
        raise SystemExit("OPENAI_IMAGE_API_KEY is not set")
    name, ref, look = CAST[brand]
    prompt = (f"{STYLE}\n\nThe star is {name}, the character in the reference image: {look}. Keep "
              f"{name} exactly on model - same shape, colours, outline and face style as the "
              f"reference - in a new pose that fits the scene. Other people in the scene are "
              f"simple friendly cartoon humans.\n\nThe scene: {scene.strip()}\n\nHard rules: {BANNED}")
    fields = {"model": MODEL, "prompt": prompt, "size": size, "n": "1"}
    if QUALITY:
        fields["quality"] = QUALITY
    body, ctype = _multipart(fields, [("image[]", os.path.join(HERE, "ref", ref))])
    req = urllib.request.Request("https://api.openai.com/v1/images/edits", data=body,
                                 headers={"Authorization": f"Bearer {key}", "Content-Type": ctype})
    try:
        d = json.load(urllib.request.urlopen(req, timeout=300))
    except urllib.error.HTTPError as e:
        raise SystemExit(f"draw failed {e.code}: {e.read()[:400].decode(errors='replace')}")
    item = d["data"][0]
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    raw = (base64.b64decode(item["b64_json"]) if item.get("b64_json")
           else urllib.request.urlopen(item["url"], timeout=120).read())
    if out.lower().endswith((".jpg", ".jpeg")):
        from PIL import Image
        Image.open(io.BytesIO(raw)).convert("RGB").save(out, "JPEG", quality=86, optimize=True)
    else:
        open(out, "wb").write(raw)
    usd = cost(d.get("usage"))
    return f"{os.path.getsize(out) // 1024}KB" + (f" ${usd:.3f}" if usd is not None else "")


MAX_PER_RUN = int(os.environ.get("DRAW_MAX_PER_RUN", "60"))


def art_path(key, n):
    return os.path.join(HERE, "art", key, f"{n}.jpg")


def missing():
    """Every (brand, scene, out) a spec asks for that has no art yet."""
    todo = []
    for sp in sorted(glob.glob(os.path.join(HERE, "specs", "*.json"))):
        spec = json.load(open(sp))
        if spec.get("brand") not in CAST and spec.get("kind") != "banner":
            continue
        if spec.get("kind") == "banner":
            # A banner shows both mascots, so it goes through banner_art.py (both reference sheets).
            out = art_path(spec["key"], 1)
            if not os.path.exists(out):
                todo.append(("banner", spec["scene"], out, "1536x1024"))
            continue
        for n, s in enumerate(spec.get("slides") or [], 1):
            if s.get("scene") and not os.path.exists(art_path(spec["key"], n)):
                # An infographic's banner is landscape; every carousel panel is portrait.
                size = "1536x1024" if s.get("type") == "infographic" else "1024x1536"
                todo.append((spec["brand"], s["scene"], art_path(spec["key"], n), size))
    return todo


def draw_missing():
    from concurrent.futures import ThreadPoolExecutor
    todo = missing()
    if len(todo) > MAX_PER_RUN:
        print(f"draw: {len(todo)} panels asked for, drawing the first {MAX_PER_RUN} (DRAW_MAX_PER_RUN)")
        todo = todo[:MAX_PER_RUN]
    fails = []

    def one(t):
        try:
            if t[0] == "banner":
                import banner_art
                os.makedirs(os.path.dirname(t[2]), exist_ok=True)
                png = t[2][:-4] + ".png"
                r = banner_art.banner(t[1], png, t[3])
                from PIL import Image
                Image.open(png).convert("RGB").save(t[2], "JPEG", quality=90, optimize=True)
                os.remove(png)
                return f"{os.path.relpath(t[2], HERE)} {r}"
            return f"{os.path.relpath(t[2], HERE)} {draw(*t)}"
        except SystemExit as e:
            fails.append(f"{os.path.relpath(t[2], HERE)}: {e}")
            return None
    with ThreadPoolExecutor(4) as ex:
        for r in ex.map(one, todo):
            if r:
                print("draw:", r)
    for f in fails:
        print("draw FAILED:", f)
    print(f"draw: {len(todo) - len(fails)} drawn, {len(fails)} failed")
    return 1 if fails else 0


if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["--missing"]:
        sys.exit(draw_missing())
    size = "1024x1536"
    if "--size" in a:
        i = a.index("--size"); size = a[i + 1]; del a[i:i + 2]
    brand, scene, out = a
    print(f"draw: {os.path.basename(out)} {draw(brand, scene, out, size)}")
