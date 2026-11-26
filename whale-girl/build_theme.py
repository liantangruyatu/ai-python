from PIL import Image, ImageSequence
import os

src  = r"E:\test1\whale-girl-src\gifs"
out  = r"E:\test1\whale-girl-src\theme"
prev = r"E:\test1\whale-girl-src\preview"
os.makedirs(out, exist_ok=True); os.makedirs(prev, exist_ok=True)

def frames(gif):
    im = Image.open(os.path.join(src, gif))
    return [f.convert("RGBA").copy() for f in ImageSequence.Iterator(im)]

def alpha_mask(im):
    return im.getchannel("A").point(lambda v: 255 if v > 0 else 0)

def bbox(im):
    return alpha_mask(im).getbbox()

IDLE  = frames("01-idle.gif")[0]
HAPPY = frames("10-happy.gif")[3]
ib, hb = bbox(IDLE), bbox(HAPPY)
print("idle bbox ", ib, (ib[2]-ib[0], ib[3]-ib[1]))
print("happy bbox", hb, (hb[2]-hb[0], hb[3]-hb[1]))

# --- align the two poses: find the (dx, dy) that best overlaps the character ---
# use only the lower 2/3 of the idle art (body/tail anchor; hair tuft and
# sparkles up top move between poses)
mask_i = alpha_mask(IDLE)
w, h = IDLE.size
anchor_top = ib[1] + (ib[3]-ib[1]) // 3
crop_i = mask_i.crop((ib[0], anchor_top, ib[2], ib[3]))
mask_h = alpha_mask(HAPPY)
best, best_score = (0, 0), -1
for dy in range(-40, 41, 2):
    for dx in range(-60, 61, 2):
        box = (ib[0]+dx, anchor_top+dy, ib[2]+dx, ib[3]+dy)
        if box[0] < 0 or box[1] < 0 or box[2] > w or box[3] > h:
            continue
        crop_h = mask_h.crop(box)
        inter = sum(1 for a, b in zip(crop_i.getdata(), crop_h.getdata()) if a and b)
        if inter > best_score:
            best_score, best = inter, (dx, dy)
print("best alignment dx,dy =", best, "overlap px =", best_score, "of", (ib[2]-ib[0])*(ib[3]-anchor_top))
DX, DY = best

# --- compose both onto one shared transparent canvas -------------------------
hb_shift = (hb[0]+DX, hb[1]+DY, hb[2]+DX, hb[3]+DY)
x0 = min(ib[0], hb_shift[0]); y0 = min(ib[1], hb_shift[1])
x1 = max(ib[2], hb_shift[2]); y1 = max(ib[3], hb_shift[3])
W, H = x1-x0, y1-y0
print(f"shared canvas {W}x{H} (origin {x0},{y0})")

def compose(frame, origin_frame):
    canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    canvas.alpha_composite(frame.crop((x0, y0, x0+W, y0+H)))
    return canvas

normal = compose(IDLE,  (0, 0))
happy  = compose(HAPPY, (DX, DY))
for name, im in (("whale-girl.png", normal), ("whale-girl-happy.png", happy)):
    p = os.path.join(out, name)
    im.save(p, "PNG", optimize=True)
    b = bbox(im)
    print(f"{name}: canvas={im.size} mode={im.mode} bytes={os.path.getsize(p)} trim={b} trimsize={(b[2]-b[0], b[3]-b[1])}")

# --- preview: both over a dark and a light background ------------------------
pad = 12
def strip(bgcolor, label):
    im = Image.new("RGBA", (W*2 + pad*3, H + pad*2), bgcolor)
    im.alpha_composite(normal, (pad, pad))
    im.alpha_composite(happy,  (pad*2 + W, pad))
    return im
sheet = Image.new("RGBA", (W*2 + pad*3, (H + pad*2)*2), (0,0,0,0))
sheet.alpha_composite(strip((30, 32, 46, 255), "dark"),  (0, 0))
sheet.alpha_composite(strip((238, 240, 246, 255), "light"), (0, H + pad*2))
sheet.convert("RGB").save(os.path.join(prev, "pair-check.png"))
print("preview ->", os.path.join(prev, "pair-check.png"))
