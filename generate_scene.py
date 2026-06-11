"""
Generate high-quality pixel art scene: two cats on a rooftop at night.
Outputs a base64 PNG and saves scene.png.
"""
from PIL import Image, ImageDraw
import base64, io, math, random

W, H = 320, 180
img = Image.new('RGB', (W, H))
draw = ImageDraw.Draw(img)

# ============ SKY GRADIENT ============
for y in range(H):
    t = y / H
    r = int(11 + t * 17)
    g = int(11 + t * 17)
    b = int(36 + t * 38)
    draw.line([(0, y), (W - 1, y)], fill=(r, g, b))

# ============ CLOUDS (layered pixel blocks) ============
def cloud(x, y, s, colors):
    """Draw a multi-layered pixel cloud."""
    c1, c2, c3 = colors
    # Core
    draw.rectangle([x, y, x + int(42*s), y + int(9*s)], fill=c1)
    draw.rectangle([x + int(4*s), y - int(6*s), x + int(36*s), y], fill=c1)
    draw.rectangle([x + int(10*s), y - int(10*s), x + int(28*s), y - int(5*s)], fill=c2)
    # Highlight top
    draw.rectangle([x + int(12*s), y - int(11*s), x + int(24*s), y - int(9*s)], fill=c3)
    # Shadow bottom
    draw.rectangle([x + int(2*s), y + int(3*s), x + int(40*s), y + int(8*s)], fill=c2)
    # Extra puff
    draw.rectangle([x + int(30*s), y - int(3*s), x + int(44*s), y + int(4*s)], fill=c1)

purples = [
    ((74, 58, 122), (58, 45, 105), (90, 74, 140)),   # bright
    ((58, 42, 106), (45, 32, 88),  (74, 58, 122)),    # dark
]

cloud(20, 55, 1.4, purples[0])
cloud(175, 30, 0.9, purples[0])
cloud(85, 100, 0.55, purples[1])
cloud(245, 75, 0.65, purples[1])
cloud(275, 48, 0.75, purples[0])

# ============ MOON (detailed crescent) ============
mcx, mcy, mr = 248, 32, 16
for py in range(mcy - mr - 2, mcy + mr + 3):
    for px in range(mcx - mr - 2, mcx + mr + 3):
        if not (0 <= px < W and 0 <= py < H):
            continue
        dx, dy = px - mcx, py - mcy
        dist = math.sqrt(dx*dx + dy*dy)
        if dist <= mr:
            sdx, sdy = px - (mcx + 7), py - (mcy - 3)
            sdist = math.sqrt(sdx*sdx + sdy*sdy)
            if sdist > mr - 1.5:
                # Moon surface with subtle variation
                shade = 180 + int(20 * math.sin(px * 0.5) * math.cos(py * 0.7))
                shade = max(160, min(210, shade))
                img.putpixel((px, py), (shade, shade - 10, shade - 25))

# Small crater detail
for cx, cy, cr in [(243, 34, 2), (246, 28, 1), (240, 31, 1)]:
    for py in range(cy - cr, cy + cr + 1):
        for px in range(cx - cr, cx + cr + 1):
            if (px-cx)**2 + (py-cy)**2 <= cr*cr and 0 <= px < W and 0 <= py < H:
                c = img.getpixel((px, py))
                if c[0] > 100:  # only on moon surface
                    img.putpixel((px, py), (c[0]-25, c[1]-20, c[2]-15))

# Moon glow
for py in range(mcy - mr - 6, mcy + mr + 7):
    for px in range(mcx - mr - 6, mcx + mr + 7):
        if not (0 <= px < W and 0 <= py < H):
            continue
        dx, dy = px - mcx, py - mcy
        dist = math.sqrt(dx*dx + dy*dy)
        if mr < dist < mr + 5:
            c = img.getpixel((px, py))
            glow = max(0, int(30 * (1 - (dist - mr) / 5)))
            img.putpixel((px, py), (min(255, c[0]+glow), min(255, c[1]+glow), min(255, c[2]+glow+5)))

# ============ CITY SILHOUETTE ============
bc = (8, 5, 18)
# Right side - varied buildings
buildings_r = [(W-45, 52), (W-38, 38), (W-30, 60), (W-22, 42), (W-14, 35), (W-6, 28)]
for bx, bh in buildings_r:
    draw.rectangle([bx, H-35-bh, bx+7, H-35], fill=bc)
