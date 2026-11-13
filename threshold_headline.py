from PIL import Image

def print_clean(img, w=80):
    img = img.resize((w, int(img.height / img.width * w * 0.5))).convert('L')
    pixels = img.getdata()
    # threshold
    for i, p in enumerate(pixels):
        char = ' ' if p < 100 else '#'
        print(char, end='')
        if (i + 1) % w == 0:
            print()

img = Image.open('ref_hero_headline_hi.png')
print("--- FULL HEADLINE THRESHOLD ---")
print_clean(img, w=100)

