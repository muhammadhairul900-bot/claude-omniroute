"""Fit a cover picture onto a US Letter page (300 dpi) without cropping it:
the picture is scaled to the page height and any side gap is filled with a blurred copy.

  python3 tools/fit_letter.py art/cover_original_ages4-8.png art/cover.png
"""
import sys
from PIL import Image, ImageEnhance, ImageFilter

W, H = 2550, 3300
src = Image.open(sys.argv[1]).convert("RGB")
bg = src.resize((W, round(src.height * W / src.width)), Image.LANCZOS)
top = max(0, (bg.height - H) // 2)
bg = bg.crop((0, top, W, top + H)).resize((W, H)).filter(ImageFilter.GaussianBlur(40))
bg = ImageEnhance.Brightness(bg).enhance(0.55)
fg = src.resize((min(W, round(src.width * H / src.height)), H), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2))
bg.paste(fg, ((W - fg.width) // 2, 0))
bg.save(sys.argv[2], dpi=(300, 300))
