import re

svg_path = r'c:\Users\USER\Desktop\portfolio\reference\portfolio_reference.svg'
with open(svg_path, 'r', encoding='utf-8') as f:
    text = f.read()

print('SVG Length:', len(text))

# Find patterns
patterns = re.findall(r'<pattern id="([^"]+)".*?xlink:href="#([^"]+)"', text, re.DOTALL)
for p, img in patterns:
    print(f'Pattern: {p} -> {img}')

# Find rects with fills
rects = re.findall(r'<rect [^>]*>', text)
print(f'Total rects: {len(rects)}')
for r in rects:
    if 'fill=' in r and ('url(' in r or '#' in r):
        # Only show notable rects (not the tiny dots)
        if 'width="20"' not in r and 'width="3"' not in r and 'width="1.5"' not in r:
            print('Rect:', r[:180])

# Find text or links
links = re.findall(r'href="([^"]+)"', text)
print('Links found:', set(links))
