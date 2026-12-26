from PIL import Image
import sys
XS=(8,100,380,472)
def line(p): return (p[0]>200 and p[1]>200 and p[2]<120) or (p[1]>180 and p[2]>180 and p[0]<120)
def band(im):
    if im.size not in ((480,720),(480,721)): return None  # some captures have one extra bottom row
    rows=[y for y in range(100,620) if all(line(im.getpixel((x,y))) for x in XS)]
    if not rows: return None
    top=rows[0]; bot=rows[-1]
    if not (100<=bot-top<=320): return None
    for y in range(top+8,bot-8,6):
        for x in (8,472):
            if sum(im.getpixel((x,y)))/3>90: return None
    return (top,bot)
if __name__=="__main__":
    for f in sys.argv[1:]:
        r=band(Image.open(f).convert('RGB'))
        if r: print(f,r)
