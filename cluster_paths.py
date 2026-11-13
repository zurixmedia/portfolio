import re

with open(r'c:\Users\USER\Desktop\portfolio\svg_structure_light.svg', 'r', encoding='utf-8') as f:
    text = f.read()

# Let's find patterns in text by looking at sequences of 'fill="..."' or paths
# We can examine path coordinates to group them by Y coordinate!
paths = re.findall(r'<path ([^>]+)>', text)
print(f"Total paths: {len(paths)}")

# Sample some paths by their Y positions in the d attribute
# d usually starts with M<x> <y>
y_coords = []
for p in paths:
    m = re.search(r'd="M([-\d\.]+)\s+([-\d\.]+)', p)
    if m:
        y_coords.append(float(m.group(2)))

print(f"Sampled {len(y_coords)} path starting Y coordinates.")
print(f"Min Y: {min(y_coords)}, Max Y: {max(y_coords)}")

# Bucketing by section:
sections = {
    'Header (0-250)': 0,
    'Hero (250-1337)': 0,
    'About / Skills (1337-3000)': 0,
    'Selected Work (3000-4060)': 0,
    'Experience / Process (4060-4877)': 0,
    'Contact / Footer (4877-6302)': 0
}

for y in y_coords:
    if y < 250: sections['Header (0-250)'] += 1
    elif y < 1337: sections['Hero (250-1337)'] += 1
    elif y < 3000: sections['About / Skills (1337-3000)'] += 1
    elif y < 4060: sections['Selected Work (3000-4060)'] += 1
    elif y < 4877: sections['Experience / Process (4060-4877)'] += 1
    else: sections['Contact / Footer (4877-6302)'] += 1

for k, v in sections.items():
    print(f"  {k}: {v} paths")
