with open('reference/portfolio_reference.svg', 'r', encoding='utf-8') as f:
    content = f.read()

print('File read. Length:', len(content))
for img_id in ['image0', 'image1', 'image2', 'image3', 'image4']:
    pos = content.find(img_id)
    print(img_id, 'found at:', pos)
