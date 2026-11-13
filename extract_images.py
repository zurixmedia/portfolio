import re

with open(r'c:\Users\USER\Desktop\portfolio\reference\portfolio_reference.svg', 'r', encoding='utf-8') as f:
    text = f.read()

images = re.findall(r'<image id="([^"]+)"[^>]*xlink:href="data:image/([^;]+);base64,([^"]+)"', text)
print(f"Found {len(images)} images")

import base64
for img_id, img_type, b64 in images:
    filename = f"extracted_{img_id}.{img_type}"
    with open(filename, 'wb') as out:
        out.write(base64.b64decode(b64))
    print(f"Saved {filename} ({len(b64)} b64 chars)")
