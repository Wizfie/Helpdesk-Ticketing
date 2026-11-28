"""
Generator Diagram UML, ERD, dan Deployment Enterprise Architect (Sparx Systems Style)
Sistem Helpdesk & Ticketing SLA 24x7 - PT Global Transformasi Teknologi (GTT)
UML 2.5 / ISO/IEC 19501 Compliant
"""

import os
import subprocess
from PIL import Image, ImageChops

# ==============================================================================
# 1. SHARED EA DEFINITIONS & SVG PRIMITIVES
# ==============================================================================

def get_defs():
    return '''
  <defs>
    <!-- EA Open Arrowhead (Dependency / Include / Extend) -->
    <marker id="ea_open_arrow" markerWidth="11" markerHeight="9" refX="9.5" refY="4.5" orient="auto">
      <path d="M 0 0 L 9.5 4.5 L 0 9" fill="none" stroke="#1E3A5F" stroke-width="1.8"/>
    </marker>
    <!-- EA Solid Arrowhead (Activity / Control Flow / Sync Call) -->
    <marker id="ea_solid_arrow" markerWidth="9" markerHeight="7" refX="8" refY="3.5" orient="auto">
      <polygon points="0 0, 9 3.5, 0 7" fill="#1E3A5F"/>
    </marker>
    <!-- Sequence Return Message Open Arrow -->
    <marker id="ea_return_arrow" markerWidth="10" markerHeight="8" refX="8.5" refY="4" orient="auto">
      <path d="M 0 0 L 8.5 4 L 0 8" fill="none" stroke="#334155" stroke-width="1.8"/>
    </marker>
    <!-- Generalization / Inheritance Triangle Arrow -->
    <marker id="ea_triangle_arrow" markerWidth="12" markerHeight="10" refX="11" refY="5" orient="auto">
      <polygon points="0 0, 11 5, 0 10" fill="#ffffff" stroke="#1E3A5F" stroke-width="1.5"/>
    </marker>
    <!-- Crow's Foot Markers for ERD -->
    <marker id="crow_many" markerWidth="14" markerHeight="14" refX="12" refY="7" orient="auto">
      <path d="M 0 1 L 12 7 L 0 13 M 12 1 L 12 13" fill="none" stroke="#1E3A5F" stroke-width="1.8"/>
    </marker>
    <marker id="crow_one" markerWidth="12" markerHeight="14" refX="10" refY="7" orient="auto">
      <path d="M 6 1 L 6 13 M 10 1 L 10 13" fill="none" stroke="#1E3A5F" stroke-width="1.8"/>
    </marker>
    <!-- Standard Dependency Arrow -->
    <marker id="arrow" markerWidth="11" markerHeight="9" refX="9.5" refY="4.5" orient="auto">
      <path d="M 0 0 L 9.5 4.5 L 0 9" fill="none" stroke="#1E3A5F" stroke-width="1.8"/>
    </marker>
  </defs>
'''

def make_ea_frame(w, h, diagram_kind, package_name, diagram_title):
    tag_text = f"{diagram_kind} [package] {package_name} [{diagram_title}]"
    tab_w = max(330, len(tag_text) * 8.2 + 30)
    return f'''
  <!-- EA Diagram Outer Frame -->
  <rect x="8" y="8" width="{w-16}" height="{h-16}" fill="#ffffff" stroke="#334155" stroke-width="1.6"/>
  <!-- EA Top-Left Folded Header Tab -->
  <path d="M 8 8 L 8 32 L {tab_w} 32 L {tab_w + 14} 20 L {tab_w + 14} 8 Z" fill="#ffffff" stroke="#334155" stroke-width="1.6"/>
  <text x="16" y="24" font-family="'Segoe UI', Arial, sans-serif" font-size="9.5pt" font-weight="700" fill="#0F172A">{tag_text}</text>
'''

def draw_ea_actor(x, y, name, role=""):
    sub_text = f'<text x="{x}" y="{y + 84}" font-family="\'Segoe UI\', Arial, sans-serif" font-size="9pt" font-weight="600" fill="#1E293B" text-anchor="middle">{role}</text>' if role else ''
    return f'''
  <g id="actor_{name.replace(' ', '_').replace('/', '_')}">
    <circle cx="{x}" cy="{y}" r="13" fill="#FFFBEB" stroke="#1E3A5F" stroke-width="2.0"/>
    <line x1="{x}" y1="{y + 13}" x2="{x}" y2="{y + 38}" stroke="#1E3A5F" stroke-width="2.0"/>
    <line x1="{x - 20}" y1="{y + 22}" x2="{x + 20}" y2="{y + 22}" stroke="#1E3A5F" stroke-width="2.0"/>
    <line x1="{x}" y1="{y + 38}" x2="{x - 15}" y2="{y + 58}" stroke="#1E3A5F" stroke-width="2.0"/>
    <line x1="{x}" y1="{y + 38}" x2="{x + 15}" y2="{y + 58}" stroke="#1E3A5F" stroke-width="2.0"/>
    <text x="{x}" y="{y + 69}" font-family="'Segoe UI', Arial, sans-serif" font-size="10pt" font-weight="bold" fill="#000000" text-anchor="middle">{name}</text>
    {sub_text}
  </g>
'''

def draw_ea_system_actor(x, y, name, role=""):
    # Secondary system actor (Rectangle box with <<actor>> stereotype)
    return f'''
  <g id="actor_sys_{name.replace(' ', '_')}">
    <rect x="{x-70}" y="{y}" width="140" height="58" rx="4" fill="#F1F6FC" stroke="#1E3A5F" stroke-width="1.8"/>
    <text x="{x}" y="{y + 20}" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-style="italic" fill="#475569" text-anchor="middle">&lt;&lt;secondary actor&gt;&gt;</text>
    <text x="{x}" y="{y + 37}" font-family="'Segoe UI', Arial, sans-serif" font-size="9.5pt" font-weight="bold" fill="#0F172A" text-anchor="middle">{name}</text>
    <text x="{x}" y="{y + 50}" font-family="'Segoe UI', Arial, sans-serif" font-size="8pt" fill="#64748B" text-anchor="middle">{role}</text>
  </g>
'''

def draw_ea_usecase(x, y, text_lines, code="", rx=125, ry=32):
    code_svg = f'<text x="{x}" y="{y - 11}" font-family="\'Segoe UI\', Arial, sans-serif" font-size="8.5pt" font-weight="bold" fill="#1E40AF" text-anchor="middle">{code}</text>' if code else ''
    if len(text_lines) == 1:
        txt_svg = f'<text x="{x}" y="{y + (6 if code else 5)}" font-family="\'Segoe UI\', Arial, sans-serif" font-size="9.5pt" font-weight="700" fill="#000000" text-anchor="middle">{text_lines[0]}</text>'
    else:
        y_offset1 = y + 3 if code else y - 4
        y_offset2 = y + 17 if code else y + 12
        txt_svg = f'''<text x="{x}" y="{y_offset1}" font-family="'Segoe UI', Arial, sans-serif" font-size="9pt" font-weight="600" fill="#000000" text-anchor="middle">{text_lines[0]}</text>
  <text x="{x}" y="{y_offset2}" font-family="'Segoe UI', Arial, sans-serif" font-size="9pt" font-weight="600" fill="#000000" text-anchor="middle">{text_lines[1]}</text>'''

    return f'''
  <g>
    <ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#F1F6FC" stroke="#1E3A5F" stroke-width="1.8"/>
    {code_svg}
    {txt_svg}
  </g>
'''

def draw_swimlane(x, y, w, h, title):
    return f'''
  <rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#FFFFFF" stroke="#334155" stroke-width="1.5"/>
  <rect x="{x}" y="{y}" width="{w}" height="32" fill="#EBF2F8" stroke="#334155" stroke-width="1.5"/>
  <text x="{x + w/2}" y="{y + 21}" font-family="'Segoe UI', Arial, sans-serif" font-size="10pt" font-weight="bold" fill="#0F172A" text-anchor="middle">{title}</text>
'''

def draw_activity_state(x, y, w, h, lines):
    text_content = ""
    if len(lines) == 1:
        text_content = f'<text x="{x + w/2}" y="{y + h/2 + 4}" font-family="\'Segoe UI\', Arial, sans-serif" font-size="9pt" font-weight="600" fill="#000000" text-anchor="middle">{lines[0]}</text>'
    elif len(lines) == 2:
        text_content = f'''<text x="{x + w/2}" y="{y + h/2 - 3}" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="600" fill="#000000" text-anchor="middle">{lines[0]}</text>
    <text x="{x + w/2}" y="{y + h/2 + 11}" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="600" fill="#000000" text-anchor="middle">{lines[1]}</text>'''
    elif len(lines) >= 3:
        text_content = f'''<text x="{x + w/2}" y="{y + h/2 - 10}" font-family="'Segoe UI', Arial, sans-serif" font-size="8pt" font-weight="600" fill="#000000" text-anchor="middle">{lines[0]}</text>
    <text x="{x + w/2}" y="{y + h/2 + 3}" font-family="'Segoe UI', Arial, sans-serif" font-size="8pt" font-weight="600" fill="#000000" text-anchor="middle">{lines[1]}</text>
    <text x="{x + w/2}" y="{y + h/2 + 16}" font-family="'Segoe UI', Arial, sans-serif" font-size="8pt" font-weight="600" fill="#000000" text-anchor="middle">{lines[2]}</text>'''

    return f'''
  <g>
    <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" ry="10" fill="#F1F6FC" stroke="#1E3A5F" stroke-width="1.6"/>
    {text_content}
  </g>
'''

def draw_decision(cx, cy, label=""):
    label_svg = f'<text x="{cx + 26}" y="{cy - 8}" font-family="\'Segoe UI\', Arial, sans-serif" font-size="8pt" font-weight="bold" fill="#92400E">{label}</text>' if label else ''
    return f'''
  <g>
    <polygon points="{cx},{cy-18} {cx+22},{cy} {cx},{cy+18} {cx-22},{cy}" fill="#FFFBEB" stroke="#92400E" stroke-width="1.8"/>
    {label_svg}
  </g>
'''

def draw_initial_node(cx, cy):
    return f'<circle cx="{cx}" cy="{cy}" r="11" fill="#0F172A" stroke="#0F172A" stroke-width="1.5"/>'

def draw_final_node(cx, cy):
    return f'''
  <g>
    <circle cx="{cx}" cy="{cy}" r="14" fill="#ffffff" stroke="#0F172A" stroke-width="2"/>
    <circle cx="{cx}" cy="{cy}" r="9" fill="#0F172A"/>
  </g>
'''

def draw_flow_arrow(x1, y1, x2, y2, guard=""):
    guard_svg = ""
    if guard:
        mx = (x1 + x2) / 2
        my = (y1 + y2) / 2
        guard_svg = f'''
    <rect x="{mx - 25}" y="{my - 9}" width="50" height="18" fill="#ffffff" stroke="#64748B" stroke-width="0.8" rx="2"/>
    <text x="{mx}" y="{my + 4}" font-family="'Segoe UI', Arial, sans-serif" font-size="7.5pt" font-weight="bold" fill="#0F172A" text-anchor="middle">[{guard}]</text>'''
    return f'''
  <line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#1E3A5F" stroke-width="1.6" marker-end="url(#ea_solid_arrow)"/>
  {guard_svg}
'''

def draw_poly_flow(points, guard="", guard_at_index=0):
    pts_str = " ".join([f"{p[0]},{p[1]}" for p in points])
    guard_svg = ""
    if guard and len(points) >= 2:
        p1 = points[guard_at_index]
        p2 = points[guard_at_index + 1]
        mx = (p1[0] + p2[0]) / 2
        my = (p1[1] + p2[1]) / 2
        guard_svg = f'''
    <rect x="{mx - 25}" y="{my - 9}" width="50" height="18" fill="#ffffff" stroke="#64748B" stroke-width="0.8" rx="2"/>
    <text x="{mx}" y="{my + 4}" font-family="'Segoe UI', Arial, sans-serif" font-size="7.5pt" font-weight="bold" fill="#0F172A" text-anchor="middle">[{guard}]</text>'''
    return f'''
  <polyline points="{pts_str}" fill="none" stroke="#1E3A5F" stroke-width="1.6" marker-end="url(#ea_solid_arrow)"/>
  {guard_svg}
'''

def draw_fork_join(x1, y1, x2, y2):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#0F172A" stroke-width="4.5"/>'

def draw_ea_guard(x, y, text):
    w = max(34, len(text) * 8 + 14)
    return f'''
  <rect x="{x - w/2}" y="{y - 10}" width="{w}" height="20" fill="#ffffff" stroke="#64748B" stroke-width="1.0" rx="3"/>
  <text x="{x}" y="{y + 4}" font-family="'Segoe UI', Arial, sans-serif" font-size="8pt" font-weight="bold" fill="#0F172A" text-anchor="middle">[{text}]</text>
'''

def draw_seq_lifeline(cx, label, y_top=60, h_top=42, y_bottom=760, box_w=170):
    return f'''
  <!-- Lifeline {label} -->
  <rect x="{cx - box_w//2}" y="{y_top}" width="{box_w}" height="{h_top}" fill="#F1F6FC" stroke="#1E3A5F" stroke-width="1.6"/>
  <text x="{cx}" y="{y_top + 26}" font-family="'Segoe UI', Arial" font-size="9.5pt" font-weight="bold" fill="#0F172A" text-anchor="middle">{label}</text>
  <line x1="{cx}" y1="{y_top + h_top}" x2="{cx}" y2="{y_bottom}" stroke="#64748B" stroke-width="1.2" stroke-dasharray="5,4"/>
'''

def draw_seq_activation(cx, y, h, w=10):
    return f'<rect x="{cx - w//2}" y="{y}" width="{w}" height="{h}" fill="#EBF2F8" stroke="#1E3A5F" stroke-width="1.2"/>'

def draw_seq_msg(x1, x2, y, text_label, is_return=False):
    mid_x = (x1 + x2) // 2
    if is_return:
        line_svg = f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="#334155" stroke-width="1.6" stroke-dasharray="5,4" marker-end="url(#ea_return_arrow)"/>'
        fill_color = "#475569"
    else:
        line_svg = f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="#1E3A5F" stroke-width="1.6" marker-end="url(#ea_solid_arrow)"/>'
        fill_color = "#0F172A"
    
    norm_label = text_label.replace("\\n", "\n")
    if "\n" in norm_label:
        lines = [line.strip() for line in norm_label.split("\n") if line.strip()]
        start_y = y - 7 - (len(lines) - 1) * 14
        tspans = "".join([f'<tspan x="{mid_x}" dy="{0 if i == 0 else 14}">{line}</tspan>' for i, line in enumerate(lines)])
        text_svg = f'<text x="{mid_x}" y="{start_y}" font-family="\'Segoe UI\', Arial" font-size="8pt" font-weight="bold" fill="{fill_color}" text-anchor="middle" paint-order="stroke fill" stroke="#ffffff" stroke-width="4.5px" stroke-linejoin="round">{tspans}</text>'
    else:
        text_svg = f'<text x="{mid_x}" y="{y - 7}" font-family="\'Segoe UI\', Arial" font-size="8.5pt" font-weight="bold" fill="{fill_color}" text-anchor="middle" paint-order="stroke fill" stroke="#ffffff" stroke-width="4.5px" stroke-linejoin="round">{text_label}</text>'
    return f'''  {line_svg}
  {text_svg}'''

def draw_seq_self_call(cx, y, text_label, loop_w=35, loop_h=24):
    path_svg = f'<path d="M {cx} {y} L {cx + loop_w} {y} L {cx + loop_w} {y + loop_h} L {cx} {y + loop_h}" fill="none" stroke="#1E3A5F" stroke-width="1.6" marker-end="url(#ea_solid_arrow)"/>'
    text_svg = f'<text x="{cx + loop_w + 8}" y="{y + loop_h - 7}" font-family="\'Segoe UI\', Arial" font-size="8pt" font-weight="bold" fill="#0F172A" paint-order="stroke fill" stroke="#ffffff" stroke-width="4px" stroke-linejoin="round">{text_label}</text>'
    return f'''  {path_svg}
  {text_svg}'''


# ==============================================================================
# 2. USE CASE DIAGRAM (UPDATED WITH 4 ACTORS & MODERN FEATURES)
# ==============================================================================

def get_updated_use_case_svg():
    import math
    w = 1540
    h = 1090

    login_cx, login_cy, login_rx, login_ry = 780, 120, 152, 28

    def ellipse_point(cx, cy, rx, ry, deg):
        rad = math.radians(deg)
        return (cx + rx * math.cos(rad), cy + ry * math.sin(rad))

    def ellipse_x_at_dy(cx, rx, ry, dy):
        # Right or left boundary x at vertical offset dy from center
        ratio = min(0.95, abs(dy) / ry)
        return rx * math.sqrt(max(0.0, 1.0 - ratio * ratio))

    # 9 Admin use cases (cy = 185..825), Export Laporan at row 4 (425) and Pembuatan Tiket at row 9 (825)
    admin_cx, admin_rx, admin_ry = 365, 134, 28
    admin_cases = [
        (185, ["Kelola Pengguna &amp; Hak Akses", "(Staff Engineer &amp; Admin)"]),
        (265, ["Kelola Data Pelanggan", "&amp; Kontak PIC Perusahaan"]),
        (345, ["Kelola Kebijakan &amp; Matriks", "SLA (8x5 Gold / 24x7 Platinum)"]),
        (425, ["Export Laporan Eksekutif", "SLA &amp; Audit Trail Keamanan"]),
        (505, ["Penugasan Engineer Pelaksana", "&amp; Eskalasi Multi-Tier Kasus"]),
        (585, ["Monitoring Dashboard SLA", "&amp; Countdown Timer Real-time"]),
        (665, ["Verifikasi Hasil Perbaikan", "&amp; Penutupan Tiket (Closing)"]),
        (745, ["Konfigurasi Universal SMTP", "Gateway &amp; Kredensial Port"]),
        (825, ["Pembuatan Tiket Insiden Baru", "&amp; Auto Kalkulasi Tenggat SLA"]),
    ]

    # 4 Engineer use cases (cy = 200, 325, 450, 575)
    eng_cx, eng_rx, eng_ry = 1150, 138, 28
    eng_cases = [
        (200, ["Update Milestone Penanganan", "dengan Progress % &amp; Bukti Foto"]),
        (325, ["Manajemen Pause &amp; Resume", "SLA Timer (Kendala Eksternal)"]),
        (450, ["Akses &amp; Pengelolaan SOP", "Knowledge Base Runbook"]),
        (575, ["Penyelesaian Tiket", "(RCA &amp; Solusi Permanen)"]),
    ]

    # Individual <<include>> arrows from each Admin use case (non-crossing stepped stems -> distinct Login targets)
    admin_target_degs = [160, 148, 137, 128, 120, 113, 106, 100, 94]
    admin_include_svg = []
    admin_assoc_svg = []
    admin_ovals_svg = []

    for idx, (cy, lines) in enumerate(admin_cases):
        admin_ovals_svg.append(draw_ea_usecase(admin_cx, cy, lines, "", rx=admin_rx, ry=admin_ry))
        ay = 448 + idx * 7
        admin_assoc_svg.append(f'  <line x1="136" y1="{ay}" x2="{admin_cx - admin_rx}" y2="{cy}" stroke="#1E293B" stroke-width="1.8"/>')

        # Pembuatan Tiket (idx=8) exits upper-right (dy=-13) so horizontal <<extend>> at y=836 stays strictly below it
        stem_dy = -13 if idx == 8 else 0
        sy = cy + stem_dy
        sx = admin_cx + ellipse_x_at_dy(admin_cx, admin_rx, admin_ry, stem_dy)
        bx = 574 + idx * 14  # Staggered monotonically rightward: 574 .. 686 (minimum horizontal stem >= 75px)
        tx, ty = ellipse_point(login_cx, login_cy, login_rx, login_ry, admin_target_degs[idx])

        admin_include_svg.append(
            f'  <polyline points="{sx:.1f},{sy:.1f} {bx:.1f},{sy:.1f} {tx:.1f},{ty:.1f}" '
            f'fill="none" stroke="#1E3A5F" stroke-width="1.5" stroke-dasharray="6,4" marker-end="url(#ea_open_arrow)"/>'
        )
        lx = (sx + bx) / 2.0
        admin_include_svg.append(
            f'  <rect x="{lx - 31:.1f}" y="{sy - 8:.1f}" width="62" height="15" fill="#ffffff" stroke="#94A3B8" stroke-width="0.7" rx="2"/>\n'
            f'  <text x="{lx:.1f}" y="{sy + 3:.1f}" font-family="\'Segoe UI\', Arial, sans-serif" font-size="7.5pt" '
            f'font-weight="bold" font-style="italic" fill="#0F172A" text-anchor="middle">&lt;&lt;include&gt;&gt;</text>'
        )

    # Individual <<include>> arrows from each Engineer use case (non-crossing stepped stems -> distinct Login targets)
    eng_target_degs = [22, 42, 62, 80]
    eng_include_svg = []
    eng_assoc_svg = []
    eng_ovals_svg = []

    for idx, (cy, lines) in enumerate(eng_cases):
        eng_ovals_svg.append(draw_ea_usecase(eng_cx, cy, lines, "", rx=eng_rx, ry=eng_ry))
        ay = 368 + idx * 14
        eng_assoc_svg.append(f'  <line x1="1386" y1="{ay}" x2="{eng_cx + eng_rx}" y2="{cy}" stroke="#1E293B" stroke-width="1.8"/>')

        sy = cy
        sx = eng_cx - eng_rx
        bx = 928 - idx * 20  # Staggered monotonically leftward: 928, 908, 888, 868 (min horizontal stem 84px)
        tx, ty = ellipse_point(login_cx, login_cy, login_rx, login_ry, eng_target_degs[idx])

        eng_include_svg.append(
            f'  <polyline points="{sx:.1f},{sy:.1f} {bx:.1f},{sy:.1f} {tx:.1f},{ty:.1f}" '
            f'fill="none" stroke="#1E3A5F" stroke-width="1.5" stroke-dasharray="6,4" marker-end="url(#ea_open_arrow)"/>'
        )
        lx = (sx + bx) / 2.0
        eng_include_svg.append(
            f'  <rect x="{lx - 31:.1f}" y="{sy - 8:.1f}" width="62" height="15" fill="#ffffff" stroke="#94A3B8" stroke-width="0.7" rx="2"/>\n'
            f'  <text x="{lx:.1f}" y="{sy + 3:.1f}" font-family="\'Segoe UI\', Arial, sans-serif" font-size="7.5pt" '
            f'font-weight="bold" font-style="italic" fill="#0F172A" text-anchor="middle">&lt;&lt;include&gt;&gt;</text>'
        )

    # Extend coordinates at y=836 between Pengiriman Notifikasi Email and Pembuatan Tiket Insiden Baru
    ext_y = 836
    ext_x_start = eng_cx - ellipse_x_at_dy(eng_cx, eng_rx, 28, ext_y - 825)
    ext_x_end = admin_cx + ellipse_x_at_dy(admin_cx, admin_rx, admin_ry, ext_y - 825)
    ext_mid_x = (ext_x_start + ext_x_end) / 2.0

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "uc", "Helpdesk Ticketing SLA", "Use Case Model - Enterprise Architect 16")}

  <!-- System Boundary / Subject -->
  <rect x="180" y="50" width="1170" height="1015" fill="#FFFFFF" stroke="#334155" stroke-width="1.8"/>
  <rect x="180" y="50" width="1170" height="34" fill="#E4EEF9" stroke="#334155" stroke-width="1.8"/>
  <text x="765" y="72" font-family="'Segoe UI', Arial, sans-serif" font-size="11pt" font-weight="bold" fill="#0F172A" text-anchor="middle">Sistem Helpdesk &amp; Monitoring SLA 24x7 (PT Global Transformasi Teknologi)</text>

  <!-- ================= 4 AKTOR RESMI SISTEM ================= -->
  {draw_ea_actor(80, 470, "Admin / Helpdesk", "Service Delivery Lead")}
  {draw_ea_actor(80, 945, "Customer / Klien", "Tokenized Self-Service")}
  {draw_ea_actor(1445, 385, "IT Support Engineer", "Technical Specialist")}
  {draw_ea_system_actor(1445, 796, "Universal SMTP", "Notification Gateway")}

  <!-- ================= SHARED ENTRY POINT: LOGIN & AUTENTIKASI ================= -->
  {draw_ea_usecase(login_cx, login_cy, ["Login &amp; Autentikasi RBAC"], "", rx=login_rx, ry=login_ry)}

  <!-- ================= KOLOM KIRI: 9 USE CASE ADMIN ================= -->
{chr(10).join(admin_ovals_svg)}

  <!-- ================= KOLOM KIRI BAWAH: 2 USE CASE CUSTOMER (Tanpa Login) ================= -->
  {draw_ea_usecase(admin_cx, 920, ["Monitoring Tiket Real-time", "via Secure Token Magic Link"], "", rx=admin_rx, ry=admin_ry)}
  {draw_ea_usecase(admin_cx, 1000, ["Verifikasi Hasil Perbaikan", "&amp; Konfirmasi Selesai"], "", rx=admin_rx, ry=admin_ry)}

  <!-- ================= KOLOM KANAN: 4 USE CASE ENGINEER ================= -->
{chr(10).join(eng_ovals_svg)}

  <!-- ================= KOLOM KANAN BAWAH: PENGIRIMAN NOTIFIKASI EMAIL (Sejajar Pembuatan Tiket di y=825) ================= -->
  {draw_ea_usecase(eng_cx, 825, ["Pengiriman Notifikasi Email", "Insiden &amp; Peringatan SLA"], "", rx=eng_rx, ry=28)}

  <!-- ================= GARIS ASOSIASI AKTOR ================= -->
{chr(10).join(admin_assoc_svg)}
  <line x1="115" y1="935" x2="{admin_cx - admin_rx}" y2="920" stroke="#1E293B" stroke-width="1.8"/>
  <line x1="115" y1="965" x2="{admin_cx - admin_rx}" y2="1000" stroke="#1E293B" stroke-width="1.8"/>
{chr(10).join(eng_assoc_svg)}
  <line x1="1375" y1="825" x2="{eng_cx + eng_rx}" y2="825" stroke="#1E293B" stroke-width="1.8"/>

  <!-- ================= RELASI INDIVIDUAL «include» KE LOGIN (TERPISAH PER USE CASE) ================= -->
{chr(10).join(admin_include_svg)}
{chr(10).join(eng_include_svg)}

  <!-- ================= RELASI «extend» ANTAR USE CASE (BEBAS TUMPANG TINDIH) ================= -->
  <!-- 1. Notifikasi Email <<extend>> Pembuatan Tiket (Jalur Horizontal Bersih di y=836 tanpa melewati garis include) -->
  <line x1="{ext_x_start:.1f}" y1="{ext_y}" x2="{ext_x_end:.1f}" y2="{ext_y}" stroke="#1E3A5F" stroke-width="1.7" stroke-dasharray="6,4" marker-end="url(#ea_open_arrow)"/>
  <rect x="{ext_mid_x - 38:.1f}" y="{ext_y - 10}" width="76" height="19" fill="#ffffff" stroke="#64748B" stroke-width="1.0" rx="3"/>
  <text x="{ext_mid_x:.1f}" y="{ext_y + 3}" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="bold" font-style="italic" fill="#0F172A" text-anchor="middle">&lt;&lt;extend&gt;&gt;</text>

  <!-- 2. Pause/Resume SLA <<extend>> Update Milestone Penanganan -->
  <line x1="{eng_cx}" y1="297" x2="{eng_cx}" y2="230" stroke="#1E3A5F" stroke-width="1.7" stroke-dasharray="6,4" marker-end="url(#ea_open_arrow)"/>
  <rect x="{eng_cx - 38}" y="255" width="76" height="19" fill="#ffffff" stroke="#64748B" stroke-width="1.0" rx="3"/>
  <text x="{eng_cx}" y="268" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="bold" font-style="italic" fill="#0F172A" text-anchor="middle">&lt;&lt;extend&gt;&gt;</text>

  <!-- 3. Knowledge Base <<extend>> Penyelesaian Tiket (RCA & Solusi) -->
  <line x1="{eng_cx}" y1="478" x2="{eng_cx}" y2="545" stroke="#1E3A5F" stroke-width="1.7" stroke-dasharray="6,4" marker-end="url(#ea_open_arrow)"/>
  <rect x="{eng_cx - 38}" y="502" width="76" height="19" fill="#ffffff" stroke="#64748B" stroke-width="1.0" rx="3"/>
  <text x="{eng_cx}" y="515" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="bold" font-style="italic" fill="#0F172A" text-anchor="middle">&lt;&lt;extend&gt;&gt;</text>

