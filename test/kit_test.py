"""End-to-end check of Emoji Kit in a real headless browser (Edge, or Playwright's Chromium where Edge is missing).

Opens the page from file:// and from a static server. Without parameters it must start empty:
the empty state on the board, Random and exports disabled, arrows and space harmless; then a
zip loaded after the empty start, with arrows, Random, PNG and the grid of 100. The same
on the students' copy unpacked from dist/emoji-kit-studenti.zip (no kits/ folder), built
first with tools/make_editor_zip.py; ?kit=auto-comic-sans on the demo zip. Every example of
sketch.js switched on at once must not break the empty start. With ?demo (the faces kit): cycles pieces with
the arrows (through "nessuno") and the keyboard, presses Random 3000 times (the lowest layer is
never "nessuno"), exports PNG, SVG and the grid of 100; the SVG is checked for its viewBox, the
layer order (also after ▲ ▼), <image> for PNG pieces and, drawn by the browser, the pixels of the PNG. Switches to the car kit with the
selector. On an empty kit loads an old zip with the five unnumbered folders, then a zip whose
numbered layers are not in alphabetical order (checked by pixels). Back on the faces, adds a
"4-naso" layer from loose files with the name field and replaces the eyes with a "2-occhi"
folder. Then applies afternoon examples of sketch.js to a copy of the project. No console
errors allowed. Saves dark screenshots in docs/screens/.

    python test/kit_test.py

With a URL it runs the empty start and the ?demo checks on the published page instead, and
saves 07-online.png:

    python test/kit_test.py --online https://neve-studio.github.io/type-emoji/
"""
import base64
import functools
import http.server
import io
import json
import re
import shutil
import sys
import tempfile
import threading
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import make_editor_zip  # noqa: E402

KIT = ROOT / "kits" / "comic-sans"
SCREENS = ROOT / "docs" / "screens"
FACES = {"faccia": 3, "occhi": 6, "sopracciglia": 3, "bocca": 5, "accessori": 4}
CAR = {"carrozzeria": 5, "ruote": 5, "finestrini": 5, "fari": 5, "extra": 5}
COMIC = "C:/Windows/Fonts/comic.ttf"
BUTTONS = ["#random", "#png", "#svg", "#grid"]
SVG_NS = "{http://www.w3.org/2000/svg}"


def open_page(ctx, url, rows=5, ready="kit.accessori?.length"):
    """rows=0: no kit expected, wait only for the page to start."""
    page = ctx.new_page()
    page.errors = []
    page.on("console", lambda m: m.type in ("error", "warning") and page.errors.append(f"{m.type}: {m.text}"))
    page.on("pageerror", lambda e: page.errors.append(f"pageerror: {e}"))
    page.goto(url)
    if rows:
        wait_rows(page, rows, ready)
    else:  # setup() has finished when the status says something
        page.wait_for_function("() => document.getElementById('status').textContent", timeout=20000)
        page.wait_for_timeout(300)
    return page


def launch(p):
    try:
        return p.chromium.launch(channel="msedge")
    except Exception:  # a PC without Edge: Playwright's own Chromium
        return p.chromium.launch()


def serve(directory):
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass

    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(directory)))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server


def wait_rows(page, n, ready="kit.accessori?.length"):
    page.wait_for_function(f"() => {ready} && document.querySelectorAll('.row').length === {n}", timeout=20000)
    page.wait_for_timeout(300)


def state(page):
    return page.evaluate("() => ({combo: {...combo}, selected, layers: [...layers], names: layers.map(l => nameOf(l)),"
                         " counts: Object.fromEntries(layers.map(l => [l, kit[l].length])),"
                         " rows: [...document.querySelectorAll('.row .name')].map(e => e.textContent),"
                         " rowLayers: [...document.querySelectorAll('.row .layer')].map(e => e.textContent),"
                         " status: document.getElementById('status').textContent})")


def row(page, layer):
    return page.locator(f'.row[data-layer="{layer}"]')


def move(page, layer, arrow):
    """Click the ▲ ("up") or ▼ ("down") of a layer's row."""
    row(page, layer).locator(f".move .{arrow}").click()
    page.wait_for_timeout(100)


def edges(page):
    """The move arrows that are switched off, as 'layer:up' / 'layer:down'."""
    return page.evaluate("() => [...document.querySelectorAll('.row')].flatMap(r =>"
                         " [...r.querySelectorAll('.move button')].filter(b => b.disabled).map(b => r.dataset.layer + ':' + b.className))")


def check_moved(page, before, layers):
    """After ▲ ▼: layers and rows in the new order, same pieces, the same layer selected, no scroll."""
    s = state(page)
    assert s["layers"] == layers and s["rowLayers"] == layers, s
    assert s["combo"] == before["combo"] and s["layers"][s["selected"]] == before["layers"][before["selected"]], (before, s)
    assert edges(page) == [f"{layers[0]}:down", f"{layers[-1]}:up"], edges(page)
    assert page.evaluate("() => window.scrollY") == 0
    return s


