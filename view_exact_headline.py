from PIL import Image

im = Image.open('exact_headline_rendered.png').convert('RGB')
w, h = im.size
print(f"exact_headline_rendered.png size: {w}x{h}")

# Resize for clean terminal display
scaled = im.resize((120, int(h / w * 120 * 0.45)))
for y in range(scaled.height):
    line = ''
    for x in range(scaled.width):
        r, g, b = scaled.getpixel((x, y))
        # Determine background or text
        if r < 40 and g < 40 and b < 40:
            line += ' '
        elif r > 200 and g > 200 and b > 200:
            line += '#'
        elif g > 200 and r < 180 and b < 180:
            # Green badge
            line += 'G'
        elif b > 200 and r < 100:
            # Blue badge
            line += 'B'
        elif r > 200 and g > 180 and b < 50:
            # Yellow badge
            line += 'Y'
        else:
            line += '.'
    print(line)

