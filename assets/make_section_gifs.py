"""Section GIFs for the profile README.  pip install pillow ; python make_section_gifs.py"""
import math
from PIL import Image, ImageDraw
from make_gif import font

N = 40
BG, BOX, CYAN, PURPLE = (9, 20, 45), (15, 38, 80), (34, 211, 238), (168, 85, 247)
GREEN, RED, WHITE, GREY = (74, 222, 128), (248, 113, 113), (255, 255, 255), (100, 116, 170)

def box(d, x, y, w, h, title, sub="", on=False, col=CYAN):
    d.rounded_rectangle([x, y, x + w, y + h], 14, fill=(30, 58, 138) if on else BOX,
                        outline=col if on else GREY, width=4 if on else 2)
    d.text((x + w / 2, y + h / 2 - (11 if sub else 0)), title, font=font(19, True), fill=WHITE, anchor="mm")
    if sub:
        d.text((x + w / 2, y + h / 2 + 15), sub, font=font(13), fill=(203, 213, 225), anchor="mm")

def dot(d, a, b, t, col=CYAN):
    x, y = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
    d.ellipse([x - 10, y - 10, x + 10, y + 10], outline=col, width=2)
    d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=WHITE)

def chain(d, items, x0, y, w, h, gap, p):
    active = int(p * len(items))
    for i in range(len(items) - 1):
        x = x0 + i * (w + gap) + w
        d.line([(x, y + h / 2), (x + gap, y + h / 2)], fill=GREY, width=3)
        if i == active:
            dot(d, (x, y + h / 2), (x + gap, y + h / 2), (p * len(items)) % 1)
    for i, (t, s) in enumerate(items):
        box(d, x0 + i * (w + gap), y, w, h, t, s, i == active)

def workflow(d, p):
    d.text((600, 45), "Modular Agent Workflow (concept)", font=font(26, True), fill=WHITE, anchor="mm")
    chain(d, [("USER", "Question / Task"), ("HUB", "Orchestrator"), ("AGENTS", "RAG / Tools"),
              ("CHECKS", "Guardrails"), ("RESPONSE", "Evidence / Result")], 40, 100, 176, 100, 60, p)

def glue(d, p):
    for i in range(3):
        y = 55 + i * 62
        d.rounded_rectangle([30, y, 90, y + 50], 6, fill=(219, 234, 254))
        for k in range(3):
            d.line([(40, y + 13 + k * 12), (80, y + 13 + k * 12)], fill=GREY, width=3)
        dot(d, (90, y + 25), (230, 140), (p * 2 + i / 3) % 1, PURPLE)
    box(d, 230, 100, 140, 80, "SEARCH", "Embeddings", True, PURPLE)
    a = p * 2 * math.pi
    mx, my = 300 + math.cos(a) * 25, 62 + math.sin(a) * 10
    d.ellipse([mx - 18, my - 18, mx + 18, my + 18], outline=CYAN, width=5)
    d.line([(mx + 13, my + 13), (mx + 30, my + 30)], fill=CYAN, width=6)
    d.line([(370, 140), (420, 140)], fill=GREY, width=3)
    dot(d, (370, 140), (420, 140), (p * 2) % 1)
    box(d, 420, 80, 150, 120, "", on=p > .5)
    for k, w in enumerate((120, 100, 115)):
        shown = w * min(1, max(0, p * 3 - k * .5))
        if shown > 4:
            d.rounded_rectangle([435, 105 + k * 25, 435 + shown, 114 + k * 25], 4, fill=CYAN)
    d.text((495, 182), "+ source", font=font(13), fill=GREEN, anchor="mm")

def noc(d, p):
    stage = min(3, int(p * 4))
    col = [RED, (251, 191, 36), GREEN, GREEN][stage]
    for i in range(3):
        y = 70 + i * 48
        d.rounded_rectangle([40, y, 180, y + 40], 8, fill=BOX, outline=col if i == 1 else GREY, width=3)
        c = col if i == 1 else GREEN
        d.ellipse([55, y + 13, 69, y + 27], fill=c)
        d.line([(90, y + 20), (165, y + 20)], fill=GREY, width=5)
    r = 30 + (p * 4 % 1) * 70
    d.arc([180 - r, 138 - r, 180 + r, 138 + r], -45, 45, fill=col, width=3)
    labels = [("OFFLINE", "Alert received"), ("CHECKING", "Ping and signals"),
              ("RECOVERED", "Device back online"), ("TICKET", "Safe decision")]
    box(d, 310, 95, 260, 85, *labels[stage], True, col)
    for i in range(4):
        d.ellipse([398 + i * 26, 205, 412 + i * 26, 219], fill=col if i <= stage else GREY)

def devops(d, p):
    chain(d, [("CODE", "Git"), ("BUILD", "Docker"), ("TEST", "CI"), ("DEPLOY", "K8s")], 22, 95, 112, 80, 36, p)
    for k in range(12):
        a = p * 2 * math.pi / 6 + k * math.pi / 6
        d.line([(300, 42), (300 + 25 * math.cos(a), 42 + 25 * math.sin(a))], fill=CYAN, width=6)
    d.ellipse([282, 24, 318, 60], fill=BG, outline=CYAN, width=5)
    d.text((300, 222), "Infrastructure as Code  |  Terraform", font=font(16), fill=(203, 213, 225), anchor="mm")

def api(d, p):
    box(d, 40, 90, 150, 100, "PYTHON", "Script / Agent", p < .5)
    box(d, 410, 90, 150, 100, "REST API", "Tool", p >= .5, PURPLE)
    d.line([(190, 115), (410, 115)], fill=GREY, width=3)
    d.line([(410, 165), (190, 165)], fill=GREY, width=3)
    if p < .5:
        dot(d, (190, 115), (410, 115), p * 2)
    else:
        dot(d, (410, 165), (190, 165), p * 2 - 1, PURPLE)
    d.text((300, 92), "GET /status", font=font(17), fill=CYAN, anchor="mm")
    d.text((300, 190), "200 OK  { json }", font=font(17), fill=GREEN, anchor="mm")

for name, fn, size in [("agent-workflow", workflow, (1200, 250)), ("glue-assist", glue, (600, 250)),
                       ("noc-assist", noc, (600, 250)), ("devops-labs", devops, (600, 250)),
                       ("automation-api", api, (600, 250))]:
    frames = []
    for f in range(N):
        img = Image.new("RGB", size, BG)
        fn(ImageDraw.Draw(img), f / N)
        frames.append(img)
    frames[0].save(f"{name}.gif", save_all=True, append_images=frames[1:], duration=110, loop=0)
    print("Saved", name)