</svg>'''
    return svg

# ==============================================================================
# 3. ACTIVITY DIAGRAMS (5 SCENARIOS)
# ==============================================================================

def get_activity_login_svg():
    w = 1200
    h = 920
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "act", "Autentikasi &amp; RBAC", "Activity Diagram: Login Pengguna")}

  <!-- 3 Swimlanes -->
  {draw_swimlane(40, 50, 360, 840, "Pengguna (Admin / IT Engineer)")}
  {draw_swimlane(400, 50, 400, 840, "Frontend Client (Vue 3 + Pinia)")}
  {draw_swimlane(800, 50, 360, 840, "Backend API &amp; MySQL Database")}

  <!-- Swimlane 1: Pengguna -->
  {draw_initial_node(220, 110)}
  {draw_activity_state(120, 150, 200, 46, ["Buka Halaman Login", "Input Email &amp; Password"])}
  {draw_flow_arrow(220, 121, 220, 150)}

  <!-- Ke Swimlane 2: Frontend Validasi -->
  {draw_poly_flow([(220, 196), (220, 230), (600, 230), (600, 260)])}
  {draw_activity_state(500, 260, 200, 46, ["Validasi Format Email", "&amp; Kelengkapan Input"])}

  <!-- Decision Frontend -->
  {draw_decision(600, 340, "Valid?")}
  {draw_flow_arrow(600, 306, 600, 322)}

  <!-- Jika Tidak Valid -> Kembali ke Pengguna -->
  {draw_poly_flow([(578, 340), (220, 340), (220, 196)], guard="Tidak")}

  <!-- Jika Valid -> Kirim POST Request ke Backend -->
  {draw_poly_flow([(600, 358), (600, 400), (980, 400), (980, 430)], guard="Ya")}

  <!-- Swimlane 3: Backend & Database -->
  {draw_activity_state(880, 430, 200, 46, ["Cari User Aktif di DB", "dan Bandingkan Hash (bcrypt)"])}
  {draw_flow_arrow(980, 476, 980, 510)}

  <!-- Decision Backend Autentikasi -->
  {draw_decision(980, 528, "Autentik?")}

  <!-- Jika Gagal -> Kirim HTTP 401 ke UI -->
  {draw_poly_flow([(958, 528), (600, 528), (600, 476)], guard="Tidak")}
  {draw_activity_state(500, 430, 200, 46, ["Tampilkan Pesan Error:", "Kredensial Tidak Sesuai"])}

  <!-- Jika Berhasil -> Generate JWT Token & Response -->
  {draw_activity_state(880, 600, 200, 46, ["Generate JWT Token", "&amp; Return User Role"])}
  {draw_flow_arrow(980, 546, 980, 600, guard="Ya")}

  <!-- Ke Frontend Simpan State & Redirect -->
  {draw_poly_flow([(980, 646), (980, 675), (600, 675), (600, 700)])}
  {draw_activity_state(490, 700, 220, 52, ["Simpan Token di LocalStorage", "&amp; Redirect Route Berdasarkan Role", "(Admin: /dashboard, Eng: /tickets)"])}

  <!-- Final Node di Swimlane Pengguna -->
  {draw_poly_flow([(490, 726), (220, 726), (220, 765)])}
  {draw_activity_state(120, 765, 200, 40, ["Masuk ke Dashboard Sistem"])}
  {draw_final_node(220, 840)}
  {draw_flow_arrow(220, 805, 220, 826)}

</svg>'''
    return svg

def get_activity_penanganan_tiket_svg():
    w = 1350
    h = 1050
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "act", "Operasional Helpdesk", "Activity Diagram: Penanganan Tiket &amp; SLA Flow")}

  <!-- 3 Swimlanes -->
  {draw_swimlane(40, 50, 420, 970, "Admin / Service Desk Lead")}
  {draw_swimlane(460, 50, 430, 970, "IT Support Engineer")}
  {draw_swimlane(890, 50, 420, 970, "Sistem SLA &amp; Database")}

  <!-- Admin Flow Mulai -->
  {draw_initial_node(250, 100)}
  {draw_activity_state(140, 135, 220, 46, ["Input Laporan Gangguan Klien", "&amp; Pilih Customer &amp; Severity"])}
  {draw_flow_arrow(250, 111, 250, 135)}

  <!-- Ke Sistem: Hitung SLA & Generate Tiket -->
  {draw_poly_flow([(250, 181), (250, 210), (1100, 210), (1100, 235)])}
  {draw_activity_state(990, 235, 220, 52, ["Hitung SLA Respon &amp; Resolusi", "Berdasarkan Tier (8x5 / 24x7)", "&amp; Generate Token Pelacakan"])}

  <!-- Admin: Assign Engineer -->
  {draw_poly_flow([(1100, 287), (1100, 315), (250, 315), (250, 340)])}
  {draw_activity_state(140, 340, 220, 46, ["Tugaskan Engineer Pelaksana", "(Kirim Notifikasi Email Opsional)"])}

  <!-- Engineer: Terima Tiket & Mulai Pengerjaan -->
  {draw_poly_flow([(250, 386), (250, 415), (675, 415), (675, 440)])}
  {draw_activity_state(565, 440, 220, 46, ["Buka Halaman Tiket &amp;", "Mulai Penanganan (IN_PROGRESS)"])}

  <!-- Loop Penanganan & Milestone -->
  {draw_activity_state(565, 515, 220, 52, ["Lakukan Investigasi Masalah,", "Update Milestone Progress %", "&amp; Upload Foto Bukti Pengerjaan"])}
  {draw_flow_arrow(675, 486, 675, 515)}

  <!-- Decision: Butuh Pending / Part Indent? -->
  {draw_decision(675, 600, "Kendala Eksternal?")}
  {draw_flow_arrow(675, 567, 675, 582)}

  <!-- Cabang Pause SLA -->
  {draw_activity_state(565, 655, 220, 46, ["Ajukan SLA Pause", "dengan Alasan Valid"])}
  {draw_flow_arrow(675, 618, 675, 655, guard="Ya")}

  <!-- Sistem Bekukan Timer -->
  {draw_poly_flow([(785, 678), (990, 678)])}
  {draw_activity_state(990, 655, 220, 46, ["Bekukan Countdown SLA", "Status: PAUSED"])}

  <!-- Resume SLA saat Kendala Selesai -->
  {draw_poly_flow([(1100, 701), (1100, 735), (785, 735)])}
  {draw_activity_state(565, 715, 220, 46, ["Resume Penanganan", "Timer SLA Berlanjut"])}

  <!-- Merge Flow ke Resolusi -->
  {draw_poly_flow([(653, 600), (510, 600), (510, 785), (565, 785)], guard="Tidak")}
  {draw_flow_arrow(675, 761, 675, 785)}

  <!-- Input RCA & Resolusi -->
  {draw_activity_state(565, 785, 220, 52, ["Input Root Cause Analysis (RCA),", "Solusi Permanen, &amp; Rekomendasi", "Status: RESOLVED"])}

  <!-- Notifikasi ke Customer & Verifikasi Admin -->
  {draw_poly_flow([(785, 811), (990, 811)])}
  {draw_activity_state(990, 785, 220, 52, ["Generate Link Verifikasi", "(Kirim Notifikasi Email Opsional)"])}

  <!-- Admin Tutup Tiket -->
  {draw_poly_flow([(1100, 837), (1100, 875), (250, 875), (250, 895)])}
  {draw_activity_state(140, 895, 220, 46, ["Verifikasi Hasil Penanganan", "&amp; Ubah Status ke CLOSED"])}

  <!-- Final End Node -->
  {draw_final_node(250, 985)}
  {draw_flow_arrow(250, 941, 250, 971)}

</svg>'''
    return svg

def get_activity_monitoring_customer_svg():
    w = 1200
    h = 920
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "act", "Self-Service Customer", "Activity Diagram: Monitoring Tiket oleh Customer")}

  <!-- 3 Swimlanes -->
  {draw_swimlane(40, 50, 360, 840, "Customer / Klien Pelapor")}
  {draw_swimlane(400, 50, 400, 840, "Public Tracking Portal (Vue 3)")}
  {draw_swimlane(800, 50, 360, 840, "Backend API &amp; Database")}

  <!-- Customer Klik Magic Link -->
  {draw_initial_node(220, 110)}
  {draw_activity_state(120, 150, 200, 46, ["Akses Link Pelacakan Ber-token", "(via Email / Portal Mandiri)"])}
  {draw_flow_arrow(220, 121, 220, 150)}

  <!-- Ke Frontend Portal -->
  {draw_poly_flow([(220, 196), (220, 230), (600, 230), (600, 255)])}
  {draw_activity_state(500, 255, 200, 46, ["Buka Halaman Public Tracking", "Ekstrak Token Keamanan"])}

  <!-- Ke Backend API Verifikasi Token -->
  {draw_poly_flow([(600, 301), (600, 335), (980, 335), (980, 360)])}
  {draw_activity_state(880, 360, 200, 46, ["Validasi Token Anti-IDOR", "di Tabel Tiket MySQL"])}

  <!-- Decision Token Valid -->
  {draw_decision(980, 445, "Token Valid?")}
  {draw_flow_arrow(980, 406, 980, 427)}

  <!-- Jika Tidak Valid -> Halaman 404 -->
  {draw_poly_flow([(958, 445), (600, 445), (600, 410)], guard="Tidak")}
  {draw_activity_state(500, 364, 200, 46, ["Tampilkan Pesan:", "Link Tidak Valid / Expired"])}

  <!-- Jika Valid -> Return Data Tiket Lengkap -->
  {draw_activity_state(880, 515, 200, 52, ["Ambil Status, Countdown SLA,", "Milestones Penanganan, Bukti,", "&amp; Catatan Engineer"])}
  {draw_flow_arrow(980, 463, 980, 515, guard="Ya")}

  <!-- Render di Frontend Portal -->
  {draw_poly_flow([(980, 567), (980, 600), (600, 600), (600, 625)])}
  {draw_activity_state(490, 625, 220, 52, ["Render Live Countdown SLA,", "Progress Bar Penanganan,", "&amp; Riwayat Milestone Lengkap"])}

  <!-- Customer Memantau & Beri Feedback -->
  {draw_poly_flow([(490, 651), (220, 651), (220, 680)])}
  {draw_activity_state(120, 680, 200, 46, ["Pantau Perkembangan Perbaikan", "&amp; Tinjau Bukti Pekerjaan"])}

  <!-- Decision: Selesai? -->
  {draw_decision(220, 755, "Selesai?")}
  {draw_flow_arrow(220, 726, 220, 737)}

  {draw_final_node(220, 835)}
  {draw_flow_arrow(220, 773, 220, 821, guard="Ya")}

</svg>'''
    return svg

def get_activity_diagram_sistem_usulan_svg():
    w = 1450
    h = 1100
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "act", "Helpdesk Ticketing SLA", "Activity Diagram: Alur Operasional Sistem Usulan Terintegrasi")}

  <!-- 5 Swimlanes (Kondisi Produksi Terbaru PT GTT) -->
  {draw_swimlane(30, 50, 270, 1020, "Customer PIC / Klien (Pelapor)")}
  {draw_swimlane(300, 50, 280, 1020, "Admin / Helpdesk Lead (Service Delivery)")}
  {draw_swimlane(580, 50, 310, 1020, "Sistem Web Helpdesk (Engine &amp; DB)")}
  {draw_swimlane(890, 50, 290, 1020, "IT Support Engineer (Technical Specialist)")}
  {draw_swimlane(1180, 50, 240, 1020, "Vendor Principal / Rekanan OEM")}

  <!-- 1. Customer: Start & Lapor Gangguan -->
  {draw_initial_node(165, 110)}
  {draw_activity_state(65, 140, 200, 50, ["Melaporkan Insiden IT via", "Portal Web, Email, atau Hotline"])}
  {draw_flow_arrow(165, 121, 165, 140)}

  <!-- Ke Admin: Verifikasi Data & Kontrak SLA -->
  {draw_poly_flow([(165, 190), (165, 210), (440, 210), (440, 230)])}
  {draw_activity_state(335, 230, 210, 52, ["Verifikasi Profil Klien,", "Kontrak SLA, &amp; Kontak PIC"])}

  <!-- Admin: Input Tiket & Checkbox Notifikasi Email -->
  {draw_flow_arrow(440, 282, 440, 305)}
  {draw_activity_state(335, 305, 210, 52, ["Input Tiket Baru &amp; Opsi", "Kirim Email Notifikasi (Toggle)"])}

  <!-- Ke Sistem: Otomasi Penomoran, SLA Deadlines, Token & Email -->
  {draw_poly_flow([(440, 357), (440, 375), (735, 375), (735, 395)])}
  {draw_activity_state(610, 395, 250, 60, ["Generate Nomor Tiket Unik,", "Hitung Batas SLA Response/Resolusi,", "Tokenize Link (Kirim Email Opsional)"])}

  <!-- Kembali ke Admin: Penugasan Engineer (Dispatch) -->
  {draw_poly_flow([(610, 425), (440, 425), (440, 465)])}
  {draw_activity_state(335, 465, 210, 48, ["Dispatch Penugasan Tiket ke", "IT Support Engineer Bertugas"])}

  <!-- Ke IT Support Engineer: Mulai Penanganan -->
  {draw_poly_flow([(545, 489), (1035, 489), (1035, 515)])}
  {draw_activity_state(925, 515, 220, 50, ["Mulai Penanganan (IN_PROGRESS),", "Stop SLA Respon &amp; Buka SOP KB"])}

  <!-- Engineer: Update Milestone & Upload Bukti Foto Terkompresi -->
  {draw_flow_arrow(1035, 565, 1035, 585)}
  {draw_activity_state(925, 585, 220, 50, ["Update Milestone Progres % &amp;", "Upload Foto Bukti Pengerjaan"])}

  <!-- Decision 1: Perlu Pause / Freeze SLA? -->
  {draw_flow_arrow(1035, 635, 1035, 652)}
  <polygon points="1035,652 1057,670 1035,688 1013,670" fill="#FFFBEB" stroke="#92400E" stroke-width="1.8"/>
  <text x="1062" y="665" font-family="'Segoe UI', Arial, sans-serif" font-size="8pt" font-weight="bold" fill="#92400E">Pause SLA?</text>

  <!-- Jika Ya -> Sistem Bekukan SLA Timer -->
  {draw_flow_arrow(1013, 670, 850, 670, guard="Ya")}
  {draw_activity_state(620, 646, 230, 48, ["SLA Freeze: Bekukan Timer,", "Simpan Alasan Pause di Tiket"])}

  <!-- Saat kendala tuntas: Resume SLA flow -->
  {draw_poly_flow([(735, 694), (735, 760), (1013, 760)], guard="Resume")}

  <!-- Jika Tidak Pause -> Decision 2: Eskalasi Vendor OEM? -->
  {draw_flow_arrow(1035, 688, 1035, 742, guard="Tidak")}

  <!-- Decision 2: Eskalasi Vendor? (Label di atas diamond, terpisah dari badge) -->
  <polygon points="1035,742 1057,760 1035,778 1013,760" fill="#FFFBEB" stroke="#92400E" stroke-width="1.8"/>
  <text x="1065" y="738" font-family="'Segoe UI', Arial, sans-serif" font-size="8pt" font-weight="bold" fill="#92400E">Eskalasi Vendor?</text>

  <!-- Jika Ya -> Koordinasi Vendor Principal (Tanpa sebut merek spesifik) -->
  <line x1="1057" y1="760" x2="1195" y2="760" stroke="#1E3A5F" stroke-width="1.6" marker-end="url(#ea_solid_arrow)"/>
  {draw_ea_guard(1125, 760, "Ya")}
  {draw_activity_state(1195, 736, 215, 48, ["Buka Case Dukungan Vendor,", "Proses RMA Penggantian Suku Cadang"])}

  <!-- Flow balik dari Vendor ke Engineer Resolusi -->
  {draw_poly_flow([(1302, 784), (1302, 850), (1145, 850)])}

  <!-- Jika Tidak Eskalasi -> Engineer Input RCA & Solusi -->
  {draw_flow_arrow(1035, 778, 1035, 825, guard="Tidak")}
  {draw_activity_state(925, 825, 220, 50, ["Input Root Cause Analysis (RCA)", "&amp; Solusi Permanen Perbaikan"])}

  <!-- Flow ke Sistem: Set Status RESOLVED & Kunci SLA -->
  <line x1="925" y1="850" x2="850" y2="850" stroke="#1E3A5F" stroke-width="1.6" marker-end="url(#ea_solid_arrow)"/>
  {draw_activity_state(620, 825, 230, 50, ["Status Tiket = RESOLVED,", "Kunci Durasi SLA Resolusi"])}

  <!-- Flow ke Customer: Verifikasi & Konfirmasi Selesai -->
  {draw_poly_flow([(620, 850), (165, 850), (165, 885)])}
  {draw_activity_state(55, 885, 220, 52, ["Buka Link Tracking Ber-token,", "Verifikasi Layanan &amp; Konfirmasi Selesai"])}

  <!-- Flow ke Admin: Verifikasi & Close Tiket -->
  {draw_poly_flow([(275, 911), (440, 911), (440, 940)])}
  {draw_activity_state(330, 940, 220, 52, ["Verifikasi Hasil Perbaikan &amp;", "Penutupan Tiket (CLOSED)"])}

  <!-- Final End Node di Kolom Admin -->
  <line x1="440" y1="992" x2="440" y2="1010" stroke="#1E3A5F" stroke-width="1.6" marker-end="url(#ea_solid_arrow)"/>
  {draw_final_node(440, 1024)}

