import subprocess
import os

chrome = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
html_path = os.path.abspath("index.html").replace("\\", "/")

# Desktop screenshot
out_desktop = os.path.abspath("verify_headline_desktop.png").replace("\\", "/")
cmd_desktop = [
    chrome,
    "--headless=new",
    "--no-sandbox",
    "--disable-gpu",
    "--virtual-time-budget=2000",
    f"--screenshot={out_desktop}",
    "--window-size=1440,1200",
    f"file:///{html_path}"
]
subprocess.run(cmd_desktop, capture_output=True, text=True)

# Mobile screenshot
out_mobile = os.path.abspath("verify_headline_mobile.png").replace("\\", "/")
cmd_mobile = [
    chrome,
    "--headless=new",
    "--no-sandbox",
    "--disable-gpu",
    "--virtual-time-budget=2000",
    f"--screenshot={out_mobile}",
    "--window-size=390,1200",
    f"file:///{html_path}"
]
subprocess.run(cmd_mobile, capture_output=True, text=True)

print("Desktop screenshot exists:", os.path.exists(out_desktop))
print("Mobile screenshot exists:", os.path.exists(out_mobile))

# Let's crop just the headline from desktop and mobile
from PIL import Image

dt = Image.open(out_desktop)
dt_crop = dt.crop((50, 80, 850, 450))
dt_crop.save("headline_rendered_desktop.png")

mb = Image.open(out_mobile)
mb_crop = mb.crop((10, 80, 380, 350))
mb_crop.save("headline_rendered_mobile.png")

print("Saved headline_rendered_desktop.png and headline_rendered_mobile.png")

