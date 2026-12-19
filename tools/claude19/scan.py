"""scan.py N OUT: swipe the event wheel N times, save a contact sheet of the list."""
import sys, io, time, contextlib
sys.path.insert(0, r"D:\bot_dragon_ball_dokan\tools")
import dk
from PIL import Image, ImageChops, ImageStat
n, out = abs(int(sys.argv[1])), sys.argv[2]; up = int(sys.argv[1]) > 0; fr = []
with contextlib.redirect_stdout(io.StringIO()):
    for i in range(n):
        dk.swipe(240, 560 if up else 450, 240, 450 if up else 560, 300); time.sleep(1)
        dk.shot(); fr.append(Image.open(dk.HERE/"shot.png").convert("RGB").crop((50,370,440,600)))
        if len(fr) > 1 and sum(ImageStat.Stat(ImageChops.difference(fr[-1].crop((20,90,360,160)), fr[-2].crop((20,90,360,160)))).mean) < 6: break
c = 3; s = Image.new("RGB", (390*c, 230*((n+c-1)//c)))
for i, f in enumerate(fr): s.paste(f, (390*(i%c), 230*(i//c)))
s.save(rf"D:\bot_dragon_ball_dokan\tools\claude19\{out}.png")

