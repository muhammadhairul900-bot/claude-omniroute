"""Shrink the book PDF for Etsy: share identical images and store grey line art as 4-bit Flate.

Line art is black ink on white with soft edges, so 16 grey levels keep the edges smooth at a
fraction of the JPEG size.  usage: python3 optimize_pdf.py in.pdf out.pdf"""
import hashlib
import sys
import zlib

import numpy as np
import pikepdf
from pikepdf import PdfImage

src, dst = sys.argv[1], sys.argv[2]
pdf = pikepdf.open(src)
seen, n = {}, 0


def walk(res, depth=0):
    global n
    xo = res.get("/XObject") if res is not None else None
    if not xo or depth > 6:
        return
    for name in list(xo.keys()):
        obj = xo[name]
        st = obj.get("/Subtype")
        if st == "/Form":
            walk(obj.get("/Resources"), depth + 1)
        elif st == "/Image":
            meta = repr(sorted((str(k), str(v)) for k, v in obj.items() if k not in ("/Length", "/SMask")))
            key = hashlib.sha1(obj.read_raw_bytes() + meta.encode()).hexdigest()
            if key in seen:
                xo[name] = seen[key]
                n += 1
            else:
                seen[key] = obj


for page in pdf.pages:
    walk(page.Resources)
packed_n = 0
for key, obj in seen.items():
    if obj.get("/Filter") != "/DCTDecode" or obj.get("/ColorSpace") != "/DeviceGray":
        continue
    a = np.asarray(PdfImage(obj).as_pil_image().convert("L"), dtype=np.uint8) >> 4
    if a.shape[1] % 2:
        a = np.pad(a, ((0, 0), (0, 1)), constant_values=15)
    data = ((a[:, 0::2] << 4) | a[:, 1::2]).astype(np.uint8).tobytes()
    obj.write(zlib.compress(data, 9), filter=pikepdf.Name.FlateDecode)
    obj.BitsPerComponent = 4
    for k in ("/DecodeParms",):
        if k in obj:
            del obj[k]
    packed_n += 1
print("4-bit images", packed_n)
pdf.remove_unreferenced_resources()
pdf.save(dst, compress_streams=True, object_stream_mode=pikepdf.ObjectStreamMode.generate)
print("shared", n, "unique", len(seen))