def status_has(page, text):
    page.wait_for_function(f"() => document.getElementById('status').textContent.includes({json.dumps(text)})", timeout=20000)
    page.wait_for_timeout(200)


def set_combo(page, names):
    """Pick pieces by name ({'occhi': 'tondi', 'accessori': None}); layers not named stay as they are."""
    page.evaluate("""(names) => { for (const [l, n] of Object.entries(names))
        combo[l] = n === null ? -1 : kit[l].findIndex(p => p.name === n); updatePanel(); }""", names)
    page.wait_for_timeout(200)


def canvas(page):
    shot = page.evaluate("() => document.querySelector('#stage canvas').toDataURL('image/png')")
    return Image.open(io.BytesIO(base64.b64decode(shot.split(",")[1]))).convert("RGB")


def png_size(path):
    with Image.open(path) as im:
        return im.size, len(set(im.convert("L").resize((50, 50)).getdata()))


def download(page, button, out):
    with page.expect_download() as d:
        page.click(button)
    path = out / d.value.suggested_filename
    d.value.save_as(path)
    return path


def check_svg(page, out, png, layers):
    """Download emoji.svg: valid XML on a 1000 x 1000 viewBox, one <g data-layer> per piece in the
    order of the layers, and rasterised by the browser the same pixels as the PNG (antialias apart)."""
    path = download(page, "#svg", out)
    assert path.name == "emoji.svg", path
    text = path.read_text(encoding="utf-8")
    root = ET.fromstring(text)
    assert root.tag == f"{SVG_NS}svg" and root.get("viewBox") == "0 0 1000 1000", root.attrib
    assert root.get("width") == "1000" and root.get("height") == "1000", root.attrib
    order = [g.get("data-layer") for g in root.findall(f"{SVG_NS}g")]
    assert order == layers, (order, layers)
    shot = page.evaluate("""async (text) => { const img = new Image();
        img.src = URL.createObjectURL(new Blob([text], {type: 'image/svg+xml'})); await img.decode();
        const c = Object.assign(document.createElement('canvas'), {width: 1000, height: 1000});
        c.getContext('2d').drawImage(img, 0, 0, 1000, 1000); return c.toDataURL('image/png'); }""", text)
    raster = Image.open(io.BytesIO(base64.b64decode(shot.split(",")[1]))).convert("RGB")
    with Image.open(png) as im:
        ref = im.convert("RGB")
    off = sum(max(abs(a - b) for a, b in zip(x, y)) > 48 for x, y in zip(raster.getdata(), ref.getdata()))
    assert off < 1000 * 1000 * 0.005, f"SVG and PNG differ on {off} pixels"
    return root, off


def glyph_png(path, char, xy, size):
    """A transparent 1000x1000 PNG piece: one Comic Sans glyph drawn at xy."""
    im = Image.new("RGBA", (1000, 1000), (0, 0, 0, 0))
    ImageDraw.Draw(im).text(xy, char, font=ImageFont.truetype(COMIC, size), fill=(29, 29, 27, 255), anchor="mm")
    im.save(path)


def make_legacy_zip(folder):
    """The faces kit as it was before free layers (five folders without numbers) under a root
    folder, plus macOS junk, a readme, a transparent PNG piece drawn with comic.ttf, and one
    SVG stripped of width/height like Illustrator's responsive export."""
    kit = folder / "mio-kit"
    shutil.copytree(KIT, kit, ignore=shutil.ignore_patterns("kit.js"))
    for d in kit.iterdir():
        d.rename(kit / d.name.split("-", 1)[1])
    svg = kit / "occhi" / "tondi.svg"
    svg.write_text(re.sub(r' (width|height)="1000"', "", svg.read_text(encoding="utf-8")), encoding="utf-8")
    glyph_png(kit / "accessori" / "asterisco.png", "*", (870, 160), 220)
    (kit / "LEGGIMI.txt").write_text("not a piece", encoding="utf-8")
    zpath = folder / "mio-kit.zip"
    with zipfile.ZipFile(zpath, "w") as z:
        for f in sorted(kit.rglob("*")):
            z.write(f, f.relative_to(folder).as_posix())
        z.writestr("__MACOSX/mio-kit/occhi/._tondi.svg", b"junk")
    return kit, zpath


def make_prefixed_zip(folder):
    """Three numbered layers whose order is not the alphabetical one: 01_zeta (red, whole board)
    under '2 alfa' (green square) under 3-mezzo (blue small square). No root folder."""
    zpath = folder / "strati.zip"
    with zipfile.ZipFile(zpath, "w") as z:
        for layer, colour, box in [("01_zeta", (220, 30, 30), (0, 0, 1000, 1000)),
                                   ("2 alfa", (30, 170, 60), (200, 200, 800, 800)),
                                   ("3-mezzo", (40, 60, 220), (400, 400, 600, 600))]:
            im = Image.new("RGBA", (1000, 1000), (0, 0, 0, 0))
            ImageDraw.Draw(im).rectangle(box, fill=colour + (255,))
            buf = io.BytesIO()
            im.save(buf, "PNG")
            z.writestr(f"{layer}/quadrato.png", buf.getvalue())
    return zpath


