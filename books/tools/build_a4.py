import fitz
SRC='/home/user/claude-omniroute/books/Flowers_Coloring_Book_Vol1_Edition3.0_FINAL.pdf'
OUT='/home/user/claude-omniroute/books/A4/Little-Blooms-Flowers-Coloring-Book-A4.pdf'
src=fitz.open(SRC)
AW,AH=210/25.4*72,297/25.4*72          # exact A4 in points: 595.276 x 841.890
out=fitz.open()
for i,sp in enumerate(src):
    land=sp.rect.width>sp.rect.height
    W,H=(AH,AW) if land else (AW,AH)
    p=out.new_page(width=W,height=H)
    if i in (0,len(src)-1):
        p.insert_image(p.rect, filename=f'cov{i+1}_a4.jpg')   # covers extended to A4 shape, not stretched
    else:
        s=min(W/sp.rect.width,H/sp.rect.height)          # uniform scale, no distortion
        w,h=sp.rect.width*s,sp.rect.height*s
        r=fitz.Rect((W-w)/2,(H-h)/2,(W+w)/2,(H+h)/2)
        p.show_pdf_page(r,src,i)
m=dict(src.metadata); m['title']='Flowers Coloring Book Vol. 1 – Edition 3.0 (A4)'
out.set_metadata(m)
out.save(OUT,garbage=4,deflate=True)
