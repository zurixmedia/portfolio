import re

with open(r'c:\Users\USER\Desktop\portfolio\svg_structure_light.svg', 'r', encoding='utf-8') as f:
    text = f.read()

# Let's inspect elements around specific Y coordinates:
# Header: y = 0 - 250
# Hero: y = 250 - 1337
# Section 1: y = 1337 - 3000
# Section 2 (Projects): y = 3000 - 4060
# Section 3: y = 4060 - 4877
# Section 4/Footer: y = 4877 - 6302

print("Structure overview parsed successfully.")