# Left side
buildings_l = [(0, 22), (9, 34), (18, 18), (27, 28)]
for bx, bh in buildings_l:
    draw.rectangle([bx, H-35-bh, bx+7, H-35], fill=bc)

# Windows (warm yellow glow)
random.seed(42)
for bx, bh in buildings_r + buildings_l:
    for wy in range(H-35-bh+4, H-35-3, 6):
        for wx in range(bx+1, bx+6, 3):
            if random.random() < 0.45:
                c = random.choice([(255,220,90), (255,200,70), (200,170,60)])
                draw.rectangle([wx, wy, wx+1, wy+1], fill=c)

# ============ ROOFTOP / GROUND ============
roofY = H - 35
draw.rectangle([0, roofY, W, H], fill=(10, 7, 25))
# Ledge where cats sit
ledgeW = 170
lx = W//2 - ledgeW//2
draw.rectangle([lx, roofY - 5, lx + ledgeW, roofY], fill=(18, 13, 38))
draw.rectangle([lx + 8, roofY - 7, lx + ledgeW - 8, roofY - 4], fill=(22, 17, 44))
# Edge highlight
draw.line([(lx + 8, roofY - 8), (lx + ledgeW - 8, roofY - 8)], fill=(28, 22, 52))

# ============ BLACK CAT (from behind, sitting) ============
bcat_cx = W // 2 - 15
bcat_base = roofY - 8

def filled_ellipse(cx, cy, rx, ry, color):
    for y in range(cy - ry, cy + ry + 1):
        for x in range(cx - rx, cx + rx + 1):
            dx = (x - cx) / max(rx, 0.1)
            dy = (y - cy) / max(ry, 0.1)
            if dx*dx + dy*dy <= 1.0 and 0 <= x < W and 0 <= y < H:
                img.putpixel((x, y), color)

def filled_triangle(x1, y1, x2, y2, x3, y3, color):
    """Fill a triangle using scanline."""
    pts = sorted([(x1,y1),(x2,y2),(x3,y3)], key=lambda p: p[1])
    def interp(a, b, t):
        return a + (b - a) * t
    for y in range(int(pts[0][1]), int(pts[2][1]) + 1):
        edges = []
        for i in range(3):
            j = (i + 1) % 3
            ay, by_ = pts[i][1], pts[j][1]
            if ay == by_:
                continue
            if min(ay, by_) <= y <= max(ay, by_):
                t = (y - ay) / (by_ - ay)
                edges.append(interp(pts[i][0], pts[j][0], t))
        if len(edges) >= 2:
            x_min, x_max = int(min(edges)), int(max(edges))
            for x in range(x_min, x_max + 1):
                if 0 <= x < W and 0 <= y < H:
                    img.putpixel((x, y), color)

def draw_cat(cx, base_y, main_color, ear_inner, tail_dir, lean=0):
    """Draw a detailed sitting cat from behind."""
    mc = main_color
    # Subtle shade for depth
    shade = tuple(max(0, c - 8) for c in mc)
    highlight = tuple(min(255, c + 15) for c in mc)

    # BODY - wide ellipse for sitting posture
    body_cy = base_y - 18
    filled_ellipse(cx + lean, body_cy, 14, 20, mc)
    # Slight shading on sides
    for y in range(body_cy - 19, body_cy + 20):
        for x in range(cx - 15 + lean, cx + 16 + lean):
            dx = (x - cx - lean) / 14
            dy = (y - body_cy) / 20
            if 0.7 < dx*dx + dy*dy <= 1.0 and 0 <= x < W and 0 <= y < H:
                img.putpixel((x, y), shade)

    # HEAD
    head_cy = base_y - 42
    filled_ellipse(cx, head_cy, 12, 11, mc)
    # Head shading
    for y in range(head_cy - 10, head_cy + 11):
        for x in range(cx - 12, cx + 13):
            dx = (x - cx) / 12
            dy = (y - head_cy) / 11
            if 0.65 < dx*dx + dy*dy <= 1.0 and 0 <= x < W and 0 <= y < H:
                img.putpixel((x, y), shade)

    # NECK (connect head to body)
    for y in range(head_cy + 9, body_cy - 14):
        t = (y - head_cy - 9) / max(1, body_cy - 14 - head_cy - 9)
        nw = int(8 + t * 5)
        for x in range(cx - nw, cx + nw + 1):
            if 0 <= x < W and 0 <= y < H:
                img.putpixel((x, y), mc)

    # EARS
    ear_h = 14
    ear_w = 7
    gap = 5
    ear_base_y = head_cy - 7

    # Left ear
    lex = cx - gap
    filled_triangle(lex - ear_w, ear_base_y, lex, ear_base_y - ear_h, lex + 1, ear_base_y, mc)
    # Left inner ear
    filled_triangle(lex - ear_w + 2, ear_base_y - 1, lex, ear_base_y - ear_h + 3, lex, ear_base_y - 1, ear_inner)

    # Right ear
    rex = cx + gap
    filled_triangle(rex - 1, ear_base_y, rex, ear_base_y - ear_h, rex + ear_w, ear_base_y, mc)
    # Right inner ear
    filled_triangle(rex, ear_base_y - 1, rex, ear_base_y - ear_h + 3, rex + ear_w - 2, ear_base_y - 1, ear_inner)

    # TAIL - bezier-like curve
    tail_len = 28
    tail_thick = 3
    for i in range(tail_len):
        t = i / tail_len
        # Bezier control points
        if tail_dir < 0:  # curves left
            tx = cx - 12 + tail_dir * (8 + 12 * math.sin(t * math.pi * 0.8))
            ty = base_y - 4 - t * 28
        else:  # curves right
            tx = cx + 12 + tail_dir * (6 + 10 * math.sin(t * math.pi * 0.8))
            ty = base_y - 2 - t * 24
        # Thickness decreases toward tip
        thick = int(tail_thick * (1 - t * 0.6))
        for dy in range(-thick, thick + 1):
            for dx in range(-thick, thick + 1):
                px, py = int(tx + dx), int(ty + dy)
                if 0 <= px < W and 0 <= py < H:
                    img.putpixel((px, py), mc)