</svg>'''
    return svg

def get_activity_knowledge_base_svg():
    w = 1200
    h = 920
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "act", "Knowledge Base SOP", "Activity Diagram: Pengelolaan &amp; Pencarian SOP Runbook")}

  <!-- 3 Swimlanes -->
  {draw_swimlane(40, 50, 360, 840, "User (Admin / IT Engineer)")}
  {draw_swimlane(400, 50, 400, 840, "Modul Knowledge Base (UI &amp; API)")}
  {draw_swimlane(800, 50, 360, 840, "Penyimpanan Berkas &amp; MySQL")}

  <!-- Mulai: Buka Modul KB -->
  {draw_initial_node(220, 110)}
  {draw_activity_state(120, 150, 200, 46, ["Buka Menu Knowledge Base", "&amp; Input Kata Kunci Gangguan"])}
  {draw_flow_arrow(220, 121, 220, 150)}

  <!-- Modul KB: Query & Filter -->
  {draw_poly_flow([(220, 196), (220, 230), (600, 230), (600, 255)])}
  {draw_activity_state(500, 255, 200, 46, ["Cari SOP Berdasarkan Kategori", "&amp; Fulltext Search Artikel"])}

  <!-- Database MySQL Query -->
  {draw_poly_flow([(600, 301), (600, 335), (980, 335), (980, 360)])}
  {draw_activity_state(880, 360, 200, 46, ["Execute SELECT pada", "Tabel knowledge_base"])}

  <!-- Decision Solusi Ada? -->
  {draw_decision(600, 440, "Ditemukan?")}
  {draw_poly_flow([(980, 406), (980, 440), (622, 440)])}

  <!-- Jika Ada -> Baca & Download SOP Lampiran -->
  {draw_poly_flow([(578, 440), (220, 440), (220, 480)], guard="Ya")}
  {draw_activity_state(120, 480, 200, 46, ["Pelajari Prosedur Penanganan", "&amp; Unduh Lampiran PDF/Word"])}
  {draw_final_node(220, 570)}
  {draw_flow_arrow(220, 526, 220, 556)}

  <!-- Jika Tidak Ada -> Buat SOP Baru -->
  {draw_activity_state(500, 510, 200, 46, ["Buka Form Pembuatan SOP Baru"])}
  {draw_flow_arrow(600, 458, 600, 510, guard="Tidak")}

  {draw_poly_flow([(500, 533), (320, 533), (320, 620), (220, 620), (220, 650)])}
  {draw_activity_state(120, 650, 200, 52, ["Input Judul, Kategori, Konten,", "&amp; Upload Dokumen SOP Lampiran"])}

  <!-- Validasi & Simpan File Storage -->
  {draw_poly_flow([(220, 702), (220, 730), (600, 730), (600, 755)])}
  {draw_activity_state(500, 755, 200, 46, ["Simpan File Dokumen ke", "./uploads/kb/ via Multer"])}

  <!-- Simpan Record ke Database -->
  {draw_poly_flow([(700, 778), (880, 778)])}
  {draw_activity_state(880, 755, 200, 46, ["INSERT INTO knowledge_base", "&amp; Update Index Pencarian"])}

  {draw_final_node(980, 840)}
  {draw_flow_arrow(980, 801, 980, 826)}

</svg>'''
    return svg

def get_activity_customer_sla_svg():
    w = 1200
    h = 920
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "act", "Manajemen Kontrak SLA", "Activity Diagram: Registrasi Customer &amp; Binding SLA Tier")}

  <!-- 3 Swimlanes -->
  {draw_swimlane(40, 50, 360, 840, "Admin / Helpdesk Lead")}
  {draw_swimlane(400, 50, 400, 840, "Modul Customer &amp; Kontrak")}
  {draw_swimlane(800, 50, 360, 840, "SLA Calculation Engine &amp; DB")}

  <!-- Mulai: Admin Input Data Customer -->
  {draw_initial_node(220, 110)}
  {draw_activity_state(120, 150, 200, 46, ["Buka Menu Pelanggan &amp;", "Input Data Perusahaan Baru"])}
  {draw_flow_arrow(220, 121, 220, 150)}

  <!-- Pilih SLA Tier -->
  {draw_activity_state(120, 225, 200, 46, ["Pilih SLA Tier Kontrak:", "8x5 GOLD atau 24x7 PLATINUM"])}
  {draw_flow_arrow(220, 196, 220, 225)}

  <!-- Input PIC Kontak -->
  {draw_activity_state(120, 300, 200, 46, ["Input Daftar PIC Pelanggan", "(Nama, Telepon, Email Kontak)"])}
  {draw_flow_arrow(220, 271, 220, 300)}

  <!-- Kirim ke Modul Frontend -->
  {draw_poly_flow([(220, 346), (220, 380), (600, 380), (600, 405)])}
  {draw_activity_state(500, 405, 200, 46, ["Validasi Keunikan Nama Perusahaan", "&amp; Format Data Kontak PIC"])}

  <!-- Simpan ke Database -->
  {draw_poly_flow([(600, 451), (600, 485), (980, 485), (980, 510)])}
  {draw_activity_state(880, 510, 200, 46, ["Simpan Customer &amp; PIC", "di Tabel Relasional MySQL"])}

  <!-- Binding SLA Matrix -->
  {draw_activity_state(880, 585, 200, 52, ["Hubungkan Kontrak Pelanggan", "dengan Matrix Target SLA", "(P1, P2, P3 Respon &amp; Resolusi)"])}
  {draw_flow_arrow(980, 556, 980, 585)}

  <!-- Notifikasi Konfirmasi -->
  {draw_poly_flow([(980, 637), (980, 670), (600, 670), (600, 695)])}
  {draw_activity_state(500, 695, 200, 46, ["Tampilkan Notifikasi Sukses:", "Profil Customer &amp; SLA Aktif"])}

  <!-- Selesai di Admin -->
  {draw_poly_flow([(500, 718), (220, 718), (220, 745)])}
  {draw_activity_state(120, 745, 200, 46, ["Customer Siap Menerima", "Layanan Helpdesk SLA 24x7"])}
  {draw_final_node(220, 835)}
  {draw_flow_arrow(220, 791, 220, 821)}

</svg>'''
    return svg


def get_activity_kelola_pengguna_svg():
    w = 1200
    h = 920
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "act", "Manajemen Akun &amp; Hak Akses", "Activity Diagram: Kelola Pengguna &amp; Hak Akses (RBAC)")}

  <!-- 3 Swimlanes -->
  {draw_swimlane(40, 50, 360, 840, "Admin / Helpdesk Lead")}
  {draw_swimlane(400, 50, 400, 840, "Modul Pengguna (Vue 3 Client)")}
  {draw_swimlane(800, 50, 360, 840, "Auth Engine &amp; Database (MySQL)")}

  <!-- 1. Admin Buka Menu User -->
  {draw_initial_node(220, 110)}
  {draw_activity_state(120, 150, 200, 46, ["Buka Menu Kelola Pengguna", "&amp; Klik 'Tambah Pengguna'"])}
  {draw_flow_arrow(220, 121, 220, 150)}

  <!-- 2. Admin Input Data Form -->
  {draw_activity_state(120, 230, 200, 52, ["Input Nama, Email, Password,", "No Telepon &amp; Pilih Role", "(ADMIN atau ENGINEER)"])}
  {draw_flow_arrow(220, 196, 220, 230)}

  <!-- 3. Frontend Validasi -->
  {draw_poly_flow([(220, 282), (220, 315), (600, 315), (600, 340)])}
  {draw_activity_state(500, 340, 200, 46, ["Validasi Format Email &amp;", "Kelengkapan Form Input"])}

  <!-- Decision: Form Valid? -->
  {draw_decision(600, 425, "Form Valid?")}
  {draw_flow_arrow(600, 386, 600, 407)}

  <!-- Jika Tidak Valid -> Kembali ke Input -->
  {draw_poly_flow([(578, 425), (220, 425), (220, 282)], guard="Tidak")}

  <!-- Jika Valid -> Kirim POST ke Backend -->
  {draw_poly_flow([(600, 443), (600, 490), (980, 490), (980, 515)], guard="Ya")}
  {draw_activity_state(880, 515, 200, 46, ["Cek Duplikasi Email di DB:", "SELECT * FROM users"])}

  <!-- Decision: Email Unik? -->
  {draw_decision(980, 595, "Email Unik?")}
  {draw_flow_arrow(980, 561, 980, 577)}

  <!-- Jika Email Duplikat -> Tampilkan Error -->
  {draw_poly_flow([(958, 595), (600, 595), (600, 545)], guard="Tidak")}
  {draw_activity_state(500, 500, 200, 46, ["Tampilkan Pesan Peringatan:", "Email Sudah Terdaftar!"])}

  <!-- Jika Unik -> Hash Bcrypt & Insert DB -->
  {draw_activity_state(880, 660, 200, 52, ["Hash Password (Bcrypt Salt 10),", "INSERT INTO users &amp;", "Set isActive = TRUE"])}
  {draw_flow_arrow(980, 613, 980, 660, guard="Ya")}

  <!-- Berhasil -> Notifikasi Frontend -->
  {draw_poly_flow([(880, 686), (600, 686), (600, 715)])}
  {draw_activity_state(500, 715, 200, 46, ["Tampilkan Toast Sukses &amp;", "Perbarui Tabel Pengguna"])}

  <!-- Selesai di Admin -->
  {draw_poly_flow([(500, 738), (220, 738), (220, 765)])}
  {draw_activity_state(120, 765, 200, 46, ["Akun Aktif &amp; Siap Digunakan", "Sesuai Hak Akses Role"])}

  {draw_final_node(220, 840)}
  {draw_flow_arrow(220, 811, 220, 826)}

</svg>'''
    return svg

def get_activity_dashboard_sla_svg():
    w = 1200
    h = 920
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "act", "Monitoring Layanan 24x7", "Activity Diagram: Monitoring Dashboard SLA &amp; Real-time Countdown")}

  <!-- 3 Swimlanes -->
  {draw_swimlane(40, 50, 360, 840, "Admin / Helpdesk Lead")}
  {draw_swimlane(400, 50, 400, 840, "Dashboard SPA Client (Vue 3 + Pinia)")}
  {draw_swimlane(800, 50, 360, 840, "SLA Calculation Engine &amp; DB")}

  <!-- 1. Admin Akses Dashboard -->
  {draw_initial_node(220, 110)}
  {draw_activity_state(120, 150, 200, 46, ["Buka Dashboard Utama", "Monitoring SLA 24x7"])}
  {draw_flow_arrow(220, 121, 220, 150)}

  <!-- 2. Frontend Request SLA Metrics -->
  {draw_poly_flow([(220, 196), (220, 230), (600, 230), (600, 255)])}
  {draw_activity_state(500, 255, 200, 46, ["Request Metrik Agregasi SLA:", "GET /api/dashboard/sla-metrics"])}

  <!-- 3. Engine Query DB -->
  {draw_poly_flow([(600, 301), (600, 335), (980, 335), (980, 360)])}
  {draw_activity_state(880, 360, 200, 52, ["Ambil Tiket Aktif &amp; Hitung Sisa", "Target SLA Respon &amp; Resolusi", "Berdasarkan Tier (8x5 / 24x7)"])}

  <!-- 4. Kalkulasi Metrik & Kepatuhan -->
  {draw_activity_state(880, 450, 200, 52, ["Kalkulasi Metrik Kepatuhan %", "Durasi Terpause &amp; Deteksi", "Tiket Status BREACHED"])}
  {draw_flow_arrow(980, 412, 980, 450)}

  <!-- 5. Render Frontend -->
  {draw_poly_flow([(880, 476), (600, 476), (600, 520)])}
  {draw_activity_state(500, 520, 200, 52, ["Render Kartu Metrik,", "Donut Chart Kepatuhan SLA,", "&amp; Tabel Countdown Timer"])}

  <!-- 6. Interval Polling Timer -->
  {draw_activity_state(500, 615, 200, 46, ["Jalankan Background Interval", "Hitung Mundur Waktu (Tiap Detik)"])}
  {draw_flow_arrow(600, 572, 600, 615)}

  <!-- 7. Deteksi Warning < 1 Jam (Label di atas branch, Guard [Ya] di vertikal leg - Tanpa Overlap) -->
  <polygon points="600,682 622,700 600,718 578,700" fill="#FFFBEB" stroke="#92400E" stroke-width="1.8"/>
  <text x="630" y="682" font-family="'Segoe UI', Arial, sans-serif" font-size="8pt" font-weight="bold" fill="#92400E">Sisa &lt; 1 Jam?</text>
  <line x1="600" y1="661" x2="600" y2="682" stroke="#1E3A5F" stroke-width="1.6" marker-end="url(#ea_solid_arrow)"/>

  <!-- Jika Ya -> Render Badge Kuning/Merah -->
  <path d="M 622 700 L 680 700 L 680 740" fill="none" stroke="#1E3A5F" stroke-width="1.6" marker-end="url(#ea_solid_arrow)"/>
  {draw_ea_guard(680, 718, "Ya")}
  {draw_activity_state(580, 740, 200, 46, ["Tampilkan Peringatan Visual", "Badge Kuning / Merah (Urgent)"])}

  <!-- Jika Tidak -> Warna Normal Hijau -->
  <path d="M 578 700 L 500 700 L 500 740" fill="none" stroke="#1E3A5F" stroke-width="1.6" marker-end="url(#ea_solid_arrow)"/>
  {draw_ea_guard(539, 700, "Tidak")}
  {draw_activity_state(420, 740, 160, 46, ["Badge Normal", "(Hijau Terkendali)"])}

  <!-- Alur dari Badge Normal & Peringatan Visual ke Monitoring Admin -->
  {draw_poly_flow([(420, 763), (220, 763), (220, 775)])}
  <path d="M 680 786 L 680 795 L 320 795" fill="none" stroke="#1E3A5F" stroke-width="1.6" marker-end="url(#ea_solid_arrow)"/>
  {draw_activity_state(120, 775, 200, 40, ["Admin Pantau SLA Real-Time"])}

  <!-- Final Node di Swimlane Admin (Clearance aman di dalam batas barier) -->
  {draw_final_node(220, 845)}
  {draw_flow_arrow(220, 815, 220, 831)}

</svg>'''
    return svg

def get_activity_konfigurasi_smtp_svg():
    w = 1200
    h = 920
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "act", "Integrasi Gateway Notifikasi", "Activity Diagram: Konfigurasi Universal SMTP Gateway")}

  <!-- 3 Swimlanes -->
  {draw_swimlane(40, 50, 360, 840, "Admin / Helpdesk Lead")}
  {draw_swimlane(400, 50, 400, 840, "Modul Pengaturan (Vue 3 Client)")}
  {draw_swimlane(800, 50, 360, 840, "Nodemailer Service &amp; Server SMTP")}

  <!-- 1. Admin Buka Setting SMTP -->
  {draw_initial_node(220, 110)}
  {draw_activity_state(120, 150, 200, 46, ["Buka Menu Pengaturan Sistem", "&amp; Tab Universal SMTP"])}
  {draw_flow_arrow(220, 121, 220, 150)}

  <!-- 2. Input Kredensial SMTP -->
  {draw_activity_state(120, 230, 200, 52, ["Input SMTP Host, Port (587/465),", "Protokol TLS, Email Pengirim,", "&amp; Password Kredensial App"])}
  {draw_flow_arrow(220, 196, 220, 230)}

  <!-- 3. Klik Uji Koneksi -->
  {draw_activity_state(120, 315, 200, 46, ["Klik Tombol 'Test Koneksi SMTP'", "(Validasi Pra-Simpan)"])}
  {draw_flow_arrow(220, 282, 220, 315)}

  <!-- 4. Frontend Kirim POST Test -->
  {draw_poly_flow([(220, 361), (220, 395), (600, 395), (600, 420)])}
  {draw_activity_state(500, 420, 200, 46, ["Kirim POST /api/settings/smtp/test", "dengan Parameter Kredensial"])}

  <!-- 5. Nodemailer Handshake -->
  {draw_poly_flow([(600, 466), (600, 500), (980, 500), (980, 525)])}
  {draw_activity_state(880, 525, 200, 52, ["Inisialisasi Transporter Nodemailer", "&amp; Lakukan Handshake TLS:", "transporter.verify()"])}

  <!-- Decision: Handshake Sukses? -->
  {draw_decision(980, 615, "Tersambung?")}
  {draw_flow_arrow(980, 577, 980, 597)}

  <!-- Jika Gagal -> Tampilkan Error -->
  {draw_poly_flow([(958, 615), (600, 615), (600, 575)], guard="Tidak")}
  {draw_activity_state(500, 530, 200, 46, ["Tampilkan Pesan Gagal:", "Kredensial / Port Salah"])}

  <!-- Jika Sukses -> Tampilkan Status Verified -->
  {draw_poly_flow([(980, 633), (980, 680), (600, 680), (600, 705)], guard="Ya")}
  {draw_activity_state(500, 705, 200, 46, ["Tampilkan Status 'Verified'", "&amp; Aktifkan Tombol Simpan"])}

  <!-- Admin Klik Simpan -->
  {draw_poly_flow([(500, 728), (220, 728), (220, 755)])}
  {draw_activity_state(120, 755, 200, 46, ["Klik 'Simpan Konfigurasi'", "Gateway Siap Digunakan"])}
  {draw_final_node(220, 840)}
  {draw_flow_arrow(220, 801, 220, 826)}

</svg>'''
    return svg

def get_activity_export_laporan_svg():
    w = 1200
    h = 920
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "act", "Pelaporan Eksekutif SLA", "Activity Diagram: Export Laporan Eksekutif SLA &amp; Audit Trail")}

  <!-- 3 Swimlanes -->
  {draw_swimlane(40, 50, 360, 840, "Admin / Helpdesk Lead")}
  {draw_swimlane(400, 50, 400, 840, "Modul Laporan (Vue 3 Client)")}
  {draw_swimlane(800, 50, 360, 840, "Reporting Engine &amp; DB (MySQL)")}

  <!-- 1. Admin Buka Menu Laporan -->
  {draw_initial_node(220, 110)}
  {draw_activity_state(120, 150, 200, 46, ["Buka Menu Laporan Eksekutif", "&amp; Audit Trail Sistem"])}
  {draw_flow_arrow(220, 121, 220, 150)}

  <!-- 2. Pilih Filter & Format -->
  {draw_activity_state(120, 230, 200, 52, ["Pilih Rentang Tanggal, Pelanggan,", "Status SLA &amp; Format Berkas", "(Excel XLSX atau CSV)"])}
  {draw_flow_arrow(220, 196, 220, 230)}

  <!-- 3. Klik Generate & Export -->
  {draw_activity_state(120, 315, 200, 46, ["Klik Tombol 'Export Laporan'", "Request Unduh Dokumen"])}
  {draw_flow_arrow(220, 282, 220, 315)}

  <!-- 4. Frontend Kirim GET Request -->
  {draw_poly_flow([(220, 361), (220, 395), (600, 395), (600, 420)])}
  {draw_activity_state(500, 420, 200, 46, ["Kirim Permintaan Download:", "GET /api/reports/tickets/export"])}

  <!-- 5. Engine Query Data -->
  {draw_poly_flow([(600, 466), (600, 500), (980, 500), (980, 525)])}
  {draw_activity_state(880, 525, 200, 52, ["Query Database Relasional:", "SELECT Tiket, Durasi SLA,", "Milestones, &amp; Log Perubahan"])}

  <!-- 6. Generate Spreadsheet Buffer -->
  {draw_activity_state(880, 615, 200, 52, ["Bangun Spreadsheet (Excel Buffer):", "Header, Format Kolom, Rekap Metrik,", "&amp; Catat Log di audit_logs"])}
  {draw_flow_arrow(980, 577, 980, 615)}

  <!-- 7. Stream File ke Browser -->
  {draw_poly_flow([(880, 641), (600, 641), (600, 690)])}
  {draw_activity_state(500, 690, 200, 46, ["Stream File Binary dengan Header", "Content-Disposition: attachment"])}

  <!-- 8. Browser Unduh File -->
  {draw_poly_flow([(500, 713), (220, 713), (220, 755)])}
  {draw_activity_state(120, 755, 200, 46, ["File Laporan Terunduh Otomatis,", "Siap Dipakai Evaluasi Manajemen"])}
  {draw_final_node(220, 840)}
  {draw_flow_arrow(220, 801, 220, 826)}

