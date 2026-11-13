from PIL import Image

def to_ascii_crop(img, box, width=70):
    cropped = img.crop(box)
    aspect_ratio = cropped.height / cropped.width
    height = int(aspect_ratio * width * 0.45)
    img_resized = cropped.resize((width, height)).convert('L')
    pixels = img_resized.getdata()
    chars = [' ', '.', ':', '-', '=', '+', '*', '#', '%', '@']
    ascii_str = ''
    for i, p in enumerate(pixels):
        ascii_str += chars[p // 26]
        if (i + 1) % width == 0:
            ascii_str += '\n'
    return ascii_str

img = Image.open('ref_hero_headline_hi.png')

# Line 1: x from 0 to 800, y from 60 to 220
print("=== LINE 1 TEXT ===")
print(to_ascii_crop(img, (20, 80, 500, 210), width=65))
print("=== LINE 1 BOX ===")
print(to_ascii_crop(img, (490, 80, 820, 210), width=65))

# Line 2: x from 0 to 800, y from 200 to 350
print("=== LINE 2 TEXT ===")
print(to_ascii_crop(img, (20, 210, 480, 340), width=65))
print("=== LINE 2 BOX ===")
print(to_ascii_crop(img, (470, 210, 800, 340), width=65))

# Line 3: x from 0 to 1100, y from 330 to 480
print("=== LINE 3 TEXT ===")
print(to_ascii_crop(img, (20, 340, 450, 470), width=65))
print("=== LINE 3 BOX ===")
print(to_ascii_crop(img, (430, 340, 1050, 470), width=90))

