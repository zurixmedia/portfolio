from PIL import Image

def to_ascii(img, width=120):
    aspect_ratio = img.height / img.width
    height = int(aspect_ratio * width * 0.45)
    img_resized = img.resize((width, height)).convert('L')
    pixels = img_resized.getdata()
    chars = [' ', '.', ':', '-', '=', '+', '*', '#', '%', '@']
    ascii_str = ''
    for i, p in enumerate(pixels):
        ascii_str += chars[p // 26]
        if (i + 1) % width == 0:
            ascii_str += '\n'
    return ascii_str

print("=== REF LINE 1 ===")
print(to_ascii(Image.open('ref_line1.png'), width=110))

print("=== REF LINE 2 ===")
print(to_ascii(Image.open('ref_line2.png'), width=110))

print("=== REF LINE 3 ===")
print(to_ascii(Image.open('ref_line3.png'), width=110))