</svg>'''
    return svg


# ==============================================================================
# 4. SEQUENCE DIAGRAMS (5 SCENARIOS)
# ==============================================================================

def get_sequence_login_svg():
    w = 1420
    h = 820
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "seq", "Autentikasi &amp; Keamanan", "Sequence Diagram: Login &amp; Verifikasi JWT Role")}

  <!-- 5 Lifelines -->
  {draw_seq_lifeline(120, "Pengguna", box_w=140)}
  {draw_seq_lifeline(410, ":LoginView (Vue 3)", box_w=170)}
  {draw_seq_lifeline(710, ":AuthController", box_w=170)}
  {draw_seq_lifeline(1010, ":AuthService", box_w=160)}
  {draw_seq_lifeline(1300, ":Database (MySQL)", box_w=170)}

  <!-- Activation Bars -->
  {draw_seq_activation(120, 130, 590)}
  {draw_seq_activation(410, 140, 560)}
  {draw_seq_activation(710, 210, 440)}
  {draw_seq_activation(1010, 270, 330)}
  {draw_seq_activation(1300, 330, 80)}

  <!-- Messages -->
  {draw_seq_msg(125, 405, 150, "1: Input email &amp; password")}
  {draw_seq_self_call(415, 170, "2: validateForm()")}
  {draw_seq_msg(415, 705, 220, "3: POST /api/auth/login { email, password }")}
  {draw_seq_msg(715, 1005, 280, "4: authenticate(email, password)")}
  {draw_seq_msg(1015, 1295, 340, "5: findUnique({ where: { email } })")}
  {draw_seq_msg(1295, 1015, 400, "6: Return userRecord (hash, role)", is_return=True)}
  {draw_seq_self_call(1015, 430, "7: bcrypt.compare(password, hash)")}
  {draw_seq_self_call(1015, 480, "8: jwt.sign({ id, role })")}
  {draw_seq_msg(1005, 715, 540, "9: Return { token, user }", is_return=True)}
  {draw_seq_msg(705, 415, 600, "10: HTTP 200 OK { token, role }", is_return=True)}
  {draw_seq_self_call(415, 630, "11: setAuthToken() &amp; router.push()")}
  {draw_seq_msg(405, 125, 690, "12: Tampilkan Dashboard Sesuai Role", is_return=True)}

</svg>'''
    return svg

def get_sequence_penanganan_tiket_svg():
    w = 1720
    h = 1040
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "seq", "Operasional Helpdesk", "Sequence Diagram: Penanganan Tiket, Milestone, &amp; SLA Pause/Resume")}

  <!-- 6 Lifelines -->
  {draw_seq_lifeline(110, "IT Engineer", box_w=130, y_bottom=970)}
  {draw_seq_lifeline(400, ":TicketDetailView (Vue)", box_w=190, y_bottom=970)}
  {draw_seq_lifeline(760, ":TicketController", box_w=180, y_bottom=970)}
  {draw_seq_lifeline(1060, ":SlaService", box_w=160, y_bottom=970)}
  {draw_seq_lifeline(1330, ":MailService", box_w=160, y_bottom=970)}
  {draw_seq_lifeline(1610, ":Database (MySQL)", box_w=170, y_bottom=970)}

  <!-- Activation Bars -->
  {draw_seq_activation(110, 130, 800)}
  {draw_seq_activation(400, 135, 790)}
  {draw_seq_activation(760, 170, 100)}
  {draw_seq_activation(760, 335, 560)}
  {draw_seq_activation(1060, 595, 35)}
  {draw_seq_activation(1330, 835, 40)}
  {draw_seq_activation(1610, 200, 40)}
  {draw_seq_activation(1610, 360, 380)}

  <!-- Messages -->
  <!-- 1. Buka Halaman Tiket & Fetch Data -->
  {draw_seq_msg(115, 395, 140, "1: Buka Halaman Detail Tiket")}
  {draw_seq_msg(405, 755, 175, "2: GET /api/tickets/:id")}
  {draw_seq_msg(765, 1605, 205, "3: SELECT * FROM tickets WHERE id = :id")}
  {draw_seq_msg(1605, 765, 235, "4: Data Tiket, Relasi Klien, &amp; Riwayat Milestone", is_return=True)}
  {draw_seq_msg(755, 405, 265, "5: HTTP 200 OK\\n(Detail Tiket &amp; SLA)", is_return=True)}

  <!-- 2. Mulai Penanganan -->
  {draw_seq_msg(115, 395, 305, "6: Klik 'Mulai Penanganan'")}
  {draw_seq_msg(405, 755, 340, "7: PUT /api/tickets/:id/status\\n{ status: 'IN_PROGRESS' }")}
  {draw_seq_msg(765, 1605, 365, "8: UPDATE tickets SET status='IN_PROGRESS', respondedAt=NOW()")}

  <!-- 3. Update Milestone -->
  {draw_seq_msg(115, 395, 410, "9: Input Milestone\\n&amp; Upload Foto Bukti")}
  {draw_seq_self_call(405, 425, "compressImageFile(file)")}
  {draw_seq_msg(405, 755, 470, "10: POST /api/tickets/:id/milestones\\n(FormData Bukti)")}
  {draw_seq_msg(765, 1605, 495, "11: INSERT INTO ticket_milestones (progress, notes, proofFile)")}

  <!-- 4. Pause SLA -->
  {draw_seq_msg(115, 395, 545, "12: Klik 'Pause SLA'\\n(Pilih Alasan Hold)")}
  {draw_seq_msg(405, 755, 575, "13: POST /api/tickets/:id/pause-sla\\n{ pauseReason }")}
  {draw_seq_msg(765, 1055, 600, "14: executePauseSla(ticketId, reason)")}
  {draw_seq_msg(1065, 1605, 625, "15: UPDATE tickets SET isPaused=TRUE, pausedAt=NOW()")}

  <!-- 5. Resume SLA -->
  {draw_seq_msg(115, 395, 675, "16: Klik 'Resume SLA'\\n(Kendala Selesai)")}
  {draw_seq_msg(405, 755, 705, "17: POST /api/tickets/:id/resume-sla")}
  {draw_seq_msg(765, 1605, 730, "18: UPDATE tickets SET isPaused=FALSE, totalPausedDurationSec += diff")}

  <!-- 6. Resolusi & Submit RCA -->
  {draw_seq_msg(115, 395, 780, "19: Submit RCA\\n&amp; Solusi Permanen")}
  {draw_seq_msg(405, 755, 810, "20: PUT /api/tickets/:id/resolve\\n{ rootCause, solution }")}
  {draw_seq_msg(765, 1325, 840, "21: [Opsional] sendTicketResolvedNotification(customerEmail)")}
  {draw_seq_msg(755, 405, 890, "22: HTTP 200 OK\\n(Status: RESOLVED)", is_return=True)}
  {draw_seq_msg(395, 115, 920, "23: Tampilkan Status RESOLVED\\n&amp; Tiket Selesai", is_return=True)}

</svg>'''
    return svg

def get_sequence_monitoring_customer_svg():
    w = 1420
    h = 820
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "seq", "Self-Service Customer", "Sequence Diagram: Monitoring Tiket via Token Magic Link")}

  <!-- 5 Lifelines -->
  {draw_seq_lifeline(120, "Customer / Klien", box_w=140)}
  {draw_seq_lifeline(410, ":PublicTrackView (Vue)", box_w=180)}
  {draw_seq_lifeline(710, ":PublicApiController", box_w=170)}
  {draw_seq_lifeline(1010, ":TicketService", box_w=150)}
  {draw_seq_lifeline(1300, ":Database (MySQL)", box_w=170)}

  <!-- Activation Bars -->
  {draw_seq_activation(120, 130, 580)}
  {draw_seq_activation(410, 140, 560)}
  {draw_seq_activation(710, 210, 430)}
  {draw_seq_activation(1010, 270, 320)}
  {draw_seq_activation(1300, 330, 140)}

  <!-- Messages -->
  {draw_seq_msg(125, 405, 150, "1: Klik Magic Link (/track/:token)")}
  {draw_seq_self_call(415, 170, "parseRouteParams(token)")}
  {draw_seq_msg(415, 705, 220, "3: GET /api/tickets/track/:token")}
  {draw_seq_msg(715, 1005, 280, "4: getTicketByTrackingToken(token)")}
  {draw_seq_msg(1015, 1295, 340, "5: findUnique({ trackingToken })\\ninclude: milestones")}
  {draw_seq_msg(1295, 1015, 410, "6: Return ticketRecord\\n&amp; milestones", is_return=True)}
  {draw_seq_self_call(1015, 440, "sanitizePublicPayload()")}
  {draw_seq_msg(1005, 715, 500, "8: Return sanitizedTicket", is_return=True)}
  {draw_seq_msg(705, 415, 560, "9: HTTP 200 OK\\n{ ticket, milestones, countdown }", is_return=True)}
  {draw_seq_self_call(415, 600, "startRealtimeCountdownTimer()")}
  {draw_seq_msg(405, 125, 670, "11: Tampilkan Progress Bar\\n&amp; Status Terkini", is_return=True)}

</svg>'''
    return svg

def get_sequence_knowledge_base_svg():
    w = 1420
    h = 820
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "seq", "Knowledge Base SOP", "Sequence Diagram: Publikasi SOP &amp; Upload Lampiran Runbook")}

  <!-- 5 Lifelines -->
  {draw_seq_lifeline(120, "IT Engineer", box_w=130)}
  {draw_seq_lifeline(410, ":KnowledgeBaseView", box_w=180)}
  {draw_seq_lifeline(710, ":KbController", box_w=160)}
  {draw_seq_lifeline(1010, ":MulterUploadService", box_w=180)}
  {draw_seq_lifeline(1300, ":Database (MySQL)", box_w=170)}

  <!-- Activation Bars -->
  {draw_seq_activation(120, 130, 580)}
  {draw_seq_activation(410, 140, 560)}
  {draw_seq_activation(710, 210, 430)}
  {draw_seq_activation(1010, 280, 140)}
  {draw_seq_activation(1300, 460, 120)}

  <!-- Messages -->
  {draw_seq_msg(125, 405, 150, "1: Isi Judul, Kategori,\\n&amp; Pilih File SOP")}
  {draw_seq_self_call(415, 170, "validateFileFormatAndSize(file)")}
  {draw_seq_msg(415, 705, 220, "3: POST /api/knowledge-base (FormData)")}
  {draw_seq_msg(715, 1005, 280, "4: upload.single('document')")}
  {draw_seq_self_call(1015, 310, "fs.writeFile('./uploads/kb/...')")}
  {draw_seq_msg(1005, 715, 370, "6: Return { filename, size, path }", is_return=True)}
  {draw_seq_self_call(715, 410, "generateKbCode() ('KB-1025')")}
  {draw_seq_msg(715, 1295, 470, "8: INSERT INTO knowledge_base (kbCode, title, pdfUrl)")}
  {draw_seq_msg(1295, 715, 530, "9: Record SOP Baru Berhasil Disimpan", is_return=True)}
  {draw_seq_msg(705, 415, 590, "10: HTTP 201 Created { kbArticle }", is_return=True)}
  {draw_seq_msg(405, 125, 670, "11: Toast 'SOP Diterbitkan'\\n&amp; Refresh List", is_return=True)}

</svg>'''
    return svg

def get_sequence_customer_sla_svg():
    w = 1420
    h = 820
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "seq", "Manajemen Kontrak SLA", "Sequence Diagram: Registrasi Customer &amp; Binding SLA Tier")}

  <!-- 5 Lifelines -->
  {draw_seq_lifeline(120, "Admin Helpdesk", box_w=140)}
  {draw_seq_lifeline(410, ":CustomerView (Vue)", box_w=170)}
  {draw_seq_lifeline(710, ":CustomerController", box_w=170)}
  {draw_seq_lifeline(1010, ":SlaCalculationEngine", box_w=180)}
  {draw_seq_lifeline(1300, ":Database (MySQL)", box_w=170)}

  <!-- Activation Bars -->
  {draw_seq_activation(120, 130, 570)}
  {draw_seq_activation(410, 140, 550)}
  {draw_seq_activation(710, 210, 420)}
  {draw_seq_activation(1010, 270, 310)}
  {draw_seq_activation(1300, 330, 150)}

  <!-- Messages -->
  {draw_seq_msg(125, 405, 150, "1: Isi Data Pelanggan\\n&amp; Pilih SLA Tier")}
  {draw_seq_msg(125, 405, 185, "2: Tambah Data PIC Kontak Pelanggan")}
  {draw_seq_msg(415, 705, 220, "3: POST /api/customers\\n(Payload Customer &amp; PIC)")}
  {draw_seq_msg(715, 1005, 280, "4: validateSlaTierPolicy(slaTier)")}
  {draw_seq_msg(1015, 1295, 340, "5: findUnique({\\nwhere: { tierName: slaTier } })")}
  {draw_seq_msg(1015, 1295, 400, "6: createCustomerWithPics(payload)")}
  {draw_seq_msg(1295, 1015, 450, "7: Customer &amp; PIC Terdaftar", is_return=True)}
  {draw_seq_msg(1005, 715, 510, "8: Return newCustomerRecord", is_return=True)}
  {draw_seq_msg(705, 415, 570, "9: HTTP 201 Created { customer }", is_return=True)}
  {draw_seq_msg(405, 125, 660, "10: Tampilkan Profil Customer\\n&amp; Matrix SLA Aktif", is_return=True)}

</svg>'''
    return svg

def get_sequence_kelola_pengguna_svg():
    w = 1420
    h = 820
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "seq", "Manajemen Akun &amp; Hak Akses", "Sequence Diagram: Kelola Pengguna &amp; Hak Akses (RBAC)")}

  <!-- 5 Lifelines -->
  {draw_seq_lifeline(120, "Admin Helpdesk", box_w=140)}
  {draw_seq_lifeline(410, ":UserManageView (Vue)", box_w=180)}
  {draw_seq_lifeline(710, ":UserController", box_w=160)}
  {draw_seq_lifeline(1010, ":BcryptAuthService", box_w=170)}
  {draw_seq_lifeline(1300, ":Database (MySQL)", box_w=170)}

  <!-- Activation Bars -->
  {draw_seq_activation(120, 130, 570)}
  {draw_seq_activation(410, 140, 550)}
  {draw_seq_activation(710, 210, 430)}
  {draw_seq_activation(1010, 370, 90)}
  {draw_seq_activation(1300, 260, 290)}

  <!-- Messages -->
  {draw_seq_msg(125, 405, 150, "1: Isi Form Pengguna\\n&amp; Role (ADMIN/ENGINEER)")}
  {draw_seq_self_call(415, 170, "validateUserInput(email, role)")}
  {draw_seq_msg(415, 705, 220, "3: POST /api/users (Payload User)")}
  {draw_seq_msg(715, 1295, 270, "4: findUnique({ where: { email } })")}
  {draw_seq_msg(1295, 715, 320, "5: Return null (Email Belum Terdaftar)", is_return=True)}
  {draw_seq_msg(715, 1005, 375, "6: hashPassword(rawPassword, salt=10)")}
  {draw_seq_msg(1005, 715, 425, "7: Return hashedPassword ($2a$10$...)", is_return=True)}
  {draw_seq_msg(715, 1295, 480, "8: INSERT INTO users (name, email, role, password)")}
  {draw_seq_msg(1295, 715, 535, "9: Return userRecord (Sanitized)", is_return=True)}
  {draw_seq_msg(705, 415, 595, "10: HTTP 201 Created\\n{ success: true, user }", is_return=True)}
  {draw_seq_msg(405, 125, 655, "11: Toast Sukses &amp; Refresh\\nTabel Pengguna", is_return=True)}

</svg>'''
    return svg

def get_sequence_dashboard_sla_svg():
    w = 1500
    h = 820
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "seq", "Monitoring Layanan 24x7", "Sequence Diagram: Monitoring Dashboard SLA &amp; Real-time Countdown")}

  <!-- 5 Lifelines -->
  {draw_seq_lifeline(120, "Admin Helpdesk", box_w=140)}
  {draw_seq_lifeline(430, ":DashboardView (Vue)", box_w=180)}
  {draw_seq_lifeline(760, ":DashboardController", box_w=180)}
  {draw_seq_lifeline(1090, ":SlaCalculationEngine", box_w=180)}
  {draw_seq_lifeline(1390, ":Database (MySQL)", box_w=170)}

  <!-- Activation Bars -->
  {draw_seq_activation(120, 130, 550)}
  {draw_seq_activation(430, 140, 530)}
  {draw_seq_activation(760, 190, 370)}
  {draw_seq_activation(1090, 240, 260)}
  {draw_seq_activation(1390, 300, 85)}

  <!-- Messages -->
  {draw_seq_msg(125, 425, 150, "1: Buka Dashboard Helpdesk SLA")}
  {draw_seq_msg(435, 755, 200, "2: GET /api/dashboard/sla-metrics\\n(Header: Bearer JWT)")}
  {draw_seq_msg(765, 1085, 250, "3: calculateSummaryMetrics()")}
  {draw_seq_msg(1095, 1385, 310, "4: SELECT * FROM tickets\\nWHERE status != 'CLOSED'")}
  {draw_seq_msg(1385, 1095, 370, "5: Return activeTickets list\\n&amp; customer contracts", is_return=True)}
  {draw_seq_self_call(1095, 410, "computeRemainingSlaAndCompliance()")}
  {draw_seq_msg(1085, 765, 480, "7: Return Metrics (open, inProgress,\\nbreached, compliance)", is_return=True)}
  {draw_seq_msg(755, 435, 535, "8: HTTP 200 OK\\n(SLA Summary Metrics JSON)", is_return=True)}
  {draw_seq_self_call(435, 575, "renderChartsAndCountdownTimers()")}
  {draw_seq_msg(425, 125, 650, "10: Tampilkan Dashboard Visual\\n(Badge Urgent &lt;1 Jam)", is_return=True)}

</svg>'''
    return svg

def get_sequence_konfigurasi_smtp_svg():
    w = 1420
    h = 820
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "seq", "Integrasi Gateway Notifikasi", "Sequence Diagram: Konfigurasi Universal SMTP Gateway")}

  <!-- 5 Lifelines -->
  {draw_seq_lifeline(120, "Admin Helpdesk", box_w=140)}
  {draw_seq_lifeline(410, ":SettingsView (Vue)", box_w=170)}
  {draw_seq_lifeline(710, ":SettingsController", box_w=170)}
  {draw_seq_lifeline(1010, ":NodemailerService", box_w=170)}
  {draw_seq_lifeline(1300, ":UniversalSmtpServer", box_w=180)}

  <!-- Activation Bars -->
  {draw_seq_activation(120, 130, 560)}
  {draw_seq_activation(410, 140, 540)}
  {draw_seq_activation(710, 210, 420)}
  {draw_seq_activation(1010, 270, 180)}
  {draw_seq_activation(1300, 330, 80)}

  <!-- Messages -->
  {draw_seq_msg(125, 405, 150, "1: Input Host, Port, User,\\n&amp; App Password")}
  {draw_seq_msg(125, 405, 185, "2: Klik 'Test Koneksi SMTP'")}
  {draw_seq_msg(415, 705, 220, "3: POST /api/settings/smtp/test\\n(Kredensial)")}
  {draw_seq_msg(715, 1005, 270, "4: verifyConnection(smtpConfig)")}
  {draw_seq_msg(1015, 1295, 330, "5: TCP Handshake &amp; AUTH LOGIN\\n(Port 587 TLS)")}
  {draw_seq_msg(1295, 1015, 380, "6: 250 OK / 235 Authentication Successful", is_return=True)}
  {draw_seq_msg(1005, 715, 420, "7: Return { verified: true,\\nserver: 'Ready' }", is_return=True)}
  {draw_seq_msg(705, 415, 460, "8: HTTP 200 OK (Indikator Koneksi Hijau)", is_return=True)}
  {draw_seq_msg(125, 405, 510, "9: Klik 'Simpan Konfigurasi'")}
  {draw_seq_msg(415, 705, 550, "10: PUT /api/settings/smtp (Save Settings)")}
  {draw_seq_msg(705, 415, 600, "11: HTTP 200 OK (Konfigurasi Disimpan)", is_return=True)}
  {draw_seq_msg(405, 125, 650, "12: Tampilkan Toast 'Gateway SMTP Aktif'", is_return=True)}

</svg>'''
    return svg

def get_sequence_export_laporan_svg():
    w = 1420
    h = 820
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "seq", "Pelaporan Eksekutif SLA", "Sequence Diagram: Export Laporan Eksekutif SLA &amp; Audit Trail")}

  <!-- 5 Lifelines -->
  {draw_seq_lifeline(120, "Admin Helpdesk", box_w=140)}
  {draw_seq_lifeline(410, ":ReportsView (Vue)", box_w=170)}
  {draw_seq_lifeline(710, ":ReportController", box_w=170)}
  {draw_seq_lifeline(1010, ":ExcelExportEngine", box_w=170)}
  {draw_seq_lifeline(1300, ":Database (MySQL)", box_w=170)}

  <!-- Activation Bars -->
  {draw_seq_activation(120, 130, 560)}
  {draw_seq_activation(410, 140, 540)}
  {draw_seq_activation(710, 210, 420)}
  {draw_seq_activation(1010, 380, 140)}
  {draw_seq_activation(1300, 270, 150)}

  <!-- Messages -->
  {draw_seq_msg(125, 405, 150, "1: Pilih Rentang Tanggal, Filter\\nPelanggan &amp; Format XLSX")}
  {draw_seq_msg(125, 405, 185, "2: Klik 'Export Laporan SLA'")}
  {draw_seq_msg(415, 705, 220, "3: GET /api/reports/tickets/export\\n?format=xlsx")}
  {draw_seq_msg(715, 1295, 270, "4: SELECT tickets, customers, milestones")}
  {draw_seq_msg(1295, 715, 330, "5: Return recordset riwayat tiket &amp; metrik durasi SLA", is_return=True)}
  {draw_seq_msg(715, 1005, 385, "6: generateWorkbook(dataset,\\nsummarySlaMetrics)")}
  {draw_seq_msg(1005, 715, 445, "7: Return binaryBuffer (.xlsx workbook)", is_return=True)}
  {draw_seq_msg(715, 1295, 500, "8: INSERT INTO audit_logs (action='EXPORT_SLA_REPORT')")}
  {draw_seq_msg(705, 415, 560, "9: Stream binary\\n(Content-Disposition: attachment)", is_return=True)}
  {draw_seq_msg(405, 125, 630, "10: Berkas Laporan Eksekutif\\nTerunduh ke Komputer Klien", is_return=True)}

</svg>'''
    return svg


