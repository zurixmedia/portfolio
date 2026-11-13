from PIL import Image

def show_box(filename, name):
    im = Image.open(filename).convert('RGB')
    print(f"=== {name} ({im.size}) ===")
    w, h = im.size
    scaled = im.resize((60, int(h / w * 60 * 0.55)))
    for y in range(scaled.height):
        line = ''
        for x in range(scaled.width):
            r, g, b = scaled.getpixel((x, y))
            # If text is dark on colored bg:
            # Check brightness
            brightness = (r + g + b) / 3
            line += ' ' if brightness > 80 else '#'
        print(line)

show_box('text1.png', 'TEXT 1 (Left of Green Box)')
show_box('box1.png', 'BOX 1 (Green Box)')

show_box('text2.png', 'TEXT 2 (Left of Blue Box)')
show_box('box2.png', 'BOX 2 (Blue Box)')

show_box('text3.png', 'TEXT 3 (Left of Yellow Box)')
show_box('box3.png', 'BOX 3 (Yellow Box)')

