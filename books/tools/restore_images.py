# Restore 3 line-art images that the Edition 3.0 size-reduction pass replaced with a 1x1 placeholder:
# p45 orchid (certificate), p47 sunflower (2nd postcard), p49 sunflower + orchid (thank-you page).
# Art is taken unchanged from Edition 2 and placed in the exact placeholder rectangles.
import fitz, sys, shutil
B='/home/user/claude-omniroute/books/'
SRC=B+'Flowers_Coloring_Book_Vol1_Edition3.0_FINAL.pdf'
ed2=fitz.open(B+'Flowers-Coloring-Book-Vol1-Edition2-FIXED.pdf')
# Cleaned copies of the Edition 2 art (tools/art/): vein lines that ran past the sunflower leaf
# outlines removed (art_clean.py), the cut in the orchid's right leaf outline joined (art_orchid_fix.py),
# and the orchid's top petal tip, cut off by the image edge, closed (art_orchid_tip.py, +80 px on top).
SUN=open(B+'tools/art/sunflower.png','rb').read(); ORC=open(B+'tools/art/orchid.png','rb').read()
d=fitz.open(SRC)
def ph(page):  # placeholder rects on this page
    out=[]
    for im in page.get_images(full=True):
        if im[2]*im[3]<=4:
            for r in page.get_image_rects(im[0]):
                if r.width>20 and all(abs(r.x0-o.x0)>1 for o in out): out.append(r)
    return sorted(out,key=lambda r:r.x0)
plan={45:[ORC],47:[SUN],49:[SUN,ORC]}   # p49: sunflower left, orchid right (as in Edition 2)
for n,imgs in plan.items():
    rs=ph(d[n-1]); assert len(rs)==len(imgs),(n,rs)
    for r,img in zip(rs,imgs):
        if img is ORC:   # orchid art has 80 extra rows on top (closed petal tip); grow the box up so the flower keeps its size and spot
            r=fitz.Rect(r.x0, r.y0-r.height*80/3468, r.x1, r.y1)
        d[n-1].insert_image(r,stream=img,keep_proportion=True); print(n,r)
tmp=SRC+".tmp"; d.save(tmp,garbage=3,deflate=True,deflate_images=False); d.close(); shutil.move(tmp,SRC)
us=B+'US-Letter/Little-Blooms-Flowers-Coloring-Book-US-Letter.pdf'
shutil.copy(SRC,us); u=fitz.open(us); m=dict(u.metadata); m['title']='Flowers Coloring Book Vol. 1 – Edition 3.0 (US Letter)'
u.set_metadata(m); u.save(us+".tmp",garbage=3,deflate=True); u.close(); shutil.move(us+".tmp",us)