def get_class_diagram_svg():
    w = 1860
    h = 1200

    def build_box(x, y, title, stereotype, attributes, methods, w=245):
        attr_h = len(attributes) * 16 + (12 if attributes else 0)
        meth_h = len(methods) * 16 + (12 if methods else 0)
        h_box = 42 + attr_h + meth_h
        
        attr_elements = [
            f'<text x="{x + 8}" y="{y + 40 + i*16}" font-family="\'Segoe UI\', Arial" font-size="8pt" fill="#0F172A">{a}</text>'
            for i, a in enumerate(attributes)
        ]
        attr_svg = "".join(attr_elements)
        
        sep_y = y + 40 + len(attributes) * 16 + 4
        sep_line = f'<line x1="{x}" y1="{sep_y}" x2="{x + w}" y2="{sep_y}" stroke="#1E3A5F" stroke-width="1.2"/>'
        
        meth_start_y = sep_y + 16
        meth_elements = [
            f'<text x="{x + 8}" y="{meth_start_y + i*16}" font-family="\'Segoe UI\', Arial" font-size="8pt" fill="#0F172A">{m}</text>'
            for i, m in enumerate(methods)
        ]
        meth_svg = "".join(meth_elements)
            
        svg_code = f'''
  <g id="class_{title}">
    <rect x="{x}" y="{y}" width="{w}" height="{h_box}" fill="#F1F6FC" stroke="#1E3A5F" stroke-width="1.6"/>
    <rect x="{x}" y="{y}" width="{w}" height="28" fill="#E4EEF9" stroke="#1E3A5F" stroke-width="1.6"/>
    <text x="{x + w/2}" y="{y + 12}" font-family="'Segoe UI', Arial" font-size="7.5pt" font-style="italic" fill="#475569" text-anchor="middle">&lt;&lt;{stereotype}&gt;&gt;</text>
    <text x="{x + w/2}" y="{y + 24}" font-family="'Segoe UI', Arial" font-size="9pt" font-weight="bold" fill="#0F172A" text-anchor="middle">{title}</text>
    {attr_svg}
    {sep_line}
    {meth_svg}
  </g>'''
        geom = {
            "x": x, "y": y, "w": w, "h": h_box,
            "top": y, "bottom": y + h_box,
            "left": x, "right": x + w,
            "cx": x + w / 2, "cy": y + h_box / 2
        }
        return svg_code, geom

    boxes = {}
    box_svgs = []

    # ================= TIER 1: CONTROLLERS (Y = 70) =================
    s, g = build_box(50, 70, "AuthController", "controller",
                     ["-authService: AuthService"],
                     ["+login(req, res): Promise", "+me(req, res): Promise"], w=240)
    boxes["AuthController"] = g; box_svgs.append(s)

    s, g = build_box(345, 70, "CustomerController", "controller",
                     ["-customerService: CustomerService"],
                     ["+getCustomers(req, res): Promise", "+createCustomer(req, res): Promise", "+addPic(req, res): Promise"], w=245)
    boxes["CustomerController"] = g; box_svgs.append(s)

    s, g = build_box(650, 70, "TicketController", "controller",
                     ["-ticketService: TicketService"],
                     ["+createTicket(req, res): Promise", "+getTickets(req, res): Promise", "+addMilestone(req, res): Promise", "+pauseSla(req, res): Promise", "+resumeSla(req, res): Promise", "+resolveTicket(req, res): Promise"], w=270)
    boxes["TicketController"] = g; box_svgs.append(s)

    s, g = build_box(975, 70, "PublicTrackController", "controller",
                     ["-ticketService: TicketService"],
                     ["+trackByToken(req, res): Promise", "+confirmResolved(req, res): Promise"], w=240)
    boxes["PublicTrackController"] = g; box_svgs.append(s)

    s, g = build_box(1270, 70, "KnowledgeBaseController", "controller",
                     ["-kbService: KnowledgeBaseService"],
                     ["+getArticles(req, res): Promise", "+createArticle(req, res): Promise", "+downloadDocument(req, res): Promise"], w=245)
    boxes["KnowledgeBaseController"] = g; box_svgs.append(s)

    s, g = build_box(1570, 70, "MailController", "controller",
                     ["-mailService: MailService"],
                     ["+getSmtpConfig(req, res): Promise", "+updateSmtpConfig(req, res): Promise", "+testSmtpConnection(req, res): Promise"], w=240)
    boxes["MailController"] = g; box_svgs.append(s)

    # ================= TIER 2: SERVICES (Y = 330) =================
    s, g = build_box(50, 330, "AuthService", "service",
                     ["-jwtSecret: String", "-saltRounds: Int = 10"],
                     ["+authenticate(email, pass): Object", "+generateToken(user): String", "+verifyToken(token): Object"], w=240)
    boxes["AuthService"] = g; box_svgs.append(s)

    s, g = build_box(345, 330, "CustomerService", "service",
                     ["-slaEngine: SlaCalculationEngine"],
                     ["+registerCustomer(data): Customer", "+addContactPic(picData): PIC", "+listCustomers(): Array"], w=245)
    boxes["CustomerService"] = g; box_svgs.append(s)

    s, g = build_box(650, 330, "TicketService", "service",
                     ["-slaService: SlaService", "-mailService: MailService"],
                     ["+create(data): Ticket", "+updateStatus(id, st): Ticket", "+addMilestone(id, data): Milestone", "+resolve(id, rca): Ticket"], w=270)
    boxes["TicketService"] = g; box_svgs.append(s)

    s, g = build_box(975, 330, "SlaService", "service",
                     [],
                     ["+calculateDeadlines(tier, sev): Object", "+pauseTimer(ticketId, reason): Object", "+resumeTimer(ticketId): Object", "+checkBreach(): void"], w=240)
    boxes["SlaService"] = g; box_svgs.append(s)

    s, g = build_box(1270, 330, "KnowledgeBaseService", "service",
                     ["-storagePath: String = './uploads/kb'"],
                     ["+list(query): Array", "+create(article, file): KB", "+incrementViews(id): void"], w=245)
    boxes["KnowledgeBaseService"] = g; box_svgs.append(s)

    s, g = build_box(1570, 330, "MailService", "service",
                     ["-transporter: NodemailerTransporter", "-allowedKeys: Array"],
                     ["+sendTicketCreatedMail(): Promise", "+sendAssignedMail(t, eng): Promise", "+sendResolvedMail(): Promise", "+testConnection(): Promise"], w=240)
    boxes["MailService"] = g; box_svgs.append(s)

    # ================= TIER 3: ENTITIES (Y = 570) =================
    s, g = build_box(50, 570, "User", "entity",
                     ["-id: Int", "-name: String", "-email: String", "-role: String", "-password: String", "-isActive: Boolean"],
                     ["+validatePassword(pass): Boolean", "+isAdmin(): Boolean"], w=240)
    boxes["User"] = g; box_svgs.append(s)

    s, g = build_box(345, 570, "Customer", "entity",
                     ["-id: Int", "-name: String", "-industry: String", "-slaTier: String", "-address: String", "-isActive: Boolean"],
                     ["+isPlatinumSla(): Boolean", "+getActivePics(): Array"], w=245)
    boxes["Customer"] = g; box_svgs.append(s)

    s, g = build_box(345, 850, "CustomerPic", "entity",
                     ["-id: Int", "-customerId: Int", "-name: String", "-phone: String", "-email: String"],
                     ["+getContactInfo(): String"], w=245)
    boxes["CustomerPic"] = g; box_svgs.append(s)

    s, g = build_box(650, 570, "Ticket", "entity",
                     ["-id: Int", "-ticketNumber: String", "-customerId: Int", "-severity: String", "-status: String", "-trackingToken: String", "-assignedToId: Int", "-responseDeadline: DateTime", "-resolutionDeadline: DateTime", "-isPaused: Boolean"],
                     ["+calculateRemainingSla(): Object", "+isBreached(): Boolean"], w=270)
    boxes["Ticket"] = g; box_svgs.append(s)

    s, g = build_box(650, 900, "AuditLog", "entity",
                     ["-id: Int", "-userName: String", "-action: String", "-entityType: String", "-entityId: String", "-timestampUtc: DateTime"],
                     ["+formatLog(): String"], w=270)
    boxes["AuditLog"] = g; box_svgs.append(s)

    s, g = build_box(975, 570, "TicketMilestone", "entity",
                     ["-id: Int", "-ticketId: Int", "-stepName: String", "-status: String", "-progressPercent: Int", "-proofFile: String"],
                     ["+getProofUrl(): String"], w=240)
    boxes["TicketMilestone"] = g; box_svgs.append(s)

    s, g = build_box(975, 810, "SlaPolicy", "entity",
                     ["-id: Int", "-tierName: String", "-operatingHours: String", "-p1ResponseHours: Float", "-p1ResolutionHours: Float", "-isActive: Boolean"],
                     ["+getResponseTime(sev): Float", "+getResolutionTime(sev): Float"], w=240)
    boxes["SlaPolicy"] = g; box_svgs.append(s)

    s, g = build_box(1270, 570, "KnowledgeBase", "entity",
                     ["-id: Int", "-kbCode: String", "-title: String", "-category: String", "-author: String", "-pdfAttachmentUrl: String"],
                     ["+hasAttachment(): Boolean"], w=245)
    boxes["KnowledgeBase"] = g; box_svgs.append(s)

    all_boxes_svg = "".join(box_svgs)

    # ================= ARCHITECTURAL LAYER BOUNDARIES (ENTERPRISE ARCHITECT STYLE) =================
    layer_boundaries_svg = f'''
  <!-- 1. Controller Layer Boundary -->
  <g id="boundary_controller_layer">
    <rect x="25" y="44" width="1810" height="232" rx="4" fill="#F8FAFC" fill-opacity="0.3" stroke="#94A3B8" stroke-width="1.2" stroke-dasharray="6,4"/>
    <rect x="25" y="44" width="330" height="20" rx="2" fill="#E2E8F0" stroke="#94A3B8" stroke-width="1.0"/>
    <text x="35" y="58" font-family="'Segoe UI', Arial, sans-serif" font-size="8pt" font-weight="700" fill="#334155">&lt;&lt;subsystem&gt;&gt; Controller Layer (REST API &amp; HTTP Routing)</text>
  </g>

  <!-- 2. Service Layer Boundary -->
  <g id="boundary_service_layer">
    <rect x="25" y="296" width="1810" height="206" rx="4" fill="#F8FAFC" fill-opacity="0.3" stroke="#94A3B8" stroke-width="1.2" stroke-dasharray="6,4"/>
    <rect x="25" y="296" width="350" height="20" rx="2" fill="#E2E8F0" stroke="#94A3B8" stroke-width="1.0"/>
    <text x="35" y="310" font-family="'Segoe UI', Arial, sans-serif" font-size="8pt" font-weight="700" fill="#334155">&lt;&lt;subsystem&gt;&gt; Service Layer (Business Logic &amp; SLA Engine)</text>
  </g>

  <!-- 3. Entity Layer Boundary -->
  <g id="boundary_entity_layer">
    <rect x="25" y="528" width="1810" height="630" rx="4" fill="#F8FAFC" fill-opacity="0.3" stroke="#94A3B8" stroke-width="1.2" stroke-dasharray="6,4"/>
    <rect x="25" y="528" width="370" height="20" rx="2" fill="#E2E8F0" stroke="#94A3B8" stroke-width="1.0"/>
    <text x="35" y="542" font-family="'Segoe UI', Arial, sans-serif" font-size="8pt" font-weight="700" fill="#334155">&lt;&lt;subsystem&gt;&gt; Entity &amp; Domain Layer (Prisma ORM &amp; MySQL)</text>
  </g>
'''

    # ================= LINES AND CONNECTORS =================
    lines_svg = f'''
  <!-- ================= TIER 1 TO TIER 2 DEPENDENCIES ================= -->
  <!-- AuthController (bottom: {boxes["AuthController"]["bottom"]}) -> AuthService (top: {boxes["AuthService"]["top"]}) -->
  <path d="M 170 {boxes["AuthController"]["bottom"]} L 170 {boxes["AuthService"]["top"]}" fill="none" stroke="#1E3A5F" stroke-width="1.4" stroke-dasharray="5,3" marker-end="url(#arrow)"/>

  <!-- CustomerController (bottom: {boxes["CustomerController"]["bottom"]}) -> CustomerService (top: {boxes["CustomerService"]["top"]}) -->
  <path d="M 467 {boxes["CustomerController"]["bottom"]} L 467 {boxes["CustomerService"]["top"]}" fill="none" stroke="#1E3A5F" stroke-width="1.4" stroke-dasharray="5,3" marker-end="url(#arrow)"/>

  <!-- TicketController (bottom: {boxes["TicketController"]["bottom"]}) -> TicketService (top: {boxes["TicketService"]["top"]}) -->
  <path d="M 740 {boxes["TicketController"]["bottom"]} L 740 {boxes["TicketService"]["top"]}" fill="none" stroke="#1E3A5F" stroke-width="1.4" stroke-dasharray="5,3" marker-end="url(#arrow)"/>

  <!-- PublicTrackController (bottom: {boxes["PublicTrackController"]["bottom"]}) -> TicketService (top: {boxes["TicketService"]["top"]}) -->
  <path d="M 1030 {boxes["PublicTrackController"]["bottom"]} L 1030 295 L 860 295 L 860 {boxes["TicketService"]["top"]}" fill="none" stroke="#1E3A5F" stroke-width="1.4" stroke-dasharray="5,3" marker-end="url(#arrow)"/>

  <!-- KnowledgeBaseController (bottom: {boxes["KnowledgeBaseController"]["bottom"]}) -> KnowledgeBaseService (top: {boxes["KnowledgeBaseService"]["top"]}) -->
  <path d="M 1392 {boxes["KnowledgeBaseController"]["bottom"]} L 1392 {boxes["KnowledgeBaseService"]["top"]}" fill="none" stroke="#1E3A5F" stroke-width="1.4" stroke-dasharray="5,3" marker-end="url(#arrow)"/>

  <!-- MailController (bottom: {boxes["MailController"]["bottom"]}) -> MailService (top: {boxes["MailService"]["top"]}) -->
  <path d="M 1690 {boxes["MailController"]["bottom"]} L 1690 {boxes["MailService"]["top"]}" fill="none" stroke="#1E3A5F" stroke-width="1.4" stroke-dasharray="5,3" marker-end="url(#arrow)"/>

  <!-- ================= CROSS-SERVICE DEPENDENCIES ================= -->
  <!-- TicketService (right: {boxes["TicketService"]["right"]}) -> SlaService (left: {boxes["SlaService"]["left"]}) -->
  <path d="M {boxes["TicketService"]["right"]} 380 L {boxes["SlaService"]["left"]} 380" fill="none" stroke="#1E3A5F" stroke-width="1.4" stroke-dasharray="5,3" marker-end="url(#arrow)"/>

  <!-- TicketService -> MailService (Routed below Tier 2 in corridor y=515) -->
  <path d="M 880 {boxes["TicketService"]["bottom"]} L 880 515 L 1630 515 L 1630 {boxes["MailService"]["bottom"]}" fill="none" stroke="#1E3A5F" stroke-width="1.4" stroke-dasharray="5,3" marker-end="url(#arrow)"/>

  <!-- ================= TIER 2 TO TIER 3 DEPENDENCIES ================= -->
  <!-- AuthService (bottom: {boxes["AuthService"]["bottom"]}) -> User (top: {boxes["User"]["top"]}) -->
  <path d="M 170 {boxes["AuthService"]["bottom"]} L 170 {boxes["User"]["top"]}" fill="none" stroke="#1E3A5F" stroke-width="1.4" stroke-dasharray="5,3" marker-end="url(#arrow)"/>

  <!-- CustomerService (bottom: {boxes["CustomerService"]["bottom"]}) -> Customer (top: {boxes["Customer"]["top"]}) -->
  <path d="M 467 {boxes["CustomerService"]["bottom"]} L 467 {boxes["Customer"]["top"]}" fill="none" stroke="#1E3A5F" stroke-width="1.4" stroke-dasharray="5,3" marker-end="url(#arrow)"/>

  <!-- TicketService (bottom: {boxes["TicketService"]["bottom"]}) -> Ticket (top: {boxes["Ticket"]["top"]}) -->
  <path d="M 785 {boxes["TicketService"]["bottom"]} L 785 {boxes["Ticket"]["top"]}" fill="none" stroke="#1E3A5F" stroke-width="1.4" stroke-dasharray="5,3" marker-end="url(#arrow)"/>

  <!-- SlaService -> SlaPolicy (Routed cleanly around TicketMilestone via gutter x=1242 at corridor y=545 - NO OVERLAP with TicketService->MailService) -->
  <path d="M 1150 {boxes["SlaService"]["bottom"]} L 1150 545 L 1242 545 L 1242 880 L {boxes["SlaPolicy"]["right"]} 880" fill="none" stroke="#1E3A5F" stroke-width="1.4" stroke-dasharray="5,3" marker-end="url(#arrow)"/>

  <!-- KnowledgeBaseService (bottom: {boxes["KnowledgeBaseService"]["bottom"]}) -> KnowledgeBase (top: {boxes["KnowledgeBase"]["top"]}) -->
  <path d="M 1392 {boxes["KnowledgeBaseService"]["bottom"]} L 1392 {boxes["KnowledgeBase"]["top"]}" fill="none" stroke="#1E3A5F" stroke-width="1.4" stroke-dasharray="5,3" marker-end="url(#arrow)"/>

  <!-- ================= ENTITY RELATIONSHIPS (UML ASSOCIATIONS) ================= -->
  <!-- 1. Customer (right: {boxes["Customer"]["right"]}) 1 --- 0..* Ticket (left: {boxes["Ticket"]["left"]}) -->
  <line x1="{boxes["Customer"]["right"]}" y1="625" x2="{boxes["Ticket"]["left"]}" y2="625" stroke="#1E3A5F" stroke-width="1.8"/>
  <text x="{boxes["Customer"]["right"] + 8}" y="617" font-family="'Segoe UI', Arial" font-size="8.5pt" font-weight="bold" fill="#000">1</text>
  <text x="{boxes["Ticket"]["left"] - 22}" y="617" font-family="'Segoe UI', Arial" font-size="8.5pt" font-weight="bold" fill="#000">0..*</text>

  <!-- 2. Customer (bottom: {boxes["Customer"]["bottom"]}) 1 --- 1..* CustomerPic (top: {boxes["CustomerPic"]["top"]}) -->
  <line x1="420" y1="{boxes["Customer"]["bottom"]}" x2="420" y2="{boxes["CustomerPic"]["top"]}" stroke="#1E3A5F" stroke-width="1.8"/>
  <text x="432" y="{boxes["Customer"]["bottom"] + 20}" font-family="'Segoe UI', Arial" font-size="8.5pt" font-weight="bold" fill="#000">1</text>
  <text x="432" y="{boxes["CustomerPic"]["top"] - 12}" font-family="'Segoe UI', Arial" font-size="8.5pt" font-weight="bold" fill="#000">1..*</text>

  <!-- 3. User 1 --- 0..* Ticket (assignedTo) -->
  <!-- Routed cleanly under CustomerPic: drops from User bottom to y=1050, across to x=620, up to y=740, into Ticket left -->
  <path d="M 170 {boxes["User"]["bottom"]} L 170 1050 L 620 1050 L 620 740 L {boxes["Ticket"]["left"]} 740" fill="none" stroke="#1E3A5F" stroke-width="1.8"/>
  <text x="182" y="{boxes["User"]["bottom"] + 20}" font-family="'Segoe UI', Arial" font-size="8.5pt" font-weight="bold" fill="#000">1</text>
  <text x="626" y="734" font-family="'Segoe UI', Arial" font-size="8.5pt" font-weight="bold" fill="#000">0..*</text>

  <!-- 4. Ticket (right: {boxes["Ticket"]["right"]}) 1 --- 0..* TicketMilestone (left: {boxes["TicketMilestone"]["left"]}) -->
  <line x1="{boxes["Ticket"]["right"]}" y1="625" x2="{boxes["TicketMilestone"]["left"]}" y2="625" stroke="#1E3A5F" stroke-width="1.8"/>
  <text x="{boxes["Ticket"]["right"] + 8}" y="617" font-family="'Segoe UI', Arial" font-size="8.5pt" font-weight="bold" fill="#000">1</text>
  <text x="{boxes["TicketMilestone"]["left"] - 22}" y="617" font-family="'Segoe UI', Arial" font-size="8.5pt" font-weight="bold" fill="#000">0..*</text>

  <!-- 5. Ticket (bottom: {boxes["Ticket"]["bottom"]}) 1 --- 0..* AuditLog (top: {boxes["AuditLog"]["top"]}) -->
  <!-- Clear gap of {boxes["AuditLog"]["top"] - boxes["Ticket"]["bottom"]}px between Ticket and AuditLog! -->
  <line x1="785" y1="{boxes["Ticket"]["bottom"]}" x2="785" y2="{boxes["AuditLog"]["top"]}" stroke="#1E3A5F" stroke-width="1.8"/>
  <text x="797" y="{boxes["Ticket"]["bottom"] + 22}" font-family="'Segoe UI', Arial" font-size="8.5pt" font-weight="bold" fill="#000">1</text>
  <text x="797" y="{boxes["AuditLog"]["top"] - 14}" font-family="'Segoe UI', Arial" font-size="8.5pt" font-weight="bold" fill="#000">0..*</text>

  <!-- 6. SlaPolicy (left: {boxes["SlaPolicy"]["left"]}) 1 --- 0..* Ticket (right: {boxes["Ticket"]["right"]}) -->
  <!-- Clean horizontal line at y=820 between SlaPolicy left and Ticket right! -->
  <line x1="{boxes["SlaPolicy"]["left"]}" y1="820" x2="{boxes["Ticket"]["right"]}" y2="820" stroke="#1E3A5F" stroke-width="1.8"/>
  <text x="{boxes["SlaPolicy"]["left"] - 18}" y="812" font-family="'Segoe UI', Arial" font-size="8.5pt" font-weight="bold" fill="#000">1</text>
  <text x="{boxes["Ticket"]["right"] + 8}" y="812" font-family="'Segoe UI', Arial" font-size="8.5pt" font-weight="bold" fill="#000">0..*</text>
'''

    full_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "cd", "Software Architecture", "Class Diagram: Model-Controller-Service Helpdesk")}

  {layer_boundaries_svg}

  {all_boxes_svg}

  {lines_svg}

