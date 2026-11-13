import re, base64

with open('reference/portfolio_reference.svg', 'r', encoding='utf-8') as f:
    for line in f:
        if 'image1_5457_105' in line:
            idx = line.find('base64,')
            if idx != -1:
                end = line.find('"', idx)
                b64 = line[idx+7:end]
                with open('public/images/projects/proxi_mockup_svg.png', 'wb') as out:
                    out.write(base64.b64decode(b64))
                print('Extracted proxi_mockup_svg.png successfully!')
            break
