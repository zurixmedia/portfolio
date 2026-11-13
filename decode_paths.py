import re

with open('svg_structure_light.svg', 'r', encoding='utf-8') as f:
    lines = f.readlines()

def parse_subpaths(d):
    # Split by Z or z or M
    # Find all M commands
    cmds = re.findall(r'M([^M]+)', d)
    return cmds

for line_idx, label in [
    (937, "Line 938 (Text 1 - White)"),
    (938, "Line 939 (Text 1 - Inside Green Box)"),
    (940, "Line 941 (Text 2 - White)"),
    (941, "Line 942 (Text 2 - Inside Blue Box)"),
    (943, "Line 944 (Text 3 - White)"),
    (944, "Line 945 (Text 3 - Inside Yellow Box)"),
]:
    d = re.search(r'd="([^"]+)"', lines[line_idx]).group(1)
    subpaths = parse_subpaths(d)
    print(f"=== {label}: {len(subpaths)} subpaths ===")
    for sp_idx, sp in enumerate(subpaths):
        # find bounding box of this subpath
        nums = [float(n) for n in re.findall(r'[-+]?\d*\.?\d+', sp)]
        if len(nums) >= 2:
            xs = nums[0::2]
            ys = nums[1::2]
            print(f"  Subpath {sp_idx+1}: x=({min(xs):.1f}..{max(xs):.1f}), y=({min(ys):.1f}..{max(ys):.1f}), w={max(xs)-min(xs):.1f}")