</svg>'''
    return full_svg

def get_diagram_normalisasi_svg():
    w = 1420
    h = 690

    # EA Note helper
    def draw_note(x, y, w_note, h_note, title, lines, color_title="#7F1D1D"):
        lines_svg = "".join([
            f'<text x="{x + 10}" y="{y + 34 + i*16}" font-family="\'Segoe UI\', Arial, sans-serif" font-size="8pt" font-weight="600" fill="#0F172A">{l}</text>'
            for i, l in enumerate(lines)
        ])
        return f'''
    <g id="note_{x}_{y}">
      <path d="M {x} {y} L {x + w_note - 18} {y} L {x + w_note} {y + 18} L {x + w_note} {y + h_note} L {x} {y + h_note} Z" fill="#FFFBEB" stroke="#475569" stroke-width="1.2"/>
      <path d="M {x + w_note - 18} {y} L {x + w_note - 18} {y + 18} L {x + w_note} {y + 18}" fill="#FEF3C7" stroke="#475569" stroke-width="1.2"/>
      <text x="{x + 10}" y="{y + 18}" font-family="'Segoe UI', Arial, sans-serif" font-size="8.8pt" font-weight="bold" fill="{color_title}">{title}</text>
      {lines_svg}
    </g>'''

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  <defs>
    <marker id="ea_solid_arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1.5 L 10 5 L 0 8.5 z" fill="#1E3A5F"/>
    </marker>
    <!-- Standard Dependency Arrow -->
    <marker id="arrow" markerWidth="11" markerHeight="9" refX="9.5" refY="4.5" orient="auto">
      <path d="M 0 0 L 9.5 4.5 L 0 9" fill="none" stroke="#1E3A5F" stroke-width="1.8"/>
    </marker>
  </defs>
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  
  <!-- Outer EA Frame -->
  <rect x="5" y="5" width="{w-10}" height="{h-10}" fill="none" stroke="#1E3A5F" stroke-width="1.8"/>
  <path d="M 5 5 L 5 30 L 480 30 L 500 5 Z" fill="#FFFFFF" stroke="#1E3A5F" stroke-width="1.8"/>
  <text x="14" y="22" font-family="'Segoe UI', Arial, sans-serif" font-size="9pt" font-weight="bold" fill="#1E3A5F">cd [package] Data Normalization [Tahapan Normalisasi Basis Data 1NF-2NF-3NF]</text>

  <!-- ================= 1. UNF (Unnormalized) ================= -->
  <!-- Box w=310, x=22, y=48 -->
  <g transform="translate(22, 48)">
    <rect x="0" y="0" width="310" height="32" fill="#E4EEF9" stroke="#1E3A5F" stroke-width="1.6"/>
    <text x="155" y="21" font-family="'Segoe UI', Arial, sans-serif" font-size="10pt" font-weight="bold" fill="#000000" text-anchor="middle">1. UNF (Unnormalized)</text>
    <rect x="0" y="32" width="310" height="580" fill="#ffffff" stroke="#1E3A5F" stroke-width="1.6"/>
    
    <text x="12" y="56" font-family="'Segoe UI', Arial, sans-serif" font-size="9.2pt" font-weight="bold" fill="#991B1B">Form Keluhan / Spreadsheet Mentah</text>
    <text x="12" y="75" font-family="'Segoe UI', Arial, sans-serif" font-size="8.3pt" font-weight="600" fill="#1E293B">• Mengandung repeating groups (milestone)</text>
    <text x="12" y="91" font-family="'Segoe UI', Arial, sans-serif" font-size="8.3pt" font-weight="600" fill="#1E293B">• Atribut multivalued &amp; belum atomik</text>
    <line x1="10" y1="103" x2="300" y2="103" stroke="#64748B" stroke-width="1.1"/>
    
    <text x="12" y="123" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="600" fill="#000000">ticketNumber, customerName, industry</text>
    <text x="12" y="142" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="600" fill="#000000">contractSlaTier, operatingHours</text>
    <text x="12" y="161" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="600" fill="#000000">picName, picPhone, picEmail</text>
    <text x="12" y="180" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="600" fill="#000000">categoryName, severity, title</text>
    <text x="12" y="199" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="600" fill="#000000">description, status, trackingToken</text>
    <text x="12" y="218" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="600" fill="#000000">createdByName, assignedToName</text>
    <text x="12" y="237" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="600" fill="#000000">responseDeadline, resolutionDeadline</text>
    <text x="12" y="256" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="600" fill="#000000">isPaused, pauseReason, pausedDurationSec</text>
    <text x="12" y="275" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="600" fill="#000000">rootCause, resolutionStrategy, recommendation</text>
    <text x="12" y="294" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="600" fill="#000000">attachmentName, attachmentUrl, attachmentSize</text>
    
    <line x1="10" y1="310" x2="300" y2="310" stroke="#94A3B8" stroke-dasharray="4,3"/>
    <text x="12" y="332" font-family="'Segoe UI', Arial, sans-serif" font-size="8.8pt" font-weight="bold" fill="#991B1B">[Repeating Group: Milestones / Progres]</text>
    <text x="16" y="352" font-family="'Segoe UI', Arial, sans-serif" font-size="8.3pt" font-weight="600" fill="#0F172A">• stepName (Penerimaan, Diagnosa, Resolusi)</text>
    <text x="16" y="370" font-family="'Segoe UI', Arial, sans-serif" font-size="8.3pt" font-weight="600" fill="#0F172A">• status, progressPercent (0 - 100%)</text>
    <text x="16" y="388" font-family="'Segoe UI', Arial, sans-serif" font-size="8.3pt" font-weight="600" fill="#0F172A">• notes (kronologi rincian tindakan)</text>
    <text x="16" y="406" font-family="'Segoe UI', Arial, sans-serif" font-size="8.3pt" font-weight="600" fill="#0F172A">• proofFile (lampiran bukti penanganan)</text>
    <text x="16" y="424" font-family="'Segoe UI', Arial, sans-serif" font-size="8.3pt" font-weight="600" fill="#0F172A">• actorName, timestampUtc</text>

    {draw_note(10, 475, 290, 85, "Karakteristik UNF", [
      "Data direkam dalam 1 berkas datar tunggal.",
      "Terdapat pengulangan log tahapan teknis",
      "dan redundansi penulisan data profil PIC/klien."
    ], "#991B1B")}
  </g>

  <!-- Arrow UNF -> 1NF -->
  <line x1="332" y1="340" x2="368" y2="340" stroke="#1E3A5F" stroke-width="2.2" marker-end="url(#ea_solid_arrow)"/>

  <!-- ================= 2. 1NF (Atomic Data) ================= -->
  <!-- Box w=310, x=368, y=48 -->
  <g transform="translate(368, 48)">
    <rect x="0" y="0" width="310" height="32" fill="#E4EEF9" stroke="#1E3A5F" stroke-width="1.6"/>
    <text x="155" y="21" font-family="'Segoe UI', Arial, sans-serif" font-size="10pt" font-weight="bold" fill="#000000" text-anchor="middle">2. 1NF (Atomic Data)</text>
    <rect x="0" y="32" width="310" height="580" fill="#ffffff" stroke="#1E3A5F" stroke-width="1.6"/>
    
    <text x="12" y="56" font-family="'Segoe UI', Arial, sans-serif" font-size="9.2pt" font-weight="bold" fill="#1E40AF">Hilangkan Repeating Group</text>
    <text x="12" y="75" font-family="'Segoe UI', Arial, sans-serif" font-size="8.3pt" font-weight="600" fill="#1E293B">• Nilai setiap atribut bersifat atomik</text>
    <text x="12" y="91" font-family="'Segoe UI', Arial, sans-serif" font-size="8.3pt" font-weight="600" fill="#1E293B">• Bentuk Primary Key Komposit Sementara</text>
    <line x1="10" y1="103" x2="300" y2="103" stroke="#64748B" stroke-width="1.1"/>

    <text x="12" y="123" font-family="'Segoe UI', Arial, sans-serif" font-size="8.8pt" font-weight="bold" fill="#991B1B">PK Komposit Sementara:</text>
    <text x="12" y="141" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="bold" fill="#991B1B">(ticketNumber, milestoneId)</text>
    <line x1="10" y1="153" x2="300" y2="153" stroke="#64748B" stroke-width="1.1"/>

    <text x="12" y="173" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="600" fill="#000000">customerName, industry, slaTier</text>
    <text x="12" y="192" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="600" fill="#000000">picName, picPhone, picEmail</text>
    <text x="12" y="211" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="600" fill="#000000">categoryName, severity, title</text>
    <text x="12" y="230" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="600" fill="#000000">description, status, trackingToken</text>
    <text x="12" y="249" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="600" fill="#000000">createdByName, assignedToName</text>
    <text x="12" y="268" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="600" fill="#000000">responseDeadline, resolutionDeadline</text>
    <text x="12" y="287" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="600" fill="#000000">isPaused, pauseReason, pausedDurationSec</text>
    <text x="12" y="306" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="600" fill="#000000">rootCause, resolutionStrategy, recommendation</text>
    <text x="12" y="325" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="600" fill="#000000">attachmentUrl, attachmentName, attachmentSize</text>
    <text x="12" y="344" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="600" fill="#000000">milestoneStepName, milestoneStatus</text>
    <text x="12" y="363" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="600" fill="#000000">progressPercent, notes, proofFile, actorName</text>

    {draw_note(10, 465, 290, 95, "Note: Masalah 1NF", [
      "Ketergantungan Parsial (Partial Dependency):",
      "Atribut header tiket (customer, SLA, status)",
      "hanya bergantung pada ticketNumber,",
      "bukan bergantung pada seluruh PK komposit."
    ], "#7F1D1D")}
  </g>

  <!-- Arrow 1NF -> 2NF -->
  <line x1="678" y1="340" x2="714" y2="340" stroke="#1E3A5F" stroke-width="2.2" marker-end="url(#ea_solid_arrow)"/>

  <!-- ================= 3. 2NF (No Partial Dep) ================= -->
  <!-- Box w=320, x=714, y=48 -->
  <g transform="translate(714, 48)">
    <rect x="0" y="0" width="320" height="32" fill="#E4EEF9" stroke="#1E3A5F" stroke-width="1.6"/>
    <text x="160" y="21" font-family="'Segoe UI', Arial, sans-serif" font-size="10pt" font-weight="bold" fill="#000000" text-anchor="middle">3. 2NF (No Partial Dep)</text>
    <rect x="0" y="32" width="320" height="580" fill="#ffffff" stroke="#1E3A5F" stroke-width="1.6"/>
    
    <text x="12" y="56" font-family="'Segoe UI', Arial, sans-serif" font-size="9.2pt" font-weight="bold" fill="#1E40AF">Pisahkan Tabel Transaksi</text>
    <text x="12" y="75" font-family="'Segoe UI', Arial, sans-serif" font-size="8.3pt" font-weight="600" fill="#1E293B">• Setiap atribut non-PK bergantung penuh ke PK</text>
    <line x1="10" y1="88" x2="310" y2="88" stroke="#64748B" stroke-width="1.1"/>

    <!-- Table 1: TICKETS (Header Transaksi) -->
    <rect x="10" y="98" width="300" height="175" fill="#F8FAFC" stroke="#475569" stroke-width="1.2"/>
    <text x="18" y="117" font-family="'Segoe UI', Arial, sans-serif" font-size="9pt" font-weight="bold" fill="#000000">TABLE: TICKETS (Header Transaksi)</text>
    <text x="18" y="135" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="bold" fill="#991B1B">PK: ticketId, ticketNumber</text>
    <text x="18" y="154" font-family="'Segoe UI', Arial, sans-serif" font-size="8.3pt" font-weight="600" fill="#0F172A">customerName, industry, slaTier</text>
    <text x="18" y="172" font-family="'Segoe UI', Arial, sans-serif" font-size="8.3pt" font-weight="600" fill="#0F172A">picName, picPhone, picEmail, categoryName</text>
    <text x="18" y="190" font-family="'Segoe UI', Arial, sans-serif" font-size="8.3pt" font-weight="600" fill="#0F172A">severity, title, description, status, token</text>
    <text x="18" y="208" font-family="'Segoe UI', Arial, sans-serif" font-size="8.3pt" font-weight="600" fill="#0F172A">createdByName, assignedToName, deadlines</text>
    <text x="18" y="226" font-family="'Segoe UI', Arial, sans-serif" font-size="8.3pt" font-weight="600" fill="#0F172A">isPaused, pauseReason, pausedDurationSec</text>
    <text x="18" y="244" font-family="'Segoe UI', Arial, sans-serif" font-size="8.3pt" font-weight="600" fill="#0F172A">rootCause, resolutionStrategy, attachmentUrl</text>

    <!-- Table 2: TICKET_MILESTONES (Detail Progres) -->
    <rect x="10" y="285" width="300" height="135" fill="#F8FAFC" stroke="#475569" stroke-width="1.2"/>
    <text x="18" y="304" font-family="'Segoe UI', Arial, sans-serif" font-size="9pt" font-weight="bold" fill="#000000">TABLE: TICKET_MILESTONES (Detail)</text>
    <text x="18" y="322" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="bold" fill="#991B1B">PK: milestoneId, FK: ticketId</text>
    <text x="18" y="341" font-family="'Segoe UI', Arial, sans-serif" font-size="8.3pt" font-weight="600" fill="#0F172A">stepName (Penerimaan / Diagnosa / Resolusi)</text>
    <text x="18" y="359" font-family="'Segoe UI', Arial, sans-serif" font-size="8.3pt" font-weight="600" fill="#0F172A">status, progressPercent (0 - 100%)</text>
    <text x="18" y="377" font-family="'Segoe UI', Arial, sans-serif" font-size="8.3pt" font-weight="600" fill="#0F172A">notes, proofFile (URL lampiran)</text>
    <text x="18" y="395" font-family="'Segoe UI', Arial, sans-serif" font-size="8.3pt" font-weight="600" fill="#0F172A">actorName, timestampUtc</text>

    {draw_note(10, 440, 300, 120, "Note: Masalah 2NF", [
      "Ketergantungan Transitif (Transitive Dep):",
      "• PIC (picName, phone) transitif ke customerId.",
      "• Customer (industry, slaTier) transitif ke custId.",
      "• Akun teknisi (nama, role) transitif ke userId.",
      "• Kategori & Jam SLA transitif ke entitas master."
    ], "#7F1D1D")}
  </g>

  <!-- Arrow 2NF -> 3NF -->
  <line x1="1034" y1="340" x2="1068" y2="340" stroke="#1E3A5F" stroke-width="2.2" marker-end="url(#ea_solid_arrow)"/>

  <!-- ================= 4. 3NF (Final Model) ================= -->
  <!-- Box w=330, x=1068, y=48 -->
  <g transform="translate(1068, 48)">
    <rect x="0" y="0" width="330" height="32" fill="#E4EEF9" stroke="#1E3A5F" stroke-width="1.8"/>
    <text x="165" y="21" font-family="'Segoe UI', Arial, sans-serif" font-size="10pt" font-weight="bold" fill="#000000" text-anchor="middle">4. 3NF (Final Model - DB Aktual)</text>
    <rect x="0" y="32" width="330" height="580" fill="#ffffff" stroke="#1E3A5F" stroke-width="1.8"/>
    
    <text x="12" y="56" font-family="'Segoe UI', Arial, sans-serif" font-size="9.2pt" font-weight="bold" fill="#166534">Bebas Ketergantungan Transitif</text>
    <text x="12" y="75" font-family="'Segoe UI', Arial, sans-serif" font-size="8.3pt" font-weight="600" fill="#1E293B">• Terpisah penuh tabel master, referensi &amp; FK</text>
    <line x1="10" y1="88" x2="320" y2="88" stroke="#1E3A5F" stroke-width="1.2"/>

    <text x="12" y="108" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="bold" fill="#1E40AF">• users (id, name, email, role, phone, isActive)</text>
    <text x="12" y="126" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="bold" fill="#1E40AF">• customers (id, name, industry, slaTier, address)</text>
    <text x="12" y="144" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="bold" fill="#1E40AF">• customer_pics (id, customerId [FK], name..)</text>
    <text x="12" y="162" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="bold" fill="#1E40AF">• sla_policies (id, tierName, operatingHours..)</text>
    <text x="12" y="180" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="bold" fill="#1E40AF">• kb_options (id, type, name [kategori tiket])</text>
    <text x="12" y="198" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="bold" fill="#1E40AF">• industry_sectors (id, name)</text>
    
    <line x1="10" y1="210" x2="320" y2="210" stroke="#64748B" stroke-width="1.1"/>
    <text x="12" y="230" font-family="'Segoe UI', Arial, sans-serif" font-size="8.8pt" font-weight="bold" fill="#000000">• tickets (Central Transaksi Helpdesk):</text>
    <text x="18" y="248" font-family="'Segoe UI', Arial, sans-serif" font-size="8.3pt" font-weight="bold" fill="#991B1B">id [PK], ticketNumber [UQ]</text>
    <text x="18" y="265" font-family="'Segoe UI', Arial, sans-serif" font-size="8.2pt" font-weight="600" fill="#1E40AF">customerId [FK], customerPicId [FK]</text>
    <text x="18" y="282" font-family="'Segoe UI', Arial, sans-serif" font-size="8.2pt" font-weight="600" fill="#1E40AF">categoryId [FK], createdById [FK], assignedToId [FK]</text>
    <text x="18" y="299" font-family="'Segoe UI', Arial, sans-serif" font-size="8.2pt" font-weight="600" fill="#0F172A">severity, status, trackingToken, deadlines</text>
    <text x="18" y="316" font-family="'Segoe UI', Arial, sans-serif" font-size="8.2pt" font-weight="600" fill="#0F172A">isPaused, pausedAt, pauseReason, durationSec</text>
    <text x="18" y="333" font-family="'Segoe UI', Arial, sans-serif" font-size="8.2pt" font-weight="600" fill="#0F172A">rootCause, resolutionStrategy, attachmentUrl</text>
    
    <line x1="10" y1="346" x2="320" y2="346" stroke="#64748B" stroke-width="1.1"/>
    <text x="12" y="366" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="bold" fill="#1E40AF">• ticket_milestones (id, ticketId [FK], actorId [FK])</text>
    <text x="12" y="384" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="bold" fill="#1E40AF">• knowledge_base (id, kbCode [UQ], title, file..)</text>
    <text x="12" y="402" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="bold" fill="#1E40AF">• audit_logs (id, userName, action, timestamp)</text>
    
    {draw_note(10, 435, 310, 125, "Status: Terstandarisasi 3NF", [
      "Skema Ternormalisasi Penuh (10 Tabel Produksi):",
      "• roles dihapus (role skalar ADMIN/ENGINEER)",
      "• SLA Hold terintegrasi di tabel tickets",
      "• Lampiran terintegrasi di tickets & milestones",
      "• Bebas anomali insert, update, dan delete."
    ], "#14532D")}
  </g>

</svg>'''
    return svg

