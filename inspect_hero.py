import re

with open(r'c:\Users\USER\Desktop\portfolio\svg_structure_light.svg', 'r', encoding='utf-8') as f:
    lines = f.readlines()

def get_y(line):
    m = re.search(r'd="M([-\d\.]+)\s+([-\d\.]+)', line)
    if m:
        return float(m.group(2))
    m = re.search(r'y="([-\d\.]+)"', line)
    if m:
        return float(m.group(1))
    return None

print("=== HEADER & HERO (Y < 1337) ===")
for i, line in enumerate(lines):
    y = get_y(line)
    if y is not None and y < 1337:
        # print line summary
        tag = line.strip().split()[0]
        # find fill
        fill = re.search(r'fill="([^"]+)"', line)
        fill_str = fill.group(1) if fill else ''
        print(f"Line {i+1} [y={y:.1f}]: {tag} fill={fill_str} len={len(line.strip())}")
