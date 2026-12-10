"""Final print files: US Letter and A4 PDFs, each under Etsy's 20 MB limit.

1. Makes print-sized copies of the artwork in build/print/ (line art as 16-level grey PNG at most 1800 px,
   covers as high-quality JPEG) and points a copy of build/book.html at them.
2. Renders the US Letter PDF with tools/render.js.
3. Builds the A4 PDF from it with pypdf: each Letter page is scaled to the A4 width (97.3%) and centred,
   and the bands above and below are filled with the page's own edge colour (ivory inside, cover colours on covers).
   The pages stay vector; nothing is re-rendered.

    python3 tools/build_book.py && python3 tools/make_print_pdfs.py
"""
import re, subprocess
from pathlib import Path
from PIL import Image
from pypdf import PdfReader, PdfWriter, PageObject, Transformation
from pypdf.generic import DecodedStreamObject, NameObject

ROOT = Path(__file__).parent.parent
PRINT = ROOT / "build/print"
OUT = ROOT / "output"
NAME = "Tropical_Fruits_of_Malaysia_Vol2"
IVORY = (247, 242, 229)


def print_copy(rel):
    """Make the print copy of ../art/<rel>; return its path relative to build/."""
    src = ROOT / "art" / rel
    im = Image.open(src)
    if rel in ("cover.png", "back_cover.png"):
        dst = PRINT / rel.replace(".png", ".jpg")
        if not dst.exists():
            dst.parent.mkdir(parents=True, exist_ok=True)
            im.convert("RGB").save(dst, quality=90, subsampling=0, optimize=True)
        return "print/" + rel.replace(".png", ".jpg")
    dst = PRINT / rel
    if not dst.exists():
        dst.parent.mkdir(parents=True, exist_ok=True)
        im.thumbnail((1800, 1800), Image.LANCZOS)
        if im.mode == "L":  # black line art: 16 grey levels keep the anti-aliased edges and compress well
            im = im.quantize(16)
        im.save(dst, optimize=True)
    return "print/" + rel


def letter_pdf():
    html = (ROOT / "build/book.html").read_text()
    html = re.sub(r'\.\./art/([A-Za-z0-9_/.-]+\.png)', lambda m: print_copy(m.group(1)), html)
    (ROOT / "build/book_print.html").write_text(html)
    pdf = OUT / f"{NAME}_US_Letter.pdf"
    subprocess.run(["node", str(ROOT / "tools/render.js"), str(ROOT / "build/book_print.html"), str(pdf)], check=True)
    return pdf


def edge_colours(i):
    """Colour for the band above and below page i on A4."""
    art = {1: "cover.png", 50: "back_cover.png"}.get(i)
    if not art:
        return IVORY, IVORY
    im = Image.open(ROOT / "art" / art).convert("RGB")
    top = im.crop((0, 0, im.width, 8)).resize((1, 1), Image.BOX).getpixel((0, 0))
    bot = im.crop((0, im.height - 8, im.width, im.height)).resize((1, 1), Image.BOX).getpixel((0, 0))
    return top, bot


def a4_pdf(letter):
    A4W, A4H = 595.276, 841.890
    rd = PdfReader(letter)
    wr = PdfWriter()
    for i, src in enumerate(rd.pages, 1):
        lw, lh = float(src.mediabox.width), float(src.mediabox.height)
        s = A4W / lw
        dy = (A4H - lh * s) / 2
        top, bot = edge_colours(i)
        page = PageObject.create_blank_page(width=A4W, height=A4H)
        rgb = lambda c: " ".join(f"{v / 255:.4f}" for v in c)
        bands = DecodedStreamObject()
        bands.set_data(f"{rgb(bot)} rg 0 0 {A4W} {dy + 1:.3f} re f {rgb(top)} rg 0 {A4H - dy - 1:.3f} {A4W} {dy + 1:.3f} re f".encode())
        page[NameObject("/Contents")] = wr._add_object(bands)
        page.merge_transformed_page(src, Transformation().scale(s, s).translate(0, dy))
        wr.add_page(page)
    wr.add_metadata({"/Title": "Tropical Fruits of Malaysia, Vol. 2 (A4)", "/Author": "Little Blooms by Legacy"})
    out = OUT / f"{NAME}_A4.pdf"
    with open(out, "wb") as f:
        wr.write(f)
    return out


if __name__ == "__main__":
    letter = letter_pdf()
    a4 = a4_pdf(letter)
    for p in (letter, a4):
        r = PdfReader(p)
        b = r.pages[0].mediabox
        print(f"{p.name}: {len(r.pages)} pages, {float(b.width):.1f} x {float(b.height):.1f} pt, {p.stat().st_size / 1e6:.1f} MB")
