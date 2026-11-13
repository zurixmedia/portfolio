import xml.etree.ElementTree as ET
import re

svg_path = r'c:\Users\USER\Desktop\portfolio\reference\portfolio_reference.svg'

# Let's inspect the sections in order of Y coordinate!
# We know the total height is 6302, width is 2149.
# Section backgrounds:
# y=0: Background is #121212
# y=0 to ~1337: Hero section (dark #121212)
# y=1337 to 3001 (height 1664): Section 1 (#FFF2EC)
# y=3000 to ~4982 (height 1982/1938): Section 2 (#FAE7DA)
# Inside Section 2:
#   Project Card 1: x=129, y=3392, w=889, h=588 (rx=30, fill=#E3E9EB) with image pattern0/pattern1 (#9EF48B background)
#   Project Card 2: x=1089, y=3392, w=933, h=588 (rx=30, fill=#E3E9EB) with image pattern2/pattern3 (#D7E0FC background)
# y=4060 to ~4877 (height 817): fill=#FFF2EC
# ... and so on!

print("Done basic check.")
