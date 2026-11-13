from PIL import Image

img = Image.open('ref_hero_headline_hi.png')

# Rect coordinates from SVG:
# RECT 1: x=491.0, y=433.0, w=315.0, h=138.0 (fill=#90EE90)
# RECT 2: x=478.0, y=545.0, w=306.0, h=124.0 (fill=#438FFB)
# RECT 3: x=441.0, y=653.0, w=582.0, h=157.0 (fill=#F7D309)
# Note ref_hero_headline_hi.png was cropped from (80, 300, 1300, 1000)
# So offset is: x - 80, y - 300

b1 = img.crop((491 - 80, 433 - 300, 491 - 80 + 315, 433 - 300 + 138))
b1.save('box1.png')

b2 = img.crop((478 - 80, 545 - 300, 478 - 80 + 306, 545 - 300 + 124))
b2.save('box2.png')

b3 = img.crop((441 - 80, 653 - 300, 441 - 80 + 582, 653 - 300 + 157))
b3.save('box3.png')

# Also the text to the left of each box:
t1 = img.crop((120 - 80, 433 - 300, 491 - 80, 433 - 300 + 138))
t1.save('text1.png')

t2 = img.crop((120 - 80, 545 - 300, 478 - 80, 545 - 300 + 124))
t2.save('text2.png')

t3 = img.crop((120 - 80, 653 - 300, 441 - 80, 653 - 300 + 157))
t3.save('text3.png')

print("Saved box1, box2, box3 and text1, text2, text3")

