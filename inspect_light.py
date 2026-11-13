import re

with open(r'c:\Users\USER\Desktop\portfolio\svg_structure_light.svg', 'r', encoding='utf-8') as f:
    lines = f.readlines()

print(f"Total lines: {len(lines)}")

# Let's see the main structural groups and their y coordinates
for i, line in enumerate(lines):
    # Print clipPaths, large rects, text, or interesting tags
    if any(k in line for k in ['<clipPath', '<rect width="2149"', '<rect width="2148"', 'transform="translate', 'fill="#', '<image']):
        if len(line) < 300:
            print(f"L{i+1}: {line.strip()}")
        else:
            print(f"L{i+1}: {line[:150]}...")