def get_relasi_tabel_diagram_svg():
    w = 1420
    h = 920

    def draw_pdm_table(x, y, table_name, pk_list, normal_list, w=250):
        row_h = 20
        total_rows = len(pk_list) + len(normal_list)
        h_box = 32 + total_rows * row_h + 8

        svg = f'''
  <!-- Table: {table_name} -->
  <g id="table_{table_name}">
    <rect x="{x}" y="{y}" width="{w}" height="{h_box}" fill="#FFFFFF" stroke="#1E3A5F" stroke-width="1.8" rx="3"/>
    <rect x="{x}" y="{y}" width="{w}" height="28" fill="#EBF2F8" stroke="#1E3A5F" stroke-width="1.8" rx="3"/>
    <text x="{x + w/2}" y="{y + 19}" font-family="'Segoe UI', Arial, sans-serif" font-size="9.5pt" font-weight="bold" fill="#0F172A" text-anchor="middle">{table_name}</text>
'''
        curr_y = y + 42
        for pk in pk_list:
            svg += f'''
    <rect x="{x+6}" y="{curr_y-12}" width="26" height="15" fill="#FEF08A" stroke="#CA8A04" stroke-width="0.9" rx="2"/>
    <text x="{x+19}" y="{curr_y-1}" font-family="'Segoe UI', Arial, sans-serif" font-size="7pt" font-weight="bold" fill="#854D0E" text-anchor="middle">PK</text>
    <text x="{x+38}" y="{curr_y}" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="bold" fill="#0F172A">{pk[0]}</text>
    <text x="{x+w-8}" y="{curr_y}" font-family="'Segoe UI', Arial, sans-serif" font-size="8pt" fill="#64748B" text-anchor="end">{pk[1]}</text>
'''
            curr_y += row_h

        svg += f'''    <line x1="{x}" y1="{curr_y - 8}" x2="{x+w}" y2="{curr_y - 8}" stroke="#CBD5E1" stroke-width="1"/>\n'''

        for col in normal_list:
            is_fk = len(col) >= 3 and col[2]
            badge_svg = ""
            if is_fk:
                badge_svg = f'''<rect x="{x+6}" y="{curr_y-12}" width="26" height="15" fill="#DBEAFE" stroke="#3B82F6" stroke-width="0.9" rx="2"/>
    <text x="{x+19}" y="{curr_y-1}" font-family="'Segoe UI', Arial, sans-serif" font-size="7pt" font-weight="bold" fill="#1D4ED8" text-anchor="middle">FK</text>'''
            
            font_weight = "bold" if is_fk else "normal"
            text_color = "#1D4ED8" if is_fk else "#1E293B"

            svg += f'''
    {badge_svg}
    <text x="{x+38}" y="{curr_y}" font-family="'Segoe UI', Arial, sans-serif" font-size="8.2pt" font-weight="{font_weight}" fill="{text_color}">{col[0]}</text>
    <text x="{x+w-8}" y="{curr_y}" font-family="'Segoe UI', Arial, sans-serif" font-size="8pt" fill="#64748B" text-anchor="end">{col[1]}</text>
'''
            curr_y += row_h

        svg += "  </g>\n"
        geom = {
            "x": x, "y": y, "w": w, "h": h_box,
            "top": y, "bottom": y + h_box,
            "left": x, "right": x + w,
            "cx": x + w / 2, "cy": y + h_box / 2
        }
        return svg, geom

    tbl_svgs = []
    g = {}

    # Col 1: users, industry_sectors, sla_policies (x=45, w=250)
    s, geom = draw_pdm_table(45, 60, "users",
        [("id", "INT AUTO_INC")],
        [("name", "VARCHAR(150)"), ("email", "VARCHAR(150) UQ"), ("role", "VARCHAR(50)"), ("password", "VARCHAR(255)"), ("phone", "VARCHAR(50)"), ("isActive", "TINYINT(1)")], w=250)
    tbl_svgs.append(s); g["users"] = geom

    s, geom = draw_pdm_table(45, 290, "industry_sectors",
        [("id", "INT AUTO_INC")],
        [("name", "VARCHAR(100) UQ"), ("createdAt", "DATETIME")], w=250)
    tbl_svgs.append(s); g["industry_sectors"] = geom

    s, geom = draw_pdm_table(45, 450, "sla_policies",
        [("id", "INT AUTO_INC")],
        [("tierName", "VARCHAR(100) UQ"), ("operatingHours", "VARCHAR(100)"), ("p1ResponseHours", "FLOAT"), ("p1ResolutionHours", "FLOAT"), ("p2ResponseHours", "FLOAT"), ("p2ResolutionHours", "FLOAT"), ("isActive", "TINYINT(1)")], w=250)
    tbl_svgs.append(s); g["sla_policies"] = geom

    # Col 2: customers, customer_pics, kb_options (x=360, w=255)
    s, geom = draw_pdm_table(360, 60, "customers",
        [("id", "INT AUTO_INC")],
        [("name", "VARCHAR(200)"), ("industry", "VARCHAR(100)"), ("slaTier", "VARCHAR(100)"), ("address", "TEXT"), ("ticketQuota", "VARCHAR(50)"), ("isActive", "TINYINT(1)")], w=255)
    tbl_svgs.append(s); g["customers"] = geom

    s, geom = draw_pdm_table(360, 300, "customer_pics",
        [("id", "INT AUTO_INC")],
        [("customerId", "INT", True), ("name", "VARCHAR(150)"), ("phone", "VARCHAR(50)"), ("email", "VARCHAR(100)")], w=255)
    tbl_svgs.append(s); g["customer_pics"] = geom

    s, geom = draw_pdm_table(360, 480, "kb_options",
        [("id", "INT AUTO_INC")],
        [("type", "VARCHAR(50)"), ("name", "VARCHAR(100)")], w=255)
    tbl_svgs.append(s); g["kb_options"] = geom

    # Col 3: Central Tickets Entity (x=680, w=320)
    s, geom = draw_pdm_table(680, 60, "tickets",
        [("id", "INT AUTO_INC")],
        [("ticketNumber", "VARCHAR(50) UQ"),
         ("customerId", "INT", True),
         ("customerPicId", "INT", True),
         ("categoryId", "INT", True),
         ("severity", "VARCHAR(20)"),
         ("title", "VARCHAR(255)"),
         ("description", "TEXT"),
         ("status", "VARCHAR(50)"),
         ("trackingToken", "VARCHAR(100) UQ"),
         ("createdById", "INT", True),
         ("assignedToId", "INT", True),
         ("responseDeadline", "DATETIME"),
         ("resolutionDeadline", "DATETIME"),
         ("isPaused", "TINYINT(1)"),
         ("pausedAt", "DATETIME"),
         ("pauseReason", "VARCHAR(100)"),
         ("totalPausedDurationSec", "INT"),
         ("rootCause", "TEXT"),
         ("resolutionStrategy", "TEXT")], w=320)
    tbl_svgs.append(s); g["tickets"] = geom

    # Col 4: ticket_milestones, knowledge_base, audit_logs (x=1070, w=275)
    s, geom = draw_pdm_table(1070, 60, "ticket_milestones",
        [("id", "INT AUTO_INC")],
        [("ticketId", "INT", True),
         ("stepName", "VARCHAR(100)"),
         ("status", "VARCHAR(50)"),
         ("actorId", "INT", True),
         ("progressPercent", "INT"),
         ("notes", "TEXT"),
         ("proofFile", "VARCHAR(255)"),
         ("timestampUtc", "DATETIME")], w=275)
    tbl_svgs.append(s); g["ticket_milestones"] = geom

    s, geom = draw_pdm_table(1070, 330, "knowledge_base",
        [("id", "INT AUTO_INC")],
        [("kbCode", "VARCHAR(50) UQ"),
         ("title", "VARCHAR(200)"),
         ("category", "VARCHAR(100)"),
         ("author", "VARCHAR(100)"),
         ("pdfAttachmentUrl", "VARCHAR(255)"),
         ("documentName", "VARCHAR(255)"),
         ("documentSize", "VARCHAR(50)"),
         ("viewsCount", "INT")], w=275)
    tbl_svgs.append(s); g["knowledge_base"] = geom

    s, geom = draw_pdm_table(1070, 600, "audit_logs",
        [("id", "INT AUTO_INC")],
        [("userName", "VARCHAR(100)"),
         ("role", "VARCHAR(50)"),
         ("action", "VARCHAR(100)"),
         ("entityType", "VARCHAR(50)"),
         ("entityId", "VARCHAR(50)"),
         ("description", "TEXT"),
         ("timestampUtc", "DATETIME")], w=275)
    tbl_svgs.append(s); g["audit_logs"] = geom

    all_tables_svg = "".join(tbl_svgs)

    # Clean Crow's Foot Connectors with Zero Overlap & Proper Edge Connection
    connectors = f'''
  <!-- ================= RELASI FOREIGN KEY (CROW'S FOOT NOTATION) ================= -->
  
  <!-- 1. customers.id (1) -> customer_pics.customerId (N) -->
  <line x1="487" y1="{g["customers"]["bottom"]}" x2="487" y2="{g["customer_pics"]["top"]}" stroke="#1E3A5F" stroke-width="1.8"/>
  <!-- (1) Ticks at customers bottom -->
  <line x1="481" y1="235" x2="493" y2="235" stroke="#1E3A5F" stroke-width="1.8"/>
  <line x1="481" y1="241" x2="493" y2="241" stroke="#1E3A5F" stroke-width="1.8"/>
  <!-- (N) Crow's Foot at customer_pics top -->
  <path d="M 481 292 L 487 300 L 493 292" fill="none" stroke="#1E3A5F" stroke-width="1.8"/>

  <!-- 2. customers.id (1) -> tickets.customerId (N) -->
  <path d="M {g["customers"]["right"]} 102 L 645 102 L 645 142 L {g["tickets"]["left"]} 142" fill="none" stroke="#1E3A5F" stroke-width="1.8"/>
  <!-- (1) Ticks at customers right -->
  <line x1="622" y1="96" x2="622" y2="108" stroke="#1E3A5F" stroke-width="1.8"/>
  <line x1="628" y1="96" x2="628" y2="108" stroke="#1E3A5F" stroke-width="1.8"/>
  <!-- (N) Crow's Foot at tickets left (y=142 customerId) -->
  <path d="M 680 136 L 668 142 L 680 148" fill="none" stroke="#1E3A5F" stroke-width="1.8"/>

  <!-- 3. customer_pics.id (1) -> tickets.customerPicId (N) -->
  <path d="M {g["customer_pics"]["right"]} 342 L 640 342 L 640 162 L {g["tickets"]["left"]} 162" fill="none" stroke="#1E3A5F" stroke-width="1.8"/>
  <!-- (1) Ticks at customer_pics right -->
  <line x1="622" y1="336" x2="622" y2="348" stroke="#1E3A5F" stroke-width="1.8"/>
  <line x1="628" y1="336" x2="628" y2="348" stroke="#1E3A5F" stroke-width="1.8"/>
  <!-- (N) Crow's Foot at tickets left (y=162 customerPicId) -->
  <path d="M 680 156 L 668 162 L 680 168" fill="none" stroke="#1E3A5F" stroke-width="1.8"/>

  <!-- 4. kb_options.id (1) -> tickets.categoryId (N) -->
  <path d="M {g["kb_options"]["right"]} 522 L 650 522 L 650 182 L {g["tickets"]["left"]} 182" fill="none" stroke="#1E3A5F" stroke-width="1.8"/>
  <!-- (1) Ticks at kb_options right -->
  <line x1="622" y1="516" x2="622" y2="528" stroke="#1E3A5F" stroke-width="1.8"/>
  <line x1="628" y1="516" x2="628" y2="528" stroke="#1E3A5F" stroke-width="1.8"/>
  <!-- (N) Crow's Foot at tickets left (y=182 categoryId) -->
  <path d="M 680 176 L 668 182 L 680 188" fill="none" stroke="#1E3A5F" stroke-width="1.8"/>

  <!-- 5. users.id (1) -> tickets.createdById & assignedToId (N) -->
  <path d="M {g["users"]["right"]} 102 L 325 102 L 325 270 L 660 270 L 660 302 L {g["tickets"]["left"]} 302" fill="none" stroke="#1E3A5F" stroke-width="1.8"/>
  <!-- (1) Ticks at users right -->
  <line x1="305" y1="96" x2="305" y2="108" stroke="#1E3A5F" stroke-width="1.8"/>
  <line x1="311" y1="96" x2="311" y2="108" stroke="#1E3A5F" stroke-width="1.8"/>
  <!-- (N) Crow's Foot at tickets left (y=302 createdById/assignedToId) -->
  <path d="M 680 296 L 668 302 L 680 308" fill="none" stroke="#1E3A5F" stroke-width="1.8"/>

  <!-- 6. tickets.id (1) -> ticket_milestones.ticketId (N) -->
  <path d="M {g["tickets"]["right"]} 102 L 1035 102 L 1035 122 L {g["ticket_milestones"]["left"]} 122" fill="none" stroke="#1E3A5F" stroke-width="1.8"/>
  <!-- (1) Ticks at tickets right -->
  <line x1="1010" y1="96" x2="1010" y2="108" stroke="#1E3A5F" stroke-width="1.8"/>
  <line x1="1016" y1="96" x2="1016" y2="108" stroke="#1E3A5F" stroke-width="1.8"/>
  <!-- (N) Crow's Foot at ticket_milestones left (y=122 ticketId) -->
  <path d="M 1070 116 L 1058 122 L 1070 128" fill="none" stroke="#1E3A5F" stroke-width="1.8"/>

  <!-- 7. users.id (1) -> ticket_milestones.actorId (N) -->
  <path d="M {g["users"]["right"]} 142 L 335 142 L 335 260 L 630 260 L 630 540 L 1045 540 L 1045 182 L {g["ticket_milestones"]["left"]} 182" fill="none" stroke="#1E3A5F" stroke-width="1.8"/>
  <!-- (1) Ticks at users right -->
  <line x1="305" y1="136" x2="305" y2="148" stroke="#1E3A5F" stroke-width="1.8"/>
  <line x1="311" y1="136" x2="311" y2="148" stroke="#1E3A5F" stroke-width="1.8"/>
  <!-- (N) Crow's Foot at ticket_milestones left (y=182 actorId) -->
  <path d="M 1070 176 L 1058 182 L 1070 188" fill="none" stroke="#1E3A5F" stroke-width="1.8"/>
'''

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  <rect width="{w}" height="{h}" fill="#ffffff"/>

  <!-- Outer EA Frame -->
  <rect x="5" y="5" width="{w-10}" height="{h-10}" fill="none" stroke="#1E3A5F" stroke-width="1.8"/>
  <path d="M 5 5 L 5 32 L 530 32 L 550 5 Z" fill="#FFFFFF" stroke="#1E3A5F" stroke-width="1.8"/>
  <text x="14" y="23" font-family="'Segoe UI', Arial, sans-serif" font-size="9pt" font-weight="bold" fill="#1E3A5F">pdm [package] Physical Data Model [Relasi Antar Tabel: Skema Relasional Basis Data MySQL]</text>

  {all_tables_svg}

  {connectors}

</svg>'''
    return svg

def get_erd_diagram_svg():
    w = 1460
    h = 860

    def draw_entity(x, y, name, ew=150, eh=46):
        return f'''
    <g transform="translate({x}, {y})">
      <rect x="0" y="0" width="{ew}" height="{eh}" fill="#F1F6FC" stroke="#1E3A5F" stroke-width="1.8" rx="3"/>
      <text x="{ew/2}" y="{eh/2 + 5}" font-family="'Segoe UI', Arial, sans-serif" font-size="10pt" font-weight="bold" fill="#000000" text-anchor="middle">{name}</text>
    </g>'''

    def draw_relation(cx, cy, name, rw=115, rh=42):
        hw = rw / 2
        hh = rh / 2
        return f'''
    <g transform="translate({cx}, {cy})">
      <polygon points="0,-{hh} {hw},0 0,{hh} -{hw},0" fill="#FFFBEB" stroke="#92400E" stroke-width="1.8"/>
      <text x="0" y="4" font-family="'Segoe UI', Arial, sans-serif" font-size="8pt" font-weight="bold" fill="#78350F" text-anchor="middle">{name}</text>
    </g>'''

    def draw_attr(cx, cy, name, is_pk=False, rx=40, ry=15):
        stroke_color = "#991B1B" if is_pk else "#475569"
        fill_color = "#FEF2F2" if is_pk else "#F8FAFC"
        text_decor = ' text-decoration="underline"' if is_pk else ''
        font_weight = 'bold' if is_pk else '600'
        text_color = "#7F1D1D" if is_pk else "#0F172A"
        return f'''
    <g transform="translate({cx}, {cy})">
      <ellipse cx="0" cy="0" rx="{rx}" ry="{ry}" fill="{fill_color}" stroke="{stroke_color}" stroke-width="1.4"/>
      <text x="0" y="4" font-family="'Segoe UI', Arial, sans-serif" font-size="8pt" font-weight="{font_weight}"{text_decor} fill="{text_color}" text-anchor="middle">{name}</text>
    </g>'''

    def draw_attr_line(cx, cy, rx, ry, target_x, target_y):
        import math
        dx = target_x - cx
        dy = target_y - cy
        angle = math.atan2(dy, dx)
        cos_a = math.cos(angle)
        sin_a = math.sin(angle)
        denom = math.sqrt((ry * cos_a)**2 + (rx * sin_a)**2)
        r = (rx * ry) / denom if denom != 0 else ry
        x1 = cx + r * cos_a
        y1 = cy + r * sin_a
        return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{target_x}" y2="{target_y}" stroke="#475569" stroke-width="1.2"/>'

    # Collect layers
    lines_svg = []
    entities_svg = []
    relations_svg = []
    attrs_svg = []
    labels_svg = []

    # ================= 1. ENTITAS UTAMA =================
    # USERS (x=60, y=150)
    entities_svg.append(draw_entity(60, 150, "USERS", ew=140, eh=46))
    attrs_svg.append(draw_attr(55, 105, "id", is_pk=True, rx=32, ry=15))
    attrs_svg.append(draw_attr(135, 105, "email", rx=40, ry=15))
    attrs_svg.append(draw_attr(220, 105, "role", rx=35, ry=15))
    lines_svg.append(draw_attr_line(55, 105, 32, 15, 85, 150))
    lines_svg.append(draw_attr_line(135, 105, 40, 15, 130, 150))
    lines_svg.append(draw_attr_line(220, 105, 35, 15, 175, 150))

    # Relasi USERS -> TICKETS [MEMBUAT]
    relations_svg.append(draw_relation(130, 275, "MEMBUAT", rw=105, rh=42))
    lines_svg.append('<line x1="130" y1="196" x2="130" y2="254" stroke="#1E3A5F" stroke-width="1.8"/>')
    labels_svg.append('<text x="142" y="222" font-family="\'Segoe UI\', Arial" font-size="9pt" font-weight="bold" fill="#000">1</text>')
    lines_svg.append('<path d="M 130 296 L 130 440 L 730 440 L 730 300" fill="none" stroke="#1E3A5F" stroke-width="1.8"/>')
    labels_svg.append('<text x="742" y="325" font-family="\'Segoe UI\', Arial" font-size="9pt" font-weight="bold" fill="#000">N</text>')

    # CUSTOMERS (x=370, y=150)
    entities_svg.append(draw_entity(370, 150, "CUSTOMERS", ew=150, eh=46))
    attrs_svg.append(draw_attr(360, 105, "id", is_pk=True, rx=32, ry=15))
    attrs_svg.append(draw_attr(445, 105, "name", rx=42, ry=15))
    attrs_svg.append(draw_attr(540, 105, "slaTier", rx=44, ry=15))
    lines_svg.append(draw_attr_line(360, 105, 32, 15, 390, 150))
    lines_svg.append(draw_attr_line(445, 105, 42, 15, 445, 150))
    lines_svg.append(draw_attr_line(540, 105, 44, 15, 500, 150))

    # Relasi CUSTOMERS -> CUSTOMER_PICS (Vertical)
    relations_svg.append(draw_relation(445, 245, "MEMILIKI", rw=105, rh=42))
    lines_svg.append('<line x1="445" y1="196" x2="445" y2="224" stroke="#1E3A5F" stroke-width="1.8"/>')
    labels_svg.append('<text x="458" y="214" font-family="\'Segoe UI\', Arial" font-size="9pt" font-weight="bold" fill="#000">1</text>')
    lines_svg.append('<line x1="445" y1="266" x2="445" y2="295" stroke="#1E3A5F" stroke-width="1.8"/>')
    labels_svg.append('<text x="458" y="286" font-family="\'Segoe UI\', Arial" font-size="9pt" font-weight="bold" fill="#000">N</text>')

    # CUSTOMER_PICS (x=370, y=295)
    entities_svg.append(draw_entity(370, 295, "CUSTOMER_PICS", ew=150, eh=46))
    attrs_svg.append(draw_attr(360, 385, "id", is_pk=True, rx=32, ry=15))
    attrs_svg.append(draw_attr(445, 385, "name", rx=42, ry=15))
    attrs_svg.append(draw_attr(540, 385, "phone", rx=40, ry=15))
    lines_svg.append(draw_attr_line(360, 385, 32, 15, 390, 341))
    lines_svg.append(draw_attr_line(445, 385, 42, 15, 445, 341))
    lines_svg.append(draw_attr_line(540, 385, 40, 15, 500, 341))

    # Relasi CUSTOMERS -> TICKETS [MENGAJUKAN]
    relations_svg.append(draw_relation(600, 165, "MENGAJUKAN", rw=115, rh=42))
    lines_svg.append('<line x1="520" y1="165" x2="542" y2="165" stroke="#1E3A5F" stroke-width="1.8"/>')
    labels_svg.append('<text x="528" y="157" font-family="\'Segoe UI\', Arial" font-size="9pt" font-weight="bold" fill="#000">1</text>')
    lines_svg.append('<path d="M 658 165 L 720 165 L 720 240" fill="none" stroke="#1E3A5F" stroke-width="1.8"/>')
    labels_svg.append('<text x="732" y="230" font-family="\'Segoe UI\', Arial" font-size="9pt" font-weight="bold" fill="#000">N</text>')

    # Relasi CUSTOMER_PICS -> TICKETS [MELAPORKAN] (Clean single orthogonal route)
    relations_svg.append(draw_relation(600, 270, "MELAPORKAN", rw=115, rh=42))
    lines_svg.append('<path d="M 520 318 L 532 318 L 532 270 L 542 270" fill="none" stroke="#1E3A5F" stroke-width="1.8"/>')
    labels_svg.append('<text x="525" y="305" font-family="\'Segoe UI\', Arial" font-size="9pt" font-weight="bold" fill="#000">1</text>')
    lines_svg.append('<line x1="658" y1="270" x2="700" y2="270" stroke="#1E3A5F" stroke-width="1.8"/>')
    labels_svg.append('<text x="682" y="262" font-family="\'Segoe UI\', Arial" font-size="9pt" font-weight="bold" fill="#000">N</text>')

    # KB_OPTIONS (x=370, y=470)
    entities_svg.append(draw_entity(370, 470, "KB_OPTIONS", ew=150, eh=46))
    attrs_svg.append(draw_attr(400, 545, "id", is_pk=True, rx=32, ry=15))
    attrs_svg.append(draw_attr(495, 545, "name", rx=42, ry=15))
    lines_svg.append(draw_attr_line(400, 545, 32, 15, 420, 516))
    lines_svg.append(draw_attr_line(495, 545, 42, 15, 475, 516))

    # Relasi KB_OPTIONS -> TICKETS [KLASIFIKASI]
    relations_svg.append(draw_relation(600, 493, "KLASIFIKASI", rw=115, rh=42))
    lines_svg.append('<line x1="520" y1="493" x2="542" y2="493" stroke="#1E3A5F" stroke-width="1.8"/>')
    labels_svg.append('<text x="528" y="485" font-family="\'Segoe UI\', Arial" font-size="9pt" font-weight="bold" fill="#000">1</text>')
    lines_svg.append('<path d="M 658 493 L 850 493 L 850 300" fill="none" stroke="#1E3A5F" stroke-width="1.8"/>')
    labels_svg.append('<text x="862" y="325" font-family="\'Segoe UI\', Arial" font-size="9pt" font-weight="bold" fill="#000">N</text>')

    # TICKETS (Central Entity x=700, y=240, w=180, h=60)
    entities_svg.append(draw_entity(700, 240, "TICKETS", ew=180, eh=60))
    attrs_svg.append(draw_attr(800, 165, "ticketNumber", rx=48, ry=15))
    attrs_svg.append(draw_attr(900, 165, "status", rx=36, ry=15))
    lines_svg.append(draw_attr_line(800, 165, 48, 15, 800, 240))
    lines_svg.append(draw_attr_line(900, 165, 36, 15, 860, 240))

    attrs_svg.append(draw_attr(630, 360, "id", is_pk=True, rx=32, ry=15))
    attrs_svg.append(draw_attr(790, 380, "severity", rx=38, ry=15))
    attrs_svg.append(draw_attr(940, 360, "trackingToken", rx=46, ry=15))
    lines_svg.append(draw_attr_line(630, 360, 32, 15, 720, 300))
    lines_svg.append(draw_attr_line(790, 380, 38, 15, 790, 300))
    lines_svg.append(draw_attr_line(940, 360, 46, 15, 860, 300))

    # Relasi TICKETS -> TICKET_MILESTONES [MEMILIKI]
    relations_svg.append(draw_relation(980, 270, "MEMILIKI", rw=105, rh=42))
    lines_svg.append('<line x1="880" y1="270" x2="927" y2="270" stroke="#1E3A5F" stroke-width="1.8"/>')
    labels_svg.append('<text x="892" y="260" font-family="\'Segoe UI\', Arial" font-size="9pt" font-weight="bold" fill="#000">1</text>')
    lines_svg.append('<line x1="1033" y1="270" x2="1080" y2="270" stroke="#1E3A5F" stroke-width="1.8"/>')
    labels_svg.append('<text x="1060" y="260" font-family="\'Segoe UI\', Arial" font-size="9pt" font-weight="bold" fill="#000">N</text>')

    # TICKET_MILESTONES (x=1080, y=240, w=170, h=60)
    entities_svg.append(draw_entity(1080, 240, "TICKET_MILESTONES", ew=170, eh=60))
    attrs_svg.append(draw_attr(1085, 165, "id", is_pk=True, rx=32, ry=15))
    attrs_svg.append(draw_attr(1175, 165, "stepName", rx=46, ry=15))
    attrs_svg.append(draw_attr(1275, 165, "status", rx=36, ry=15))
    lines_svg.append(draw_attr_line(1085, 165, 32, 15, 1115, 240))
    lines_svg.append(draw_attr_line(1175, 165, 46, 15, 1175, 240))
    lines_svg.append(draw_attr_line(1275, 165, 36, 15, 1235, 240))

    attrs_svg.append(draw_attr(1125, 360, "progress", rx=40, ry=15))
    attrs_svg.append(draw_attr(1230, 360, "proofFile", rx=44, ry=15))
    lines_svg.append(draw_attr_line(1125, 360, 40, 15, 1140, 300))
    lines_svg.append(draw_attr_line(1230, 360, 44, 15, 1210, 300))

    # ================= 2. ENTITAS MASTER & LOG PENDUKUNG =================
    # SLA_POLICIES (x=60, y=580)
    entities_svg.append(draw_entity(60, 580, "SLA_POLICIES", ew=140, eh=46))
    attrs_svg.append(draw_attr(55, 660, "id", is_pk=True, rx=32, ry=15))
    attrs_svg.append(draw_attr(135, 660, "tierName", rx=40, ry=15))
    attrs_svg.append(draw_attr(220, 660, "hours", rx=35, ry=15))
    lines_svg.append(draw_attr_line(55, 660, 32, 15, 85, 626))
    lines_svg.append(draw_attr_line(135, 660, 40, 15, 130, 626))
    lines_svg.append(draw_attr_line(220, 660, 35, 15, 175, 626))

    # INDUSTRY_SECTORS (x=370, y=620)
    entities_svg.append(draw_entity(370, 620, "INDUSTRY_SECTORS", ew=160, eh=46))
    attrs_svg.append(draw_attr(400, 695, "id", is_pk=True, rx=32, ry=15))
    attrs_svg.append(draw_attr(495, 695, "name", rx=42, ry=15))
    lines_svg.append(draw_attr_line(400, 695, 32, 15, 420, 666))
    lines_svg.append(draw_attr_line(495, 695, 42, 15, 475, 666))

    # KNOWLEDGE_BASE (x=720, y=580)
    entities_svg.append(draw_entity(720, 580, "KNOWLEDGE_BASE", ew=160, eh=46))
    attrs_svg.append(draw_attr(710, 660, "id", is_pk=True, rx=32, ry=15))
    attrs_svg.append(draw_attr(800, 660, "kbCode", rx=42, ry=15))
    attrs_svg.append(draw_attr(890, 660, "title", rx=38, ry=15))
    lines_svg.append(draw_attr_line(710, 660, 32, 15, 745, 626))
    lines_svg.append(draw_attr_line(800, 660, 42, 15, 800, 626))
    lines_svg.append(draw_attr_line(890, 660, 38, 15, 855, 626))

    # AUDIT_LOGS (x=1080, y=580)
    entities_svg.append(draw_entity(1080, 580, "AUDIT_LOGS", ew=160, eh=46))
    attrs_svg.append(draw_attr(1075, 660, "id", is_pk=True, rx=32, ry=15))
    attrs_svg.append(draw_attr(1165, 660, "action", rx=42, ry=15))
    attrs_svg.append(draw_attr(1265, 660, "timestamp", rx=44, ry=15))
    lines_svg.append(draw_attr_line(1075, 660, 32, 15, 1105, 626))
    lines_svg.append(draw_attr_line(1165, 660, 42, 15, 1165, 626))
    lines_svg.append(draw_attr_line(1265, 660, 44, 15, 1225, 626))

    # Legend
    legend_svg = '''
  <!-- Legend Notasi Chen di pojok kiri atas (y=44 s.d. 78) -->
  <g transform="translate(35, 44)">
    <rect x="0" y="0" width="460" height="34" fill="#F8FAFC" stroke="#475569" stroke-width="1.2" rx="4"/>
    <rect x="12" y="7" width="34" height="18" fill="#F1F6FC" stroke="#1E3A5F" stroke-width="1.5"/>
    <text x="53" y="20" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="600" fill="#000000">Entitas</text>
    <polygon points="112,16 121,7 130,16 121,25" fill="#FFFBEB" stroke="#92400E" stroke-width="1.5"/>
    <text x="136" y="20" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="600" fill="#000000">Relasi</text>
    <ellipse cx="195" cy="16" rx="15" ry="8" fill="#F8FAFC" stroke="#475569" stroke-width="1.4"/>
    <text x="216" y="20" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="600" fill="#000000">Atribut</text>
    <ellipse cx="282" cy="16" rx="16" ry="8" fill="#FEF2F2" stroke="#991B1B" stroke-width="1.4"/>
    <text x="282" y="19" font-family="'Segoe UI', Arial, sans-serif" font-size="7.5pt" font-weight="bold" text-decoration="underline" fill="#7F1D1D" text-anchor="middle">PK</text>
    <text x="304" y="20" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="600" fill="#000000">Primary Key</text>
  </g>'''

    header_text = "erd [package] Logical Data Model [Entity Relationship Diagram: Skema Konseptual Helpdesk GTT]"
    tab_w = 820

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  <rect width="{w}" height="{h}" fill="#ffffff"/>

  <!-- Outer EA Frame -->
  <rect x="5" y="5" width="{w-10}" height="{h-10}" fill="none" stroke="#1E3A5F" stroke-width="1.8"/>
  <path d="M 5 5 L 5 32 L {tab_w} 32 L {tab_w + 16} 20 L {tab_w + 16} 5 Z" fill="#FFFFFF" stroke="#1E3A5F" stroke-width="1.8"/>
  <text x="14" y="23" font-family="'Segoe UI', Arial, sans-serif" font-size="9pt" font-weight="bold" fill="#1E3A5F">{header_text}</text>

  {legend_svg}

  <!-- LAYER 1: Connector Lines (Underneath nodes) -->
  <g id="layer_connectors">
    {''.join(lines_svg)}
  </g>

  <!-- LAYER 2: Relation Diamonds -->
  <g id="layer_relations">
    {''.join(relations_svg)}
  </g>

  <!-- LAYER 3: Entity Rectangles -->
  <g id="layer_entities">
    {''.join(entities_svg)}
  </g>

  <!-- LAYER 4: Attribute Ellipses -->
  <g id="layer_attributes">
    {''.join(attrs_svg)}
  </g>

  <!-- LAYER 5: Cardinality Labels -->
  <g id="layer_labels">
    {''.join(labels_svg)}
  </g>

</svg>'''
    return svg

