import os
import subprocess
from PIL import Image, ImageChops
import sys

sys.path.append(os.path.abspath("dev_utilities/scripts"))
import generate_diagrams_svg as gds

svg = gds.get_flowchart_sistem_usulan_svg()
chrome = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
if not os.path.exists(chrome):
    chrome = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

html = f"""<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8">
  <style>
    @import url('https://fonts.googleapis.com/css2?family=Segoe+UI:wght@400;600;700&display=swap');
    * {{ box-sizing: border-box; }}
    html, body {{
      margin: 0;
      padding: 10px;
      background: #ffffff;
      overflow: hidden !important;
      font-family: 'Segoe UI', Arial, sans-serif;
    }}
    svg {{ display: block; }}
  </style>
</head>
<body>
{svg}
</body>
</html>"""

target_dir = os.path.abspath("dev_utilities/docs")
temp_html = os.path.join(target_dir, "temp_fc.html")
temp_png = os.path.join(target_dir, "temp_fc.png")
out_png = os.path.join(target_dir, "flowchart_sistem_usulan.png")

with open(temp_html, "w", encoding="utf-8") as f:
    f.write(html)

cmd = [
    chrome,
    "--headless=new",
    "--disable-gpu",
    "--no-sandbox",
    "--hide-scrollbars",
    "--force-device-scale-factor=3",
    "--window-size=1350,1200",
    f"--screenshot={temp_png}",
    temp_html
]

subprocess.run(cmd, capture_output=True, text=True, timeout=35)

if os.path.exists(temp_png):
    im = Image.open(temp_png).convert("RGB")
    bg = Image.new("RGB", im.size, (255, 255, 255))
    diff = ImageChops.difference(im, bg)
    bbox = diff.getbbox()
    if bbox:
        pad = 18
        cropped_box = (
            max(0, bbox[0] - pad),
            max(0, bbox[1] - pad),
            min(im.width, bbox[2] + pad),
            min(im.height, bbox[3] + pad)
        )
        cropped = im.crop(cropped_box)
        cropped.save(out_png, "PNG", dpi=(300, 300))
        uml_dir = os.path.join(target_dir, "diagrams", "uml")
        os.makedirs(uml_dir, exist_ok=True)
        cropped.save(os.path.join(uml_dir, "flowchart_sistem_usulan.png"), "PNG", dpi=(300, 300))
        print(f"Flowchart rendered successfully: {out_png}")


if os.path.exists(temp_html):
    os.remove(temp_html)
if os.path.exists(temp_png):
    os.remove(temp_png)
