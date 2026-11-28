import os
import subprocess
from PIL import Image, ImageChops
import generate_diagrams_svg as gds

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
docs_dir = os.path.join(base_dir, "docs")
target_dir = os.path.join(docs_dir, "diagrams", "uml")
os.makedirs(target_dir, exist_ok=True)

filename = "use_case_diagram.png"
target_png = os.path.join(target_dir, filename)
temp_html = os.path.join(target_dir, f"temp_{filename}.html")
temp_shot = os.path.join(target_dir, f"temp_{filename}.png")

edge_path = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
if not os.path.exists(edge_path):
    edge_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

svg_content = gds.get_use_case_diagram_svg()

html_page = f"""<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8">
  <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;600;700&display=swap');
    * {{
      box-sizing: border-box;
    }}
    html, body {{
      margin: 0;
      padding: 10px;
      background: #ffffff;
      overflow: hidden !important;
      font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }}
    ::-webkit-scrollbar {{
      display: none !important;
      width: 0 !important;
      height: 0 !important;
    }}
    svg {{
      display: block;
    }}
  </style>
</head>
<body>
{svg_content}
</body>
</html>"""

with open(temp_html, "w", encoding="utf-8") as f:
    f.write(html_page)

cmd = [
    edge_path,
    "--headless=new",
    "--disable-gpu",
    "--no-sandbox",
    "--hide-scrollbars",
    "--force-device-scale-factor=3",
    "--window-size=1500,1150",
    f"--screenshot={temp_shot}",
    temp_html
]

print(f"Rendering {filename} via {edge_path}...")
try:
    res = subprocess.run(cmd, capture_output=True, text=True, timeout=20)
    print("Edge finished with code:", res.returncode)
except Exception as e:
    print("Edge execution error:", e)

if os.path.exists(temp_shot):
    im = Image.open(temp_shot).convert("RGB")
    bg = Image.new("RGB", im.size, (255, 255, 255))
    diff = ImageChops.difference(im, bg)
    bbox = diff.getbbox()
    if bbox:
        pad = 16
        box = (
            max(0, bbox[0] - pad),
            max(0, bbox[1] - pad),
            min(im.size[0], bbox[2] + pad),
            min(im.size[1], bbox[3] + pad)
        )
        cropped = im.crop(box)
        cropped.save(target_png, "PNG", dpi=(600, 600), optimize=True)
        print(f"Saved cropped {target_png}, size: {cropped.size}")
    else:
        im.save(target_png, "PNG", dpi=(600, 600), optimize=True)
        print(f"Saved uncropped {target_png}")
    if os.path.exists(temp_html): os.remove(temp_html)
    if os.path.exists(temp_shot): os.remove(temp_shot)
else:
    print(f"Failed to produce {temp_shot}")