def get_deployment_diagram_svg():
    w = 1480
    h = 880

    def draw_3d_node(x, y, w_box, h_box, title, stereotype="device", d=16):
        # Isometric 3D node representation khas Enterprise Architect
        pts_top = f"{x},{y} {x+d},{y-d} {x+w_box+d},{y-d} {x+w_box},{y}"
        pts_right = f"{x+w_box},{y} {x+w_box+d},{y-d} {x+w_box+d},{y+h_box-d} {x+w_box},{y+h_box}"
        return f'''
  <g id="node_{title.replace(' ', '_')}">
    <!-- Top Face -->
    <polygon points="{pts_top}" fill="#E2E8F0" stroke="#334155" stroke-width="1.6"/>
    <!-- Right Face -->
    <polygon points="{pts_right}" fill="#CBD5E1" stroke="#334155" stroke-width="1.6"/>
    <!-- Front Face -->
    <rect x="{x}" y="{y}" width="{w_box}" height="{h_box}" fill="#F8FAFC" stroke="#334155" stroke-width="1.6"/>
    <text x="{x + 12}" y="{y + 20}" font-family="'Segoe UI', Arial" font-size="8pt" font-style="italic" fill="#475569">&lt;&lt;{stereotype}&gt;&gt;</text>
    <text x="{x + 12}" y="{y + 36}" font-family="'Segoe UI', Arial" font-size="10.5pt" font-weight="bold" fill="#0F172A">{title}</text>
  </g>'''

    def draw_component_artifact(x, y, w_box, h_box, title, stereotype="artifact"):
        return f'''
  <g>
    <rect x="{x}" y="{y}" width="{w_box}" height="{h_box}" fill="#FFFFFF" stroke="#1E3A5F" stroke-width="1.5" rx="3"/>
    <text x="{x + w_box/2}" y="{y + 16}" font-family="'Segoe UI', Arial" font-size="7.5pt" font-style="italic" fill="#64748B" text-anchor="middle">&lt;&lt;{stereotype}&gt;&gt;</text>
    <text x="{x + w_box/2}" y="{y + 32}" font-family="'Segoe UI', Arial" font-size="9pt" font-weight="bold" fill="#0F172A" text-anchor="middle">{title}</text>
  </g>'''

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "dep", "Deployment Architecture", "Deployment Diagram: Topologi Fisik &amp; Infrastruktur Sistem Helpdesk")}

  <!-- ================= NODE 1: CLIENT TIER ================= -->
  {draw_3d_node(40, 180, 280, 480, "Client Workstation / Mobile", stereotype="device")}
  <!-- Inner Execution Environment -->
  <rect x="58" y="240" width="244" height="400" fill="#F1F6FC" stroke="#1E3A5F" stroke-width="1.4" rx="4"/>
  <text x="70" y="262" font-family="'Segoe UI', Arial" font-size="8pt" font-style="italic" fill="#475569">&lt;&lt;execution environment&gt;&gt;</text>
  <text x="70" y="278" font-family="'Segoe UI', Arial" font-size="9.5pt" font-weight="bold" fill="#0F172A">Modern Web Browser</text>
  <text x="70" y="294" font-family="'Segoe UI', Arial" font-size="8pt" fill="#64748B">(Chrome, Edge, Safari)</text>

  {draw_component_artifact(70, 315, 220, 52, "Vue 3 SPA Application", "artifact")}
  {draw_component_artifact(70, 380, 220, 52, "Pinia Auth &amp; State Store", "component")}
  {draw_component_artifact(70, 445, 220, 52, "Axios REST API Client", "component")}
  {draw_component_artifact(70, 510, 220, 52, "HTML5 Canvas Compressor", "utility")}
  {draw_component_artifact(70, 575, 220, 46, "Public Tracking Portal", "view")}

  <!-- ================= NODE 2: WEB SERVER & REVERSE PROXY ================= -->
  {draw_3d_node(410, 180, 260, 480, "Web &amp; Proxy Server", stereotype="device")}
  <rect x="428" y="240" width="224" height="400" fill="#F1F6FC" stroke="#1E3A5F" stroke-width="1.4" rx="4"/>
  <text x="440" y="262" font-family="'Segoe UI', Arial" font-size="8pt" font-style="italic" fill="#475569">&lt;&lt;execution environment&gt;&gt;</text>
  <text x="440" y="278" font-family="'Segoe UI', Arial" font-size="9.5pt" font-weight="bold" fill="#0F172A">Nginx Reverse Proxy</text>
  <text x="440" y="294" font-family="'Segoe UI', Arial" font-size="8pt" fill="#64748B">(Linux Ubuntu / Debian)</text>

  {draw_component_artifact(440, 320, 200, 56, "SSL / TLS Termination\\n(HTTPS Port 443)", "security")}
  {draw_component_artifact(440, 395, 200, 56, "Proxy Pass to Node.js\\n(upstream :5000)", "proxy")}
  {draw_component_artifact(440, 470, 200, 56, "Static Asset Caching\\n(Vite Build Bundles)", "cache")}
  {draw_component_artifact(440, 545, 200, 56, "Rate Limiting &amp; DDoS Shield\\n(trust proxy enabled)", "filter")}

  <!-- ================= NODE 3: APPLICATION SERVER ================= -->
  {draw_3d_node(760, 120, 330, 580, "Application Server", stereotype="device")}
  <rect x="778" y="180" width="294" height="500" fill="#F1F6FC" stroke="#1E3A5F" stroke-width="1.4" rx="4"/>
  <text x="790" y="202" font-family="'Segoe UI', Arial" font-size="8pt" font-style="italic" fill="#475569">&lt;&lt;execution environment&gt;&gt;</text>
  <text x="790" y="218" font-family="'Segoe UI', Arial" font-size="9.5pt" font-weight="bold" fill="#0F172A">Node.js v20 LTS / Express</text>
  <text x="790" y="234" font-family="'Segoe UI', Arial" font-size="8pt" fill="#64748B">(Managed via PM2 Cluster)</text>

  {draw_component_artifact(790, 250, 270, 52, "Express REST API Server (:5000)", "artifact")}
  {draw_component_artifact(790, 315, 270, 52, "JWT &amp; RBAC Auth Middleware", "security")}
  {draw_component_artifact(790, 380, 270, 52, "SLA Calculation &amp; Breach Engine", "service")}
  {draw_component_artifact(790, 445, 270, 52, "Multer Storage Engine (Media &amp; Dokumen)", "storage")}
  {draw_component_artifact(790, 510, 270, 52, "Nodemailer Notification Gateway", "service")}
  {draw_component_artifact(790, 575, 270, 52, "Prisma ORM Database Client", "data-access")}

  <!-- ================= NODE 4: DATABASE SERVER ================= -->
  {draw_3d_node(1170, 120, 270, 340, "Database Server", stereotype="device")}
  <rect x="1188" y="180" width="234" height="260" fill="#F1F6FC" stroke="#1E3A5F" stroke-width="1.4" rx="4"/>
  <text x="1200" y="202" font-family="'Segoe UI', Arial" font-size="8pt" font-style="italic" fill="#475569">&lt;&lt;execution environment&gt;&gt;</text>
  <text x="1200" y="218" font-family="'Segoe UI', Arial" font-size="9.5pt" font-weight="bold" fill="#0F172A">MySQL 8.0 Enterprise</text>
  <text x="1200" y="234" font-family="'Segoe UI', Arial" font-size="8pt" fill="#64748B">(InnoDB Engine :3306)</text>

  {draw_component_artifact(1200, 255, 210, 52, "ticketing_db Relational Data", "database")}
  {draw_component_artifact(1200, 320, 210, 52, "B-Tree Foreign Keys &amp; Indexes", "index")}
  {draw_component_artifact(1200, 385, 210, 46, "Automated Backup &amp; Binlog", "backup")}

  <!-- ================= NODE 5: EXTERNAL SERVICES ================= -->
  {draw_3d_node(1170, 520, 270, 200, "External SMTP Mail Server", stereotype="external-system")}
  <rect x="1188" y="580" width="234" height="120" fill="#F1F6FC" stroke="#1E3A5F" stroke-width="1.4" rx="4"/>
  <text x="1200" y="602" font-family="'Segoe UI', Arial" font-size="8pt" font-style="italic" fill="#475569">&lt;&lt;protocol&gt;&gt;</text>
  <text x="1200" y="618" font-family="'Segoe UI', Arial" font-size="9.5pt" font-weight="bold" fill="#0F172A">SMTP / STARTTLS</text>
  <text x="1200" y="634" font-family="'Segoe UI', Arial" font-size="8pt" fill="#64748B">(Port 465 / 587 Outbound)</text>
  {draw_component_artifact(1200, 646, 210, 44, "Corporate / Gmail Gateway", "service")}

  <!-- ================= COMMUNICATION PROTOCOLS ================= -->
  <!-- Client to Nginx -->
  <line x1="320" y1="420" x2="410" y2="420" stroke="#1E3A5F" stroke-width="2.0"/>
  <rect x="330" y="398" width="70" height="20" fill="#ffffff" stroke="#64748B" stroke-width="0.9" rx="2"/>
  <text x="365" y="412" font-family="'Segoe UI', Arial" font-size="7.5pt" font-weight="bold" fill="#0F172A" text-anchor="middle">HTTPS: 443</text>

  <!-- Nginx to Node.js -->
  <line x1="670" y1="420" x2="760" y2="420" stroke="#1E3A5F" stroke-width="2.0"/>
  <rect x="680" y="398" width="70" height="20" fill="#ffffff" stroke="#64748B" stroke-width="0.9" rx="2"/>
  <text x="715" y="412" font-family="'Segoe UI', Arial" font-size="7.5pt" font-weight="bold" fill="#0F172A" text-anchor="middle">TCP: 5000</text>

  <!-- Node.js to MySQL -->
  <path d="M 1090 280 L 1170 280" fill="none" stroke="#1E3A5F" stroke-width="2.0"/>
  <rect x="1098" y="258" width="65" height="20" fill="#ffffff" stroke="#64748B" stroke-width="0.9" rx="2"/>
  <text x="1130" y="272" font-family="'Segoe UI', Arial" font-size="7.5pt" font-weight="bold" fill="#0F172A" text-anchor="middle">TCP: 3306</text>

  <!-- Node.js to SMTP -->
  <path d="M 1090 600 L 1170 600" fill="none" stroke="#1E3A5F" stroke-width="2.0"/>
  <rect x="1095" y="578" width="70" height="20" fill="#ffffff" stroke="#64748B" stroke-width="0.9" rx="2"/>
  <text x="1130" y="592" font-family="'Segoe UI', Arial" font-size="7.5pt" font-weight="bold" fill="#0F172A" text-anchor="middle">SMTP: 587</text>

</svg>'''
    return svg

# ==============================================================================
# 8. BATCH RENDERER PIPELINE (HEADLESS CHROME HIGH-RES PNG)
# ==============================================================================

def render_diagrams(filter_names=None):
    import sys, shutil
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    docs_dir = os.path.join(base_dir, "docs")
    brain_dir = r"C:\Users\wizfi\.gemini\antigravity\brain\4754743c-bda6-4c0d-82ac-ea438e8b5fc6\diagrams"
    os.makedirs(brain_dir, exist_ok=True)

    chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
    if not os.path.exists(chrome_path):
        chrome_path = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

    print(f"Menggunakan Browser Engine: {chrome_path}")

    diagram_list = [
        # (group_folder, filename, svg_str, win_w, win_h)
        ("01_use_case", "use_case_diagram.png", get_updated_use_case_svg(), 1580, 1130),
        ("02_activity", "activity_diagram_sistem_usulan.png", get_activity_diagram_sistem_usulan_svg(), 1490, 1140),
        ("02_activity", "activity_diagram_login.png", get_activity_login_svg(), 1240, 960),
        ("02_activity", "activity_diagram_kelola_pengguna.png", get_activity_kelola_pengguna_svg(), 1240, 960),
        ("02_activity", "activity_diagram_customer_sla.png", get_activity_customer_sla_svg(), 1240, 960),
        ("02_activity", "activity_diagram_penanganan_tiket.png", get_activity_penanganan_tiket_svg(), 1390, 1090),
        ("02_activity", "activity_diagram_dashboard_sla.png", get_activity_dashboard_sla_svg(), 1240, 960),
        ("02_activity", "activity_diagram_konfigurasi_smtp.png", get_activity_konfigurasi_smtp_svg(), 1240, 960),
        ("02_activity", "activity_diagram_export_laporan.png", get_activity_export_laporan_svg(), 1240, 960),
        ("02_activity", "activity_diagram_monitoring_customer.png", get_activity_monitoring_customer_svg(), 1240, 960),
        ("02_activity", "activity_diagram_knowledge_base.png", get_activity_knowledge_base_svg(), 1240, 960),
        ("03_sequence", "sequence_diagram_login.png", get_sequence_login_svg(), 1460, 860),
        ("03_sequence", "sequence_diagram_kelola_pengguna.png", get_sequence_kelola_pengguna_svg(), 1460, 860),
        ("03_sequence", "sequence_diagram_customer_sla.png", get_sequence_customer_sla_svg(), 1460, 860),
        ("03_sequence", "sequence_diagram_penanganan_tiket.png", get_sequence_penanganan_tiket_svg(), 1760, 1080),
        ("03_sequence", "sequence_diagram_dashboard_sla.png", get_sequence_dashboard_sla_svg(), 1540, 860),
        ("03_sequence", "sequence_diagram_konfigurasi_smtp.png", get_sequence_konfigurasi_smtp_svg(), 1460, 860),
        ("03_sequence", "sequence_diagram_export_laporan.png", get_sequence_export_laporan_svg(), 1460, 860),
        ("03_sequence", "sequence_diagram_monitoring_customer.png", get_sequence_monitoring_customer_svg(), 1460, 860),
        ("03_sequence", "sequence_diagram_knowledge_base.png", get_sequence_knowledge_base_svg(), 1460, 860),
        ("04_class", "class_diagram.png", get_class_diagram_svg(), 1900, 1240),
        ("05_database", "diagram_normalisasi.png", get_diagram_normalisasi_svg(), 1440, 710),
        ("05_database", "erd_diagram.png", get_erd_diagram_svg(), 1460, 860),
        ("05_database", "relasi_tabel_diagram.png", get_relasi_tabel_diagram_svg(), 1420, 920),
        # Deployment Diagram omitted as per user request
    ]

    for group_folder, filename, svg_content, win_w, win_h in diagram_list:
        if filter_names and filename not in filter_names:
            continue

        target_dir = os.path.join(docs_dir, "diagrams", group_folder)
        os.makedirs(target_dir, exist_ok=True)
        target_png = os.path.join(target_dir, filename)
        temp_html = os.path.join(target_dir, f"temp_{filename}.html")
        temp_shot = os.path.join(target_dir, f"temp_{filename}.png")

        html_page = f"""<!DOCTYPE html>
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
{svg_content}
</body>
</html>"""

        with open(temp_html, "w", encoding="utf-8") as f:
            f.write(html_page)

        print(f"Rendering {filename} ({win_w}x{win_h})...")
        cmd = [
            chrome_path,
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            "--hide-scrollbars",
            "--force-device-scale-factor=3",
            f"--window-size={win_w + 100},{win_h + 100}",
            f"--screenshot={temp_shot}",
            temp_html
        ]

        subprocess.run(cmd, capture_output=True, text=True, timeout=35)

        if os.path.exists(temp_shot):
            im = Image.open(temp_shot).convert("RGB")
            bg = Image.new("RGB", im.size, (255, 255, 255))
            diff = ImageChops.difference(im, bg)
            bbox = diff.getbbox()
            if bbox:
                pad = 18
                box = (
                    max(0, bbox[0] - pad),
                    max(0, bbox[1] - pad),
                    min(im.size[0], bbox[2] + pad),
                    min(im.size[1], bbox[3] + pad)
                )
                cropped = im.crop(box)
                cropped.save(target_png, "PNG", quality=98)
                brain_png = os.path.join(brain_dir, filename)
                shutil.copy2(target_png, brain_png)
                print(f" -> Berhasil: {target_png} ({cropped.size[0]}x{cropped.size[1]} px)")
            else:
                im.save(target_png, "PNG")
                shutil.copy2(target_png, os.path.join(brain_dir, filename))
            
            # Clean up temp files
            try:
                os.remove(temp_shot)
                os.remove(temp_html)
            except Exception:
                pass
        else:
            print(f" [GAGAL] Render screenshot tidak ditemukan untuk {filename}")

if __name__ == "__main__":
    import sys
    filters = sys.argv[1:] if len(sys.argv) > 1 else None
    render_diagrams(filters)
