"""Make the US Letter edition from the A4 PDF: scale each page to fit 8.5x11 in and fill the
side strips with the page's own edge colour (forest green on the cover, paper cream elsewhere).
usage: python3 to_letter.py a4.pdf letter.pdf"""
import sys
import pikepdf

W, H = 612.0, 792.0
PAPER, FOREST = (0xFA, 0xF6, 0xEC), (0x19, 0x4A, 0x37)

pdf = pikepdf.open(sys.argv[1])
for i, page in enumerate(pdf.pages):
    x0, y0, x1, y1 = [float(v) for v in page.MediaBox]
    s = min(W / (x1 - x0), H / (y1 - y0))
    tx, ty = (W - (x1 - x0) * s) / 2 - x0 * s, (H - (y1 - y0) * s) / 2 - y0 * s
    r, g, b = [c / 255 for c in (FOREST if i == 0 else PAPER)]
    pre = pdf.make_stream(f"q {r:.4f} {g:.4f} {b:.4f} rg 0 0 {W} {H} re f Q q {s:.6f} 0 0 {s:.6f} {tx:.3f} {ty:.3f} cm\n".encode())
    post = pdf.make_stream(b"\nQ\n")
    page.contents_add(pre, prepend=True)
    page.contents_add(post)
    page.MediaBox = pikepdf.Array([0, 0, W, H])
    for box in ("/CropBox", "/TrimBox", "/BleedBox", "/ArtBox"):
        if box in page:
            del page[box]
pdf.save(sys.argv[2], compress_streams=True)
