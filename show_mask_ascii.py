from PIL import Image

def show_mask(fname, w=110):
    im = Image.open(fname)
    scaled = im.resize((w, int(im.height / im.width * w * 0.45)))
    for y in range(scaled.height):
        row = ''
        for x in range(scaled.width):
            p = scaled.getpixel((x, y))
            row += '#' if p > 128 else ' '
        if '#' in row:
            print(row)

print("=== MASK LINE 1 ===")
show_mask('mask_line1.png', 105)

print("=== MASK LINE 2 ===")
show_mask('mask_line2.png', 105)

print("=== MASK LINE 3 ===")
show_mask('mask_line3.png', 105)

