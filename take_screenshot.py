import subprocess
import os

svg_path = os.path.abspath("reference/portfolio_reference.svg").replace("\\", "/")
screenshot_path = os.path.abspath("full_ref.png").replace("\\", "/")

html_content = f"""<!DOCTYPE html>
<html>
<head>
<style>
  * {{ margin: 0; padding: 0; box-sizing: border-box; }}
  body, html {{ width: 2149px; height: 6302px; background: #121212; overflow: hidden; }}
  img {{ width: 2149px; height: 6302px; display: block; }}
</style>
</head>
<body>
<img src="file:///{svg_path}" />
</body>
</html>
"""

html_path = os.path.abspath("view_svg.html").replace("\\", "/")
with open(html_path, "w", encoding="utf-8") as f:
    f.write(html_content)

chrome = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
cmd = [
    chrome,
    "--headless=new",
    "--no-sandbox",
    "--disable-gpu",
    "--allow-file-access-from-files",
    f"--screenshot={screenshot_path}",
    "--window-size=2149,6302",
    "--virtual-time-budget=5000",
    f"file:///{html_path}"
]

print("Running chrome screenshot...")
res = subprocess.run(cmd, capture_output=True, text=True)
print("Exit code:", res.returncode)
print("Stderr:", res.stderr[:500] if res.stderr else "None")
if os.path.exists(screenshot_path):
    print("full_ref.png size:", os.path.getsize(screenshot_path))
else:
    print("Screenshot failed.")
