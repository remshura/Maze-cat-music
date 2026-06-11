"""Generate a cute Ghibli-style girl pixel art sprite (16x16) for the maze player."""
from PIL import Image
import base64, io

W, H = 16, 16
img = Image.new('RGBA', (W, H), (0, 0, 0, 0))

# Color palette
HAIR = (62, 39, 25)
HAIR_HI = (85, 55, 35)
SKIN = (255, 224, 196)
SKIN_SH = (240, 200, 170)
EYE = (45, 30, 20)
EYE_W = (255, 255, 255)
CHEEK = (255, 180, 170)
MOUTH = (220, 120, 120)
DRESS = (233, 30, 140)
DRESS_SH = (190, 20, 110)
DRESS_HI = (255, 105, 180)
T = (0, 0, 0, 0)

def px(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        img.putpixel((x, y), c if len(c) == 4 else c + (255,))

# ===== HAIR (top) =====
# Row 0-1: top of hair
for x in range(5, 11):
    px(x, 0, HAIR)
for x in range(4, 12):
    px(x, 1, HAIR)

# Row 2: hair sides + highlight
for x in range(3, 13):
    px(x, 2, HAIR)
px(7, 2, HAIR_HI)
px(8, 2, HAIR_HI)

# Row 3: hair + forehead
for x in range(3, 13):
    px(x, 3, HAIR)
for x in range(5, 11):
    px(x, 3, SKIN)

# ===== FACE =====
# Row 4: hair sides + face
px(3, 4, HAIR)
px(4, 4, HAIR)
for x in range(5, 11):
    px(x, 4, SKIN)
px(11, 4, HAIR)
px(12, 4, HAIR)

# Row 5: eyes row
px(3, 5, HAIR)
px(4, 5, SKIN)
# Left eye
px(5, 5, EYE_W)
px(6, 5, EYE)
# Middle face
px(7, 5, SKIN)
px(8, 5, SKIN)
# Right eye
px(9, 5, EYE)
px(10, 5, EYE_W)
px(11, 5, SKIN)
px(12, 5, HAIR)

# Row 6: cheeks + mouth
px(3, 6, HAIR)
px(4, 6, SKIN)
px(5, 6, CHEEK)
px(6, 6, SKIN)
px(7, 6, SKIN)
px(8, 6, MOUTH)
px(9, 6, SKIN)
px(10, 6, CHEEK)
px(11, 6, SKIN)
px(12, 6, HAIR)

# Row 7: chin + hair sides
px(3, 7, HAIR)
px(4, 7, HAIR)
for x in range(5, 11):
    px(x, 7, SKIN_SH)
px(11, 7, HAIR)
px(12, 7, HAIR)

# Row 8: neck + hair tips
px(4, 8, HAIR)
px(5, 8, HAIR)
px(6, 8, SKIN)
px(7, 8, SKIN)
px(8, 8, SKIN)
px(9, 8, SKIN)
px(10, 8, HAIR)
px(11, 8, HAIR)

# ===== DRESS =====
# Row 9: shoulders
for x in range(4, 12):
    px(x, 9, DRESS)
px(5, 9, DRESS_HI)
px(10, 9, DRESS_HI)

# Row 10: dress body
for x in range(4, 12):
    px(x, 10, DRESS)
px(4, 10, DRESS_SH)
px(11, 10, DRESS_SH)
px(7, 10, DRESS_HI)
px(8, 10, DRESS_HI)

# Row 11: dress
for x in range(3, 13):
    px(x, 11, DRESS)
px(3, 11, DRESS_SH)
px(12, 11, DRESS_SH)

# Row 12: dress bottom
for x in range(3, 13):
    px(x, 12, DRESS)
px(7, 12, DRESS_HI)
px(8, 12, DRESS_HI)

# Row 13: skirt edge
for x in range(3, 13):
    px(x, 13, DRESS_SH)

# ===== LEGS =====
# Row 14-15: legs/feet
px(5, 14, SKIN)
px(6, 14, SKIN)
px(9, 14, SKIN)
px(10, 14, SKIN)

px(5, 15, DRESS_SH)
px(6, 15, DRESS_SH)
px(9, 15, DRESS_SH)
px(10, 15, DRESS_SH)

# Save
img.save(r'C:\Users\USER\OneDrive\Pictures\new project ko to\sprite.png')

buf = io.BytesIO()
img.save(buf, format='PNG')
b64 = base64.b64encode(buf.getvalue()).decode()

with open(r'C:\Users\USER\OneDrive\Pictures\new project ko to\sprite_b64.txt', 'w') as f:
    f.write(b64)

print(f"Sprite saved! Size: {W}x{H}, Base64 length: {len(b64)}")