# Draw black cat
draw_cat(
    bcat_cx, bcat_base,
    main_color=(5, 5, 8),
    ear_inner=(22, 18, 35),
    tail_dir=-1
)

# Draw white cat (slightly leaning toward black cat)
wcat_cx = W // 2 + 15
wcat_base = roofY - 7
draw_cat(
    wcat_cx, wcat_base,
    main_color=(230, 222, 232),
    ear_inner=(210, 175, 195),
    tail_dir=1,
    lean=-1
)
# White cat edge detail - subtle outline on the right side
for y in range(wcat_base - 62, wcat_base + 1):
    for x in range(wcat_cx - 16, wcat_cx + 18):
        if 0 <= x < W and 0 <= y < H:
            c = img.getpixel((x, y))
            if c == (230, 222, 232):
                # Check if edge pixel (neighbor is not white cat)
                is_edge = False
                for nx, ny in [(x+1,y),(x-1,y),(x,y+1),(x,y-1)]:
                    if 0 <= nx < W and 0 <= ny < H:
                        nc = img.getpixel((nx, ny))
                        if nc != (230, 222, 232) and nc != (210, 175, 195) and nc != (222, 214, 224):
                            is_edge = True
                            break
                if is_edge:
                    img.putpixel((x, y), (200, 192, 205))

# ============ SPARKLE STARS (static big ones) ============
def draw_sparkle(sx, sy, size, brightness=255):
    c = (brightness, brightness, brightness)
    for i in range(-size, size + 1):
        if 0 <= sx + i < W and 0 <= sy < H:
            img.putpixel((sx + i, sy), c)
        if 0 <= sx < W and 0 <= sy + i < H:
            img.putpixel((sx, sy + i), c)
    if size >= 2:
        dim = (brightness * 2 // 3, brightness * 2 // 3, brightness * 2 // 3)
        for dx, dy in [(-1,-1),(1,-1),(-1,1),(1,1)]:
            px, py = sx + dx, sy + dy
            if 0 <= px < W and 0 <= py < H:
                img.putpixel((px, py), dim)

draw_sparkle(200, 58, 3)
draw_sparkle(85, 28, 2)
draw_sparkle(270, 72, 2)
draw_sparkle(50, 75, 2, 200)
draw_sparkle(155, 18, 2, 180)

# ============ SAVE ============
img.save(r'C:\Users\USER\OneDrive\Pictures\new project ko to\scene.png')

# Also output base64
buf = io.BytesIO()
img.save(buf, format='PNG')
b64 = base64.b64encode(buf.getvalue()).decode()

with open(r'C:\Users\USER\OneDrive\Pictures\new project ko to\scene_b64.txt', 'w') as f:
    f.write(b64)

print(f"Scene saved! Image size: {W}x{H}, Base64 length: {len(b64)}")
