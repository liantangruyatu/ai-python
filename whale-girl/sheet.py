from PIL import Image, ImageSequence
import os
src = r"E:\test1\whale-girl-src\gifs"
out = r"E:\test1\whale-girl-src\candidates"
os.makedirs(out, exist_ok=True)

def frames(name):
    im = Image.open(os.path.join(src, name))
    return [f.convert("RGBA").copy() for f in ImageSequence.Iterator(im)]

def sheet(name, idxs, tag):
    fs = frames(name)
    idxs = [i for i in idxs if 0 <= i < len(fs)]
    if not idxs:
        return None
    tiles = [fs[i] for i in idxs]
    cols = len(tiles)
    W, H = tiles[0].size
    sc = 0.5
    tw, th = int(W*sc), int(H*sc)
    sheetim = Image.new("RGBA", (tw*cols, th), (255,255,255,255))
    for k, t in enumerate(tiles):
        sheetim.alpha_composite(t.resize((tw, th), Image.NEAREST), (k*tw, 0))
    p = os.path.join(out, tag + ".png")
    sheetim.convert("RGB").save(p)
    return (tag, len(fs), idxs, p)

print(sheet("01-idle.gif", list(range(0, 21, 2)), "sheet-idle"))
print(sheet("10-happy.gif", [0,1,2,3,4,5,6,7,8,9,10], "sheet-happy"))
print(sheet("22-thumbs-up.gif", list(range(0,13)), "sheet-thumbsup"))
print(sheet("21-smile-hearts.gif", list(range(0,16,2)), "sheet-smile"))
