"""Generate a cute pink cat pixel art sprite (16x16) for the maze player."""
from PIL import Image
import base64, io

W, H = 16, 16
img = Image.new('RGBA', (W, H), (0, 0, 0, 0))
T = (0, 0, 0, 0)

# Color palette - pink/magenta cat to match maze theme
BODY = (255, 150, 200)       # pink body
BODY_SH = (233, 120, 170)    # shadow
BODY_HI = (255, 190, 220)    # highlight
EAR_IN = (255, 180, 210)     # inner ear
EYE = (45, 30, 50)           # dark eyes
EYE_W = (255, 255, 255)      # eye whites
NOSE = (233, 80, 140)        # pink nose
MOUTH = (200, 80, 130)       # mouth
CHEEK = (255, 130, 180)      # blush
WHISKER = (220, 100, 150)    # whiskers
TAIL = (255, 140, 190)       # tail

def px(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        img.putpixel((x, y), c if len(c) == 4 else c + (255,))

# ===== EARS (rows 0-2) =====
# Left ear
px(3, 0, BODY)
px(4, 0, BODY)
px(3, 1, BODY)
px(4, 1, EAR_IN)
px(5, 1, BODY)
px(3, 2, BODY)
px(4, 2, EAR_IN)
px(5, 2, BODY)

# Right ear
px(11, 0, BODY)
px(12, 0, BODY)
px(10, 1, BODY)
px(11, 1, EAR_IN)
px(12, 1, BODY)
px(10, 2, BODY)
px(11, 2, EAR_IN)
px(12, 2, BODY)

# ===== HEAD (rows 2-7) =====
# Row 2: top of head connecting ears
for x in range(5, 11):
    px(x, 2, BODY)

# Row 3: head
for x in range(3, 13):
    px(x, 3, BODY)
px(6, 3, BODY_HI)
px(7, 3, BODY_HI)
px(8, 3, BODY_HI)

# Row 4: eyes row
for x in range(3, 13):
    px(x, 4, BODY)
px(5, 4, EYE_W)
px(6, 4, EYE)
px(9, 4, EYE)
px(10, 4, EYE_W)

# Row 5: cheeks + nose
for x in range(3, 13):
    px(x, 5, BODY)
px(4, 5, CHEEK)
px(7, 5, NOSE)
px(8, 5, NOSE)
px(11, 5, CHEEK)

# Row 6: mouth + whiskers
for x in range(4, 12):
    px(x, 6, BODY)
px(7, 6, MOUTH)
px(8, 6, MOUTH)
# Whiskers
px(2, 5, WHISKER)
px(3, 6, WHISKER)
px(2, 7, WHISKER)
px(13, 5, WHISKER)
px(12, 6, WHISKER)
px(13, 7, WHISKER)

# Row 7: chin
for x in range(5, 11):
    px(x, 7, BODY_SH)

# ===== BODY (rows 8-12) =====
# Row 8: neck
for x in range(5, 11):
    px(x, 8, BODY)

# Row 9: upper body
for x in range(4, 12):
    px(x, 9, BODY)
px(7, 9, BODY_HI)
px(8, 9, BODY_HI)

# Row 10: body
for x in range(4, 12):
    px(x, 10, BODY)
px(4, 10, BODY_SH)
px(11, 10, BODY_SH)

# Row 11: body
for x in range(4, 12):
    px(x, 11, BODY)
px(7, 11, BODY_HI)
px(8, 11, BODY_HI)

# Row 12: lower body
for x in range(4, 12):
    px(x, 12, BODY_SH)

# ===== PAWS (rows 13-14) =====
px(4, 13, BODY)
px(5, 13, BODY)
px(10, 13, BODY)
px(11, 13, BODY)

px(4, 14, BODY_HI)
px(5, 14, BODY_HI)
px(10, 14, BODY_HI)
px(11, 14, BODY_HI)

# ===== TAIL (rows 11-14, right side) =====
px(12, 11, TAIL)
px(13, 10, TAIL)
px(14, 9, TAIL)
px(14, 8, TAIL)
px(13, 8, TAIL)

# Save
img.save(r'C:\Users\USER\OneDrive\Pictures\new project ko to\cat_sprite.png')

buf = io.BytesIO()
img.save(buf, format='PNG')
b64 = base64.b64encode(buf.getvalue()).decode()

with open(r'C:\Users\USER\OneDrive\Pictures\new project ko to\cat_sprite_b64.txt', 'w') as f:
    f.write(b64)

print(f"Cat sprite saved! Size: {W}x{H}, Base64 length: {len(b64)}")
