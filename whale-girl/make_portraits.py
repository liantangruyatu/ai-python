from PIL import Image, ImageSequence
import os

src = r"E:\test1\whale-girl-src\gifs"
out = r"E:\test1\whale-girl-src\theme"
os.makedirs(out, exist_ok=True)
bp  = r"E:\test1\whale-girl-src\backup"
os.makedirs(bp, exist_ok=True)

def frame(gif, i):
    im = Image.open(os.path.join(src, gif))
    fs = [f.convert("RGBA").copy() for f in ImageSequence.Iterator(im)]
    return fs[i], len(fs)

old_dir = r"C:\Users\wanmuchun\.dsh\profiles\dsh-tui\node_modules\@deepseek-harness-tui\dsh-tui\assets\whale-girl"

# candidates
normal, n1 = frame("01-idle.gif", 0)
happy,  n2 = frame("10-happy.gif", 3)
for name, im, orig in (("whale-girl.png", normal, "whale-girl.png"), ("whale-girl-happy.png", happy, "whale-girl-happy.png")):
    p = os.path.join(out, name)
    im.save(p, "PNG", optimize=True)
    o = Image.open(os.path.join(old_dir, orig))
    a = im.getchannel("A")
    bbox = a.point(lambda v: 255 if v > 0 else 0).getbbox()
    print(f"{name}: new={im.size} {im.mode} {os.path.getsize(p)}B  alpha_extrema={a.getextrema()}  bbox={bbox} (trim {bbox[2]-bbox[0]}x{bbox[3]-bbox[1]})")
    print(f"   old={o.size} {o.mode} {os.path.getsize(os.path.join(old_dir, orig))}B")