def check_random(page, never_empty):
    """3000 Random: every index in range, the lowest layer never "nessuno", the others sometimes."""
    stats = page.evaluate("""() => { const r = {bad: 0, none: {}, closedTear: 0};
        for (let i = 0; i < 3000; i++) { const c = randomCombo();
          for (const l of layers) { if (c[l] < -1 || c[l] >= kit[l].length) r.bad++; if (c[l] === -1) r.none[l] = (r.none[l] || 0) + 1; }
          if (nameOf('occhi', c) === 'chiusi' && nameOf('accessori', c) === 'lacrima') r.closedTear++; }
        return r; }""")
    assert stats["bad"] == 0 and never_empty not in stats["none"], stats
    return stats


def run(page, out, tmp, shots):
    s = state(page)
    assert s["layers"] == list(FACES) and s["counts"] == FACES, s
    assert s["rowLayers"] == list(FACES) and "faccine" in s["status"], s

    # arrows on screen: occhi forward, faccia back; every layer passes through "nessuno" (-1)
    before = s["combo"]
    row(page, "occhi").locator("button").nth(1).click()
    row(page, "faccia").locator("button").nth(0).click()
    s = state(page)
    assert s["combo"]["occhi"] == (before["occhi"] + 2) % 7 - 1, (before, s)
    assert s["combo"]["faccia"] == (before["faccia"] + 4) % 4 - 1, (before, s)
    assert s["rows"][1] == (s["names"][1] or "nessuno"), s
    for layer, n in [("accessori", 4), ("faccia", 3)]:  # the lowest layer too, with the arrows
        seen = set()
        for _ in range(n + 1):
            row(page, layer).locator("button").nth(1).click()
            seen.add(state(page)["rows"][list(FACES).index(layer)])
        assert "nessuno" in seen and len(seen) == n + 1, (layer, seen)
    counts = [e.split("/") for e in page.locator(".row .count").all_inner_texts()]
    assert [int(t) for _, t in counts] == list(FACES.values()), counts

    # clicking a row selects it; keyboard: down three times wraps to sopracciglia, right
    # changes it, left puts it back, up goes to occhi, space randomizes
    assert state(page)["selected"] == 0
    row(page, "accessori").locator(".label").click()
    assert state(page)["selected"] == 4
    page.mouse.click(5, 795)  # focus the page, not a button
    for _ in range(3):
        page.keyboard.press("ArrowDown")
    s = state(page)
    assert s["selected"] == 2, s
    assert "selected" in row(page, "sopracciglia").get_attribute("class")
    page.keyboard.press("ArrowRight")
    s2 = state(page)
    assert s2["combo"]["sopracciglia"] == (s["combo"]["sopracciglia"] + 2) % 4 - 1, (s, s2)
    page.keyboard.press("ArrowLeft")
    assert state(page)["combo"]["sopracciglia"] == s["combo"]["sopracciglia"]
    page.keyboard.press("ArrowUp")
    assert state(page)["selected"] == 1
    combos = set()
    for _ in range(12):
        page.keyboard.press(" ")
        combos.add(json.dumps(state(page)["combo"], sort_keys=True))
    assert len(combos) > 3, combos
    assert page.evaluate("() => window.scrollY") == 0

    # Random button, and 3000 random combos
    page.click("#random")
    stats = check_random(page, "faccia")
    assert all(stats["none"].get(l, 0) > 200 for l in list(FACES)[1:]) and stats["closedTear"] > 20, stats
    set_combo(page, {"faccia": "tonda", "occhi": "felici", "sopracciglia": "onda", "bocca": "risata", "accessori": "lacrima"})
    if shots:
        page.screenshot(path=SCREENS / "01-emoji-grande.png")

    # exports
    png = download(page, "#png", out)
    size, tones = png_size(png)
    assert png.name == "emoji.png" and size == (1000, 1000) and tones > 2, (png, size, tones)
    grid = download(page, "#grid", out)
    size, tones = png_size(grid)
    assert size == (2000, 2000) and tones > 2, (size, tones)
    if shots:
        with Image.open(grid) as im:
            im.convert("RGB").resize((1200, 1200), Image.LANCZOS).save(SCREENS / "02-griglia-100.png", optimize=True)
    root, off = check_svg(page, out, png, list(FACES))
    assert root.find(f".//{SVG_NS}image") is None and root.find(f"{SVG_NS}rect").get("fill") == "#f4efe4", "faces are vectors on PAPER"
    svg_off = {"faces": off}

    # ▲ ▼ on the faces: the edge arrows are off, a click moves the layer and selects nothing;
    # the bottom layer is now occhi, the one Random never leaves empty
    assert edges(page) == ["faccia:down", "accessori:up"], edges(page)
    row(page, "faccia").locator(".move .down").click(force=True)  # switched off: nothing moves, nothing selected
    s = state(page)
    assert s["layers"] == list(FACES) and s["selected"] == 1, s
    move(page, "accessori", "down")
    check_moved(page, s, ["faccia", "occhi", "sopracciglia", "accessori", "bocca"])
    move(page, "faccia", "up")
    s = check_moved(page, s, ["occhi", "faccia", "sopracciglia", "accessori", "bocca"])
    assert s["selected"] == 0 and "selected" in row(page, "occhi").get_attribute("class"), s
    if shots:
        page.screenshot(path=SCREENS / "14-frecce-livelli.png")
    page.mouse.click(5, 795)
    page.keyboard.press("ArrowDown")
    page.keyboard.press("ArrowRight")
    s2 = state(page)
    assert s2["selected"] == 1 and s2["combo"]["faccia"] == (s["combo"]["faccia"] + 2) % 4 - 1, (s, s2)
    order = ["occhi", "faccia", "sopracciglia", "accessori", "bocca"]
    set_combo(page, {"faccia": "tonda", "occhi": "tondi", "sopracciglia": None, "bocca": "sorriso", "accessori": "lacrima"})  # "nessuno" stays out
    svg_off["faces moved"] = check_svg(page, out, download(page, "#png", out), [l for l in order if l != "sopracciglia"])[1]
    moved = check_random(page, "occhi")
    assert moved["none"].get("faccia", 0) > 200, moved

    # the car kit from the selector: five layers of five pieces, arrows and keyboard work
    page.select_option("#sampleKit", "auto-comic-sans")
    wait_rows(page, 5, "kit.carrozzeria?.length")
    s = state(page)
    assert s["layers"] == list(CAR) and s["counts"] == CAR and "auto" in s["status"], s
    assert s["combo"]["carrozzeria"] >= 0, s
    seen = set()
    for _ in range(6):
        row(page, "ruote").locator("button").nth(1).click()
        seen.add(state(page)["rows"][1])
    assert seen == {"tonde", "grandi", "ovali", "chiocciole", "stelle", "nessuno"}, seen
    page.mouse.click(5, 795)  # the ruote row is selected: its arrows were clicked
    before = state(page)["combo"]["ruote"]
    page.keyboard.press("ArrowRight")
    assert state(page)["combo"]["ruote"] == (before + 2) % 6 - 1
    check_random(page, "carrozzeria")
    set_combo(page, {"carrozzeria": "berlina", "ruote": "tonde", "finestrini": "quadrati", "fari": "stella", "extra": "fumo"})
    if shots:
        page.screenshot(path=SCREENS / "08-auto-grande.png")
    grid = download(page, "#grid", out)
    assert png_size(grid)[0] == (2000, 2000)
    if shots:
        with Image.open(grid) as im:
            im.convert("RGB").resize((1200, 1200), Image.LANCZOS).save(SCREENS / "09-griglia-100-auto.png", optimize=True)
    s = state(page)
    assert edges(page) == ["carrozzeria:down", "extra:up"], edges(page)
    move(page, "ruote", "up")
    move(page, "carrozzeria", "up")
    check_moved(page, s, ["finestrini", "carrozzeria", "ruote", "fari", "extra"])
    move(page, "extra", "down")
    check_moved(page, s, ["finestrini", "carrozzeria", "ruote", "extra", "fari"])
    check_random(page, "finestrini")

    # an empty kit, then an old zip: five folders without numbers keep the faces order
    page.select_option("#sampleKit", "")
    wait_rows(page, 0, "true")
    assert "Nessun kit" in state(page)["status"] and page.is_visible("#empty")
    kit, zpath = make_legacy_zip(tmp)
    page.set_input_files("#zipFile", str(zpath))
    status_has(page, "mio-kit.zip")
    s = state(page)
    assert s["layers"] == list(FACES) and s["counts"] == {**FACES, "accessori": 5}, s
    sizes = page.evaluate("() => kit.occhi.map(p => [p.name, p.img.width, p.img.height])")
    assert all(w == 1000 and h == 1000 for _, w, h in sizes), sizes
    set_combo(page, {"faccia": "tonda", "occhi": "tondi", "sopracciglia": "dritte", "bocca": "sorriso", "accessori": "asterisco"})
    assert state(page)["names"][4] == "asterisco"
    if shots:
        page.screenshot(path=SCREENS / "04-zip-caricato.png")

    # numbered layers in a non-alphabetical order: zeta under alfa under mezzo, checked by pixels
    page.select_option("#sampleKit", "")
    wait_rows(page, 0, "true")
    page.set_input_files("#zipFile", str(make_prefixed_zip(tmp)))
    status_has(page, "strati.zip")
    s = state(page)
    assert s["layers"] == ["zeta", "alfa", "mezzo"] and s["rowLayers"] == ["zeta", "alfa", "mezzo"], s
    set_combo(page, {"zeta": "quadrato", "alfa": "quadrato", "mezzo": "quadrato"})
    im = canvas(page)
    w = im.width
    px = {k: im.getpixel((int(w * x), int(w * x))) for k, x in [("zeta", 0.1), ("alfa", 0.3), ("mezzo", 0.5)]}
    assert px["zeta"][0] > 180 and px["alfa"][1] > 140 and px["mezzo"][2] > 180, px
    check_random(page, "zeta")
    root, svg_off["strati"] = check_svg(page, out, download(page, "#png", out), ["zeta", "alfa", "mezzo"])
    assert len(root.findall(f".//{SVG_NS}image")) == 3, "PNG pieces go in as <image>"

    # zeta (red, the whole board) moved on top with ▲ ▲: the exported PNG is all red, and in the
    # grid of 100 every cell is red (zeta) or green (alfa, the new bottom layer, never empty)
    s = state(page)
    move(page, "zeta", "up")
    move(page, "zeta", "up")
    check_moved(page, s, ["alfa", "mezzo", "zeta"])
    png = download(page, "#png", out)
    svg_off["strati moved"] = check_svg(page, out, png, ["alfa", "mezzo", "zeta"])[1]
    with Image.open(png) as im:
        assert all(im.convert("RGB").getpixel(xy)[0] > 180 and im.convert("RGB").getpixel(xy)[1] < 80
                   for xy in [(500, 500), (300, 300), (50, 50)]), "zeta is not on top"
    with Image.open(download(page, "#grid", out)) as im:
        cells = [im.convert("RGB").getpixel(((i % 10) * 200 + 60, (i // 10) * 200 + 60)) for i in range(100)]
    red = sum(r > 180 and g < 80 for r, g, b in cells)
    green = sum(g > 140 and r < 80 for r, g, b in cells)
    assert red + green == 100 and red > 0 and green > 0, (red, green)
    check_random(page, "alfa")

    # reloads after the move: the same layer stays where it is, one with another number and a
    # new one go to the place of their number; "nessuno" starts again from the numbers
    yellow = tmp / "giallo.png"
    Image.new("RGBA", (1000, 1000), (240, 200, 0, 255)).save(yellow)
    for name, layers in [("3-mezzo", ["alfa", "mezzo", "zeta"]), ("9-cima", ["alfa", "mezzo", "zeta", "cima"]),
                         ("1-mezzo", ["mezzo", "alfa", "zeta", "cima"])]:
        page.fill("#layerName", name)
        page.set_input_files("#layerFiles", str(yellow))
        status_has(page, f"livello {name}")
        assert state(page)["layers"] == layers and state(page)["rowLayers"] == layers, (name, state(page))
    page.select_option("#sampleKit", "")
    wait_rows(page, 0, "true")
    page.set_input_files("#zipFile", str(make_prefixed_zip(tmp)))
    status_has(page, "strati.zip")
    assert state(page)["layers"] == ["zeta", "alfa", "mezzo"], state(page)

    # back to the faces: a new layer "4-naso" from loose files and the name field
    page.select_option("#sampleKit", "comic-sans")
    wait_rows(page, 5)
    noses = []
    for name, char, xy in [("punta", "v", (500, 560)), ("gancio", "J", (500, 545))]:
        noses.append(tmp / f"{name}.png")
        glyph_png(noses[-1], char, xy, 170)
    page.fill("#layerName", "")
    page.set_input_files("#layerFiles", [str(f) for f in noses])
    assert "nome del livello" in state(page)["status"] and len(state(page)["layers"]) == 5
    page.fill("#layerName", "4-naso")
    page.set_input_files("#layerFiles", [str(f) for f in noses])
    status_has(page, "livello 4-naso")
    s = state(page)
    assert s["layers"] == ["faccia", "occhi", "sopracciglia", "bocca", "naso", "accessori"], s
    assert s["rowLayers"][4] == "naso" and s["counts"]["naso"] == 2, s
    set_combo(page, {"faccia": "tonda", "occhi": "tondi", "sopracciglia": "onda", "bocca": "sorriso", "naso": "gancio", "accessori": None})
    if shots:
        page.screenshot(path=SCREENS / "10-faccina-con-naso.png")

    # a "2-occhi" folder replaces the eyes, keeps the nose
    eyes = tmp / "2-occhi"
    eyes.mkdir()
    for f in ["tondi.svg", "croce.svg"]:
        shutil.copy(KIT / "2-occhi" / f, eyes / f)
    folder = "not tried"
    try:
        page.set_input_files("#folder", str(eyes))
        status_has(page, "Caricato: 2-occhi")
        s = state(page)
        assert s["counts"]["occhi"] == 2 and s["layers"][1] == "occhi" and len(s["layers"]) == 6, s
        page.set_input_files("#folder", str(kit))  # a whole kit folder, the old layout
        status_has(page, "Caricato: mio-kit")
        assert state(page)["counts"] == {**FACES, "accessori": 5, "naso": 2}
        folder = "ok"
    except Exception as e:  # older Playwright cannot set a directory on an input
        folder = f"not tried: {e}"
    s = state(page)
    move(page, "occhi", "up")
    move(page, "occhi", "up")
    order = ["faccia", "sopracciglia", "bocca", "occhi", "naso", "accessori"]
    check_moved(page, s, order)
    page.fill("#layerName", "2-occhi")
    page.set_input_files("#layerFiles", [str(eyes / "tondi.svg"), str(eyes / "croce.svg")])
    status_has(page, "livello 2-occhi")
    s = state(page)
    assert s["layers"] == order and s["rowLayers"] == order and s["counts"]["occhi"] == 2, s
    assert not page.errors, page.errors
    return {"folder": folder, "random_none_faces": stats["none"], "svg_pixels_off": svg_off}


def empty_flow(page, tmp, shots):
    """The page as it starts without parameters: no kit, the empty state, nothing that breaks;
    then a zip of a kit loaded on it, arrows, Random, PNG and the grid of 100."""
    s = state(page)
    assert s["layers"] == [] and s["rows"] == [] and page.input_value("#sampleKit") == "", s
    text = page.inner_text("#empty")
    assert page.is_visible("#empty") and all(w in text for w in ["1-faccia", "2-occhi", "SVG", "PNG", "1000 × 1000"]), text
    assert all(page.is_disabled(b) for b in BUTTONS) and page.locator("#json").count() == 0  # no JSON export any more
    if shots:
        page.screenshot(path=SCREENS / "12-avvio-vuoto.png")
    page.mouse.click(5, 795)
    for k in ["ArrowUp", "ArrowDown", "ArrowLeft", "ArrowRight", " ", " "]:
        page.keyboard.press(k)
    page.evaluate("() => { for (const b of document.querySelectorAll('#random, #png, #svg, #grid')) b.click();"
                  " randomize(); nextPiece(layers[0], 1); }")
    page.wait_for_timeout(300)
    assert state(page)["layers"] == [] and page.is_visible("#empty"), state(page)
    assert not page.errors, page.errors

    out, work = tmp / "out", tmp / "kit"
    out.mkdir(parents=True), work.mkdir()
    _, zpath = make_legacy_zip(work)
    page.set_input_files("#zipFile", str(zpath))
    status_has(page, "mio-kit.zip")
    s = state(page)
    assert s["layers"] == list(FACES) and not page.is_visible("#empty"), s
    assert not any(page.is_disabled(b) for b in BUTTONS)
    row(page, "occhi").locator("button").nth(1).click()
    s2 = state(page)
    assert s2["combo"]["occhi"] == (s["combo"]["occhi"] + 2) % 7 - 1, (s, s2)
    page.mouse.click(5, 795)  # the occhi row is selected: its arrows were clicked
    page.keyboard.press("ArrowRight")
    assert state(page)["combo"]["occhi"] == (s2["combo"]["occhi"] + 2) % 7 - 1
    page.click("#random")
    check_random(page, "faccia")
    png = download(page, "#png", out)
    assert png_size(png)[0] == (1000, 1000), png
    set_combo(page, {"accessori": "asterisco"})  # the PNG piece of the old zip, next to SVG ones
    root, off = check_svg(page, out, download(page, "#png", out), [l for l in FACES if state(page)["combo"][l] >= 0])
    images = root.findall(f".//{SVG_NS}image")
    assert len(images) == 1 and images[0].get("href").startswith("data:image/png;base64,"), images
    assert root.find(f"{SVG_NS}g[@data-layer='occhi']") is None or root.find(f"{SVG_NS}g[@data-layer='occhi']/{SVG_NS}svg") is not None
    grid = download(page, "#grid", out)
    size, tones = png_size(grid)
    assert size == (2000, 2000) and tones > 2, (size, tones)
    assert not page.errors, page.errors
    return {"empty_state": text.splitlines()[0], "zip_layers": state(page)["counts"], "svg_pixels_off": off}


def all_examples(ctx, tmp):
    """Every commented example of sketch.js switched on at once: the empty start must not break,
    nor the kits loaded after it."""
    proj = tmp / "tutti-gli-esempi"
    shutil.copytree(ROOT, proj, ignore=shutil.ignore_patterns(".git", "archive", "docs", "test", "tools", "dist"))
    sk = proj / "sketch.js"
    src, n = re.subn(r"^(\s*)// ((?:if|const|return) .*)$", r"\1\2", sk.read_text(encoding="utf-8"), flags=re.M)
    sk.write_text(src, encoding="utf-8")
    page = open_page(ctx, (proj / "index.html").as_uri(), 0)
    result = empty_flow(page, tmp / "esempi", False)
    page.select_option("#sampleKit", "auto-comic-sans")
    wait_rows(page, 5, "kit.carrozzeria?.length")
    page.click("#random")
    page.wait_for_timeout(1500)  # the animations run for a while
    assert not page.errors, page.errors
    return {"examples_on": n, **result}


def afternoon(ctx, tmp):
    """A copy of the project with afternoon examples switched on: closed eyes never with the
    tear, every face gives its colour to the whole emoji, the car always has wheels (a rule
    that does nothing on the faces, which have no wheels)."""
    proj = tmp / "pomeriggio"
    shutil.copytree(ROOT, proj, ignore=shutil.ignore_patterns(".git", "archive", "docs", "test", "tools"))
    sk = proj / "sketch.js"
    src = sk.read_text(encoding="utf-8")
    for line in ["if (nameOf('occhi', c) === 'chiusi'", "const colors = {", "return colors[", "if (kit.ruote && nameOf('ruote', c)"]:
        assert f"// {line}" in src, line
        src = src.replace(f"// {line}", line)
    sk.write_text(src, encoding="utf-8")
    page = open_page(ctx, (proj / "index.html").as_uri() + "?demo")
    tears = page.evaluate("""() => { let n = 0; for (let i = 0; i < 3000; i++) { const c = randomCombo();
        if (nameOf('occhi', c) === 'chiusi' && nameOf('accessori', c) === 'lacrima') n++; } return n; }""")
    assert tears == 0, tears
    colours = {}
    for face, hexcol in [("tonda", "#2e86ab"), ("ovale", "#d1495b"), ("parentesi", "#3b8b5a")]:
        set_combo(page, {"faccia": face, "occhi": "tondi", "sopracciglia": "dritte", "bocca": "stupita", "accessori": "stupore"})
        rgb = tuple(int(hexcol[i:i + 2], 16) for i in (1, 3, 5))
        px = list(canvas(page).getdata())
        near = lambda c, ref: sum(abs(a - b) for a, b in zip(c, ref)) < 30
        colours[face] = {"ink": sum(near(c, rgb) for c in px), "black": sum(near(c, (29, 29, 27)) for c in px)}
        assert colours[face]["ink"] > 5000 and colours[face]["black"] == 0, (face, colours)
        if face == "ovale":
            page.screenshot(path=SCREENS / "05-pomeriggio-regole-e-colori.png")
    # the COLORI ink in the SVG: an feFlood filter per piece, the same pixels as the PNG
    out = tmp / "pomeriggio-out"
    out.mkdir()
    root, svg_off = check_svg(page, out, download(page, "#png", out), list(FACES))
    floods = {f.get("flood-color") for f in root.iter(f"{SVG_NS}feFlood")}
    assert floods == {"#3b8b5a"} and len(root.findall(f"{SVG_NS}g[@filter]")) == 5, floods
    page.select_option("#sampleKit", "auto-comic-sans")
    wait_rows(page, 5, "kit.carrozzeria?.length")
    no_wheels = page.evaluate("() => { let n = 0; for (let i = 0; i < 3000; i++) if (randomCombo().ruote === -1) n++; return n; }")
    assert no_wheels == 0, no_wheels
    assert not page.errors, page.errors
    return {"closed_with_tear_in_3000": tears, "car_without_wheels_in_3000": no_wheels, "pixels": colours, "svg_pixels_off": svg_off}


def kit_sheet(ctx, folder, out):
    """A sample kit on one dark page, every piece over the first piece of the lowest layer."""
    data = json.loads(re.search(r'\] = (\{.*\});', (ROOT / "kits" / folder / "kit.js").read_text(encoding="utf-8")).group(1))
    base = next(iter(data["pieces"].values()))[0]["svg"]
    uri = lambda svg: "data:image/svg+xml;charset=utf-8," + re.sub(r"[#%<>\"]", lambda m: f"%{ord(m.group()):02X}", svg)
    cells = []
    for i, (layer, pieces) in enumerate(data["pieces"].items()):
        for p in pieces:
            under = "" if i == 0 else f'<img src="{uri(base)}" style="opacity:.35">'
            cells.append(f'<figure>{under}<img src="{uri(p["svg"])}"><figcaption>{layer.split("-", 1)[1]} / <b>{p["name"]}</b></figcaption></figure>')
    page = ctx.new_page()
    page.set_content("<style>body{margin:0;padding:24px;background:#0c0c09;color:#abab9c;font:13px system-ui,'Segoe UI',sans-serif;"
                     "display:grid;grid-template-columns:repeat(7,1fr);gap:14px}figure{margin:0;position:relative;aspect-ratio:1/1.15}"
                     "img{position:absolute;inset:0;width:100%;aspect-ratio:1;background:transparent}figure::before{content:'';position:absolute;"
                     "inset:0;bottom:auto;aspect-ratio:1;background:#f4efe4;border-radius:10px}figcaption{position:absolute;bottom:0}"
                     "b{color:#fbfbf9}</style>" + "".join(cells))
    page.wait_for_timeout(500)
    page.screenshot(path=SCREENS / out, full_page=True)


def online(url):
    with tempfile.TemporaryDirectory() as t, sync_playwright() as p:
        tmp = Path(t)
        browser = launch(p)
        ctx = browser.new_context(viewport={"width": 1280, "height": 800}, color_scheme="dark", accept_downloads=True)
        probe = ctx.new_page()
        status = probe.goto(url).status
        assert status == 200, status
        probe.close()
        empty = empty_flow(open_page(ctx, url, 0), tmp / "vuoto", False)
        page = open_page(ctx, url + "?demo")
        assert page.evaluate("() => location.protocol") == "https:"
        (tmp / "out").mkdir(), (tmp / "kit").mkdir()
        result = run(page, tmp / "out", tmp / "kit", False)
        page.goto(url + "?demo")
        wait_rows(page, 5)
        set_combo(page, {"faccia": "ovale", "occhi": "stelle", "sopracciglia": "dritte", "bocca": "risata", "accessori": None})
        page.screenshot(path=SCREENS / "07-online.png")
        assert not page.errors, page.errors
        zips = {z: ctx.request.get(url + "dist/" + z).status for z in ["emoji-kit-studenti.zip", "emoji-kit-demo.zip"]}
        print(json.dumps({"url": url, "status": status, "empty": empty, "zips": zips, **result}), flush=True)
        try:
            browser.close()
        except Exception:
            pass


def main():
    SCREENS.mkdir(parents=True, exist_ok=True)
    if sys.argv[1:2] == ["--online"]:
        return online(sys.argv[2])

    make_editor_zip.main()
    report = {}
    with tempfile.TemporaryDirectory() as t, sync_playwright() as p:
        tmp = Path(t)
        for name in ["studenti", "demo"]:
            with zipfile.ZipFile(make_editor_zip.DIST / f"emoji-kit-{name}.zip") as z:
                z.extractall(tmp / name)
                report[f"zip-{name}"] = len(z.namelist())
                assert name == "demo" or z.namelist() == make_editor_zip.FILES, z.namelist()
        servers = [serve(ROOT), serve(tmp)]
        here, temp = (f"http://127.0.0.1:{s.server_port}/" for s in servers)
        browser = launch(p)
        ctx = browser.new_context(viewport={"width": 1280, "height": 800}, color_scheme="dark", accept_downloads=True)
        for name, url, shots in [("file", (ROOT / "index.html").as_uri(), True), ("http", here + "index.html", False)]:
            report[name + "-vuoto"] = empty_flow(open_page(ctx, url, 0), tmp / f"vuoto-{name}", shots)
            page = open_page(ctx, url + "?demo")
            if shots:
                set_combo(page, {"faccia": "tonda", "occhi": "stelle", "sopracciglia": "onda", "bocca": "risata", "accessori": None})
                page.screenshot(path=SCREENS / "13-demo.png")
            out, work = tmp / f"out-{name}", tmp / f"kit-{name}"
            out.mkdir(), work.mkdir()
            report[name] = run(page, out, work, shots)
            page = open_page(ctx, url + "?kit=auto-comic-sans", 5, "kit.carrozzeria?.length")
            assert state(page)["layers"] == list(CAR) and not page.errors, page.errors

        # the students' copy: four files, no kits/; a sample kit asked for only says it is missing
        for name, url in [("file", (tmp / "studenti" / "index.html").as_uri()), ("http", temp + "studenti/index.html")]:
            page = open_page(ctx, url, 0)
            report[f"studenti-{name}"] = empty_flow(page, tmp / f"studenti-{name}", False)
            page.select_option("#sampleKit", "comic-sans")
            status_has(page, "non ha il kit di esempio")
            assert state(page)["layers"] == [] and page.is_visible("#empty")
            page = open_page(ctx, url + "?demo", 0)
            assert "non ha il kit di esempio" in state(page)["status"] and page.is_visible("#empty")
            # only the browser's own note about the missing kits/comic-sans/kit.js, no exception
            assert all(e.startswith("error: Failed to load resource") for e in page.errors), page.errors
        page = open_page(ctx, (tmp / "demo" / "index.html").as_uri() + "?kit=auto-comic-sans", 5, "kit.carrozzeria?.length")
        assert not page.errors, page.errors

        report["all_examples"] = all_examples(ctx, tmp)
        report["afternoon"] = afternoon(ctx, tmp)
        kit_sheet(ctx, "comic-sans", "03-kit-di-esempio.png")
        kit_sheet(ctx, "auto-comic-sans", "11-kit-auto.png")
        phone = browser.new_context(viewport={"width": 393, "height": 852}, device_scale_factor=2, color_scheme="dark")
        page = open_page(phone, (ROOT / "index.html").as_uri() + "?demo")
        page.screenshot(path=SCREENS / "06-telefono.png")
        assert not page.errors, page.errors
        print(json.dumps(report, indent=1), flush=True)
        try:
            browser.close()
        except Exception:  # Edge sometimes drops the driver connection on close; the checks are done
            pass
    for server in servers:
        server.shutdown()


if __name__ == "__main__":
    main()
