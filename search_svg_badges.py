import re

with open('svg_structure_light.svg', 'r', encoding='utf-8') as f:
    lines = f.readlines()

print(f"Total lines in light svg: {len(lines)}")

# Let's search for rects with the badge colors:
# #90EE90, #438FFB, #F7D309
badge_colors = ['90EE90', '438FFB', 'F7D309', '90ee90', '438ffb', 'f7d309']

for i, line in enumerate(lines):
    for c in badge_colors:
        if c in line:
            print(f"Line {i+1}: {line.strip()[:100]}")
            # print surrounding lines
            for j in range(max(0, i-5), min(len(lines), i+15)):
                print(f"  {j+1}: {lines[j].strip()[:120]}")
            print("="*60)

