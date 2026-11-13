import re

svg_path = r'c:\Users\USER\Desktop\portfolio\reference\portfolio_reference.svg'

with open(svg_path, 'r', encoding='utf-8') as f:
    text = f.read()

# Remove massive data:image lines to make text light and fast to analyze
text_no_base64 = re.sub(r'data:image/[^;]+;base64,[a-zA-Z0-9+/=]+', 'BASE64_DATA', text)

with open(r'c:\Users\USER\Desktop\portfolio\svg_structure_light.svg', 'w', encoding='utf-8') as f:
    f.write(text_no_base64)

print(f"Saved light SVG: {len(text_no_base64)} bytes (down from {len(text)})")
