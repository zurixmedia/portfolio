from PIL import Image

ref = Image.open('ref_hero_headline_hi.png')
w, h = ref.size
print("Size:", w, h)

# Let's save 3 vertical slices for the 3 lines in the reference
ref.crop((0, 0, w, 240)).save('ref_line1.png')
ref.crop((0, 180, w, 440)).save('ref_line2.png')
ref.crop((0, 380, w, 680)).save('ref_line3.png')

print("Saved ref_line1, ref_line2, ref_line3")

