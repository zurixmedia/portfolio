from PIL import Image

def analyze_word(img_name, num_letters=4):
    im = Image.open(img_name).convert('RGB')
    w, h = im.size
    print(f"=== DETAILED LETTERS FOR {img_name} ({w}x{h}) ===")
    step = w // num_letters
    for i in range(num_letters):
        x1 = i * step
        x2 = min(w, (i + 1) * step)
        cropped = im.crop((x1, 0, x2, h)).resize((30, 20))
        print(f"Letter slot {i+1} (x={x1}..{x2}):")
        for y in range(cropped.height):
            line = ''
            for x in range(cropped.width):
                r, g, b = cropped.getpixel((x, y))
                line += '#' if (r + g + b) / 3 > 150 else ' '
            print(line)

analyze_word('text1.png', 4)
analyze_word('text2.png', 4)
analyze_word('text3.png', 4)

