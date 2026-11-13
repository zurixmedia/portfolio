import xml.etree.ElementTree as ET
import re

with open('svg_structure_light.svg', 'r', encoding='utf-8') as f:
    text = f.read()

root = ET.fromstring(text)

print("=== RECTS in Headline Area ===")
for el in root.iter():
    tag = el.tag.split('}')[-1]
    attrs = el.attrib
    if tag == 'rect':
        x = float(attrs.get('x', 0))
        y = float(attrs.get('y', 0))
        w = float(attrs.get('width', 0))
        h = float(attrs.get('height', 0))
        if 350 <= y <= 950 and x < 1200:
            print(f"RECT: x={x}, y={y}, w={w}, h={h}, rx={attrs.get('rx')}, fill={attrs.get('fill')}, stroke={attrs.get('stroke')}")

print("\n=== GROUPS AND PATHS in Headline Area ===")
# Let's inspect the SVG hierarchy around those coordinates
for g in root.iter():
    tag = g.tag.split('}')[-1]
    if tag in ['g', 'path']:
        d = g.attrib.get('d', '')
        nums = [float(n) for n in re.findall(r'[-+]?\d*\.?\d+', d)]
        if nums and len(nums) >= 4:
            xs = nums[0::2]
            ys = nums[1::2]
            min_y, max_y = min(ys), max(ys)
            min_x, max_x = min(xs), max(xs)
            if 350 <= min_y <= 950 and min_x < 1200 and max_y - min_y > 20:
                print(f"PATH: bounds=({min_x:.1f}, {min_y:.1f}, {max_x:.1f}, {max_y:.1f}), fill={g.attrib.get('fill')}, stroke={g.attrib.get('stroke')}")

