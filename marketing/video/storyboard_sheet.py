"""Builds out/storyboard/storyboard_sheet.png from the key frames made by `make_promo.py stills`."""
import glob
from PIL import Image, ImageDraw, ImageFont
F = 'assets/fonts/'
fs = sorted(glob.glob('out/storyboard/frame_*.png'))
labels = ['Scene 1 · 0–4 s · Cover reveal', 'Scene 2 · 4–9 s · Cover opens', 'Scene 2 · 4–9 s · Page flip-through',
          'Scene 3 · 9–15 s · Line art to colour', 'Scene 3 · 9–15 s · Heliconia, coloured', 'Scene 4 · 15–21 s · Printable sheets',
          'Scene 5 · 21–30 s · Message and call to action', 'Scene 5 · End frame']
tw, th, cols = 640, 480, 4
sheet = Image.new('RGB', (cols * tw + (cols + 1) * 30, 2 * (th + 70) + 140), (251, 246, 238)); d = ImageDraw.Draw(sheet)
d.text((30, 30), 'Little Blooms by Legacy · Flowers Coloring Book · Promo storyboard', font=ImageFont.truetype(F + 'Fraunces-normal-700.ttf', 48), fill=(47, 84, 60))
f = ImageFont.truetype(F + 'Nunito-normal-700.ttf', 24)
for i, (p, l) in enumerate(zip(fs, labels)):
    x = 30 + (i % cols) * (tw + 30); y = 120 + (i // cols) * (th + 70)
    sheet.paste(Image.open(p).resize((tw, th), Image.LANCZOS), (x, y)); d.text((x, y + th + 12), l, font=f, fill=(78, 68, 76))
sheet.save('out/storyboard/storyboard_sheet.png')
