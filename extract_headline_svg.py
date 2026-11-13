with open('svg_structure_light.svg', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i in range(936, 946):
    print(f"=== Line {i+1} ===")
    print(lines[i].strip()[:300])

# Let's save a standalone SVG with just this headline block!
headline_svg = f"""<svg width="1200" height="500" viewBox="100 400 1000 450" fill="none" xmlns="http://www.w3.org/2000/svg">
<rect width="2149" height="6302" fill="#121212"/>
{lines[936]}
{lines[937]}
{lines[938]}
{lines[939]}
{lines[940]}
{lines[941]}
{lines[942]}
{lines[943]}
{lines[944]}
</svg>
"""

with open('exact_headline_snippet.svg', 'w', encoding='utf-8') as out:
    out.write(headline_svg)

print("Saved exact_headline_snippet.svg")

