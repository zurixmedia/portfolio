import base64

with open('reference/portfolio_reference.svg', 'r', encoding='utf-8') as f:
    content = f.read()

for i in range(5):
    pattern = f'id="image{i}_5457_105"'
    pos = content.find(pattern)
    print(f'image{i} pattern pos: {pos}')
    if pos != -1:
        start = content.find('base64,', pos)
        if start != -1:
            end = content.find('"', start)
            data = base64.b64decode(content[start+7:end])
            filename = f'public/images/projects/ref_extracted_image{i}.png'
            with open(filename, 'wb') as out:
                out.write(data)
            print(f'Saved {filename}, size: {len(data)}')
