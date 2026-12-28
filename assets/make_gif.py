"""Animated 'Agentic AI' banner.  Run:  pip install pillow  then  python make_gif.py"""
import math, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H, FRAMES = 1200, 420, 50
STEPS = [("GOAL", "Understand"), ("PLAN", "Break it down"), ("ACT", "Call tools"),
         ("OBSERVE", "Read results"), ("REFLECT", "Improve")]
CYAN, PURPLE, WHITE = (34, 211, 238), (168, 85, 247), (255, 255, 255)

def font(size, bold=False):
    names = ["segoeuib.ttf", "arialbd.ttf", "DejaVuSans-Bold.ttf"] if bold else ["segoeui.ttf", "arial.ttf", "DejaVuSans.ttf"]
    for n in names:
        try:
            return ImageFont.truetype(n, size)
        except OSError:
            pass
    return ImageFont.load_default(size)

def background():
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img)
    for x in range(W):                                   # left-to-right gradient
        t = x / W
        d.line([(x, 0), (x, H)], fill=(int(6 + 18 * t), int(18 - 4 * t), int(42 + 24 * t)))
    for x in range(0, W, 60):
        d.line([(x, 0), (x, H)], fill=(18, 40, 82))
    return img

def ball(d, cx, cy, rx, ry, dark, light):
    """Shaded ellipses give a 3D look."""
    for i in range(30):
        t = i / 29
        col = tuple(int(a + (b - a) * t) for a, b in zip(dark, light))
        x, y = cx - rx * 0.35 * t, cy - ry * 0.4 * t
        d.ellipse([x - rx * (1 - 0.8 * t), y - ry * (1 - 0.8 * t), x + rx * (1 - 0.8 * t), y + ry * (1 - 0.8 * t)], fill=col)

def robot(img, f):
    a = f / FRAMES * 2 * math.pi
    cx, cy = 650, 195 + math.sin(a) * 9                  # floating
    d = ImageDraw.Draw(img)
    s = 58 - math.sin(a) * 8
    d.ellipse([cx - s, 370, cx + s, 384], fill=(3, 8, 24))
    body, shine, joint = (120, 135, 185), (250, 252, 255), (50, 60, 120)
    wave = math.sin(a * 2) * 14
    ball(d, cx - 92, cy + 82, 19, 40, body, shine)       # left arm
    ball(d, cx + 96, cy + 62 - wave, 19, 40, body, shine)  # waving arm
    ball(d, cx, cy + 95, 66, 62, body, shine)            # body
    d.rounded_rectangle([cx - 28, cy + 22, cx + 28, cy + 40], 8, fill=joint)
    ball(d, cx, cy - 45, 94, 76, body, shine)            # head
    d.rounded_rectangle([cx - 68, cy - 85, cx + 68, cy - 6], 36, fill=(8, 12, 38), outline=CYAN, width=3)
    blink = 2 if f % 25 in (0, 1) else 14
    for ex in (-28, 28):
        d.ellipse([cx + ex - 12, cy - 52 - blink, cx + ex + 12, cy - 52 + blink], fill=(125, 249, 255))
    d.arc([cx - 14, cy - 40, cx + 14, cy - 18], 20, 160, fill=(125, 249, 255), width=4)
    d.line([(cx, cy - 121), (cx, cy - 142)], fill=shine, width=4)
    r = 8 + 2 * math.sin(a * 4)
    d.ellipse([cx - r, cy - 148 - r, cx + r, cy - 148 + r], fill=(244, 114, 182))
    d.ellipse([cx - 15, cy + 75, cx + 15, cy + 105], fill=CYAN)

def frame(bg, f):
    img = bg.copy()
    glow = Image.new("RGB", (W, H))
    g = ImageDraw.Draw(glow)
    g.ellipse([520, 80, 780, 340], fill=(20, 60, 130))
    active = f * len(STEPS) // FRAMES
    pos = [(930, 40), (1040, 120), (1040, 225), (930, 305), (820, 172)]
    centers = [(x + 65, y + 34) for x, y in pos]
    d = ImageDraw.Draw(img)
    for i in range(5):
        d.line([centers[i], centers[(i + 1) % 5]], fill=(50, 80, 160), width=3)
    t = (f * len(STEPS) / FRAMES) % 1                    # moving data packet
    (x1, y1), (x2, y2) = centers[active], centers[(active + 1) % 5]
    px, py = x1 + (x2 - x1) * t, y1 + (y2 - y1) * t
    g.ellipse([px - 18, py - 18, px + 18, py + 18], fill=CYAN)
    bx, by = pos[active]
    g.rounded_rectangle([bx - 6, by - 6, bx + 136, by + 74], 18, fill=PURPLE)
    img = Image.blend(img, Image.composite(glow, img, glow.convert("L").point(lambda v: min(255, v * 3))).filter(ImageFilter.GaussianBlur(16)), 0.6)
    d = ImageDraw.Draw(img)
    for i, ((name, sub), (x, y)) in enumerate(zip(STEPS, pos)):
        on = i == active
        d.rounded_rectangle([x, y, x + 130, y + 68], 14, fill=(30, 58, 138) if on else (11, 30, 66), outline=CYAN if on else (80, 100, 190), width=3 if on else 2)
        d.text((x + 65, y + 24), name, font=font(19, True), fill=WHITE if on else (150, 210, 250), anchor="mm")
        d.text((x + 65, y + 49), sub, font=font(13), fill=(203, 213, 225), anchor="mm")
    d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=WHITE)
    robot(img, f)
    d = ImageDraw.Draw(img)
    d.text((55, 80), "LK-REPO / AI ENGINEERING", font=font(19), fill=(125, 211, 252))
    d.text((52, 115), "Agentic AI", font=font(68, True), fill=WHITE)
    d.text((55, 205), "Agents that plan, act and learn", font=font(23), fill=(203, 213, 225))
    d.text((55, 240), "RAG  /  MCP  /  LLM Agents  /  DevOps", font=font(17), fill=(148, 163, 184))
    random.seed(7)                                       # typing 'code' lines
    for row in range(5):
        length = random.randint(130, 300)
        shown = length * min(1, max(0, (f - row * 6) / 12))
        if shown > 4:
            d.rounded_rectangle([55, 290 + row * 20, 55 + shown, 297 + row * 20], 3, fill=[CYAN, PURPLE, (96, 165, 250)][row % 3])
    return img

if __name__ == "__main__":
  bg = background()
  frames = [frame(bg, f) for f in range(FRAMES)]
  palette = frames[25].quantize(colors=255)
  frames = [fr.quantize(palette=palette, dither=Image.Dither.NONE) for fr in frames]
  frames[0].save("agentic-ai.gif", save_all=True, append_images=frames[1:], duration=90, loop=0, optimize=True)
  print("Saved agentic-ai.gif")
