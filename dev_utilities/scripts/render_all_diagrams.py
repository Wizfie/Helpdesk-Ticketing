import os
import subprocess
from PIL import Image, ImageChops
import generate_diagrams_svg as gds

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
docs_dir = os.path.join(base_dir, "docs")
os.makedirs(docs_dir, exist_ok=True)

edge_path = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
if not os.path.exists(edge_path):
    edge_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

print(f"Using browser executable: {edge_path}")

diagrams = [
    ("simbol", "simbol_use_case.png", gds.get_simbol_table_svg("use_case"), 1020, 650),
    ("simbol", "simbol_activity_diagram.png", gds.get_simbol_table_svg("activity"), 1020, 700),
    ("simbol", "simbol_flowchart.png", gds.get_simbol_table_svg("flowchart"), 1020, 650),
    ("simbol", "simbol_sequence_diagram.png", gds.get_simbol_table_svg("sequence"), 1020, 650),
    ("simbol", "simbol_erd.png", gds.get_simbol_table_svg("erd"), 1020, 720),
    ("02_activity", "activity_diagram_sistem_berjalan.png", gds.get_activity_diagram_sistem_berjalan_svg(), 1300, 950),
    ("02_activity", "activity_diagram_sistem_usulan.png", gds.get_activity_diagram_sistem_usulan_svg(), 1350, 1050),
    ("01_use_case", "use_case_diagram.png", gds.get_use_case_diagram_svg(), 1350, 1000),
    ("05_database", "diagram_normalisasi.png", gds.get_diagram_normalisasi_svg(), 1350, 950),
    ("05_database", "erd_diagram.png", gds.get_erd_diagram_svg(), 1550, 1050),
    ("05_database", "relasi_tabel_diagram.png", gds.get_relasi_tabel_diagram_svg(), 1550, 1100),
    ("06_flowchart", "flowchart_sistem_usulan.png", gds.get_flowchart_sistem_usulan_svg(), 1200, 1050),
]

for subfolder, filename, svg_content, win_w, win_h in diagrams:
    target_dir = os.path.join(docs_dir, "diagrams", subfolder)
    os.makedirs(target_dir, exist_ok=True)
    target_png = os.path.join(target_dir, filename)
    temp_html = os.path.join(target_dir, f"temp_{filename}.html")
    temp_shot = os.path.join(target_dir, f"temp_{filename}.png")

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

    print(f"Rendering {filename}...")
    cmd = [
        edge_path,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--hide-scrollbars",
        "--force-device-scale-factor=3",
        f"--window-size={win_w + 180},{win_h + 180}",
        f"--screenshot={temp_shot}",
        temp_html
    ]

    subprocess.run(cmd, capture_output=True, text=True, timeout=30)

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
            cropped.save(target_png, dpi=(600, 600), optimize=True)
            print(f"[OK] Created {filename} ({cropped.size[0]}x{cropped.size[1]} px, 600 DPI)")
        else:
            im.save(target_png, dpi=(600, 600), optimize=True)
            print(f"[OK] Created {filename} ({im.size[0]}x{im.size[1]} px, 600 DPI)")
        os.remove(temp_shot)
    else:
        print(f"[ERROR] Failed to create {filename}")

    if os.path.exists(temp_html):
        os.remove(temp_html)

print("All diagram renderings complete!")
