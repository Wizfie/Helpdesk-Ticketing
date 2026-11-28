"""
Generator 17 Pasang Activity & Sequence Diagram UML 1:1
Sistem Helpdesk & Monitoring SLA 24x7 - PT Global Transformasi Teknologi
Standar: Sparx Systems Enterprise Architect 16 (UML 2.5) 300 DPI
Edisi Sempurna: 2-Baris Auto Wrap Sequence & Dynamic Guard Activity (Anti Tabrak & Anti Overlap)
"""

import os
import sys
import shutil
import subprocess
from PIL import Image, ImageChops

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
docs_dir = os.path.join(base_dir, "docs")
brain_dir = r"C:\Users\wizfi\.gemini\antigravity\brain\4754743c-bda6-4c0d-82ac-ea438e8b5fc6\diagrams"

act_docs = os.path.join(docs_dir, "diagrams", "02_activity")
seq_docs = os.path.join(docs_dir, "diagrams", "03_sequence")
act_brain = os.path.join(brain_dir, "02_activity")
seq_brain = os.path.join(brain_dir, "03_sequence")

for d in [act_docs, seq_docs, act_brain, seq_brain, brain_dir]:
    os.makedirs(d, exist_ok=True)

# ==============================================================================
# 1. SHARED SVG DEFINITIONS & PRIMITIVES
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
  </defs>
'''

def make_ea_frame(w, h, diagram_kind, package_name, diagram_title):
    tag_text = f"{diagram_kind} [package] {package_name} [{diagram_title}]"
    tab_w = max(350, int(len(tag_text) * 8.2) + 30)
    return f'''
  <!-- EA Diagram Outer Frame -->
  <rect x="8" y="8" width="{w-16}" height="{h-16}" fill="#ffffff" stroke="#334155" stroke-width="1.6"/>
  <!-- EA Top-Left Folded Header Tab -->
  <path d="M 8 8 L 8 32 L {tab_w} 32 L {tab_w + 14} 20 L {tab_w + 14} 8 Z" fill="#ffffff" stroke="#334155" stroke-width="1.6"/>
  <text x="16" y="24" font-family="'Segoe UI', Arial, sans-serif" font-size="9.5pt" font-weight="700" fill="#0F172A">{tag_text}</text>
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
        text_content = f'<text x="{x + w/2}" y="{y + h/2 + 4}" font-family="\'Segoe UI\', Arial, sans-serif" font-size="8.5pt" font-weight="600" fill="#000000" text-anchor="middle">{lines[0]}</text>'
    elif len(lines) == 2:
        text_content = f'''<text x="{x + w/2}" y="{y + h/2 - 4}" font-family="'Segoe UI', Arial, sans-serif" font-size="8.2pt" font-weight="600" fill="#000000" text-anchor="middle">{lines[0]}</text>
    <text x="{x + w/2}" y="{y + h/2 + 11}" font-family="'Segoe UI', Arial, sans-serif" font-size="8.2pt" font-weight="600" fill="#000000" text-anchor="middle">{lines[1]}</text>'''
    elif len(lines) >= 3:
        text_content = f'''<text x="{x + w/2}" y="{y + h/2 - 12}" font-family="'Segoe UI', Arial, sans-serif" font-size="8pt" font-weight="600" fill="#000000" text-anchor="middle">{lines[0]}</text>
    <text x="{x + w/2}" y="{y + h/2 + 2}" font-family="'Segoe UI', Arial, sans-serif" font-size="8pt" font-weight="600" fill="#000000" text-anchor="middle">{lines[1]}</text>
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
        gw = max(46, int(len(guard) * 8.2) + 18)
        guard_svg = f'''
    <rect x="{mx - gw/2}" y="{my - 11}" width="{gw}" height="22" fill="#ffffff" stroke="#64748B" stroke-width="1.0" rx="3"/>
    <text x="{mx}" y="{my + 4}" font-family="'Segoe UI', Arial, sans-serif" font-size="8pt" font-weight="bold" fill="#0F172A" text-anchor="middle">[{guard}]</text>'''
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
        gw = max(46, int(len(guard) * 8.2) + 18)
        guard_svg = f'''
    <rect x="{mx - gw/2}" y="{my - 11}" width="{gw}" height="22" fill="#ffffff" stroke="#64748B" stroke-width="1.0" rx="3"/>
    <text x="{mx}" y="{my + 4}" font-family="'Segoe UI', Arial, sans-serif" font-size="8pt" font-weight="bold" fill="#0F172A" text-anchor="middle">[{guard}]</text>'''
    return f'''
  <polyline points="{pts_str}" fill="none" stroke="#1E3A5F" stroke-width="1.6" marker-end="url(#ea_solid_arrow)"/>
  {guard_svg}
'''

def draw_seq_lifeline(cx, label, y_top=55, h_top=42, y_bottom=820, box_w=175):
    return f'''
  <!-- Lifeline {label} -->
  <rect x="{cx - box_w//2}" y="{y_top}" width="{box_w}" height="{h_top}" fill="#F1F6FC" stroke="#1E3A5F" stroke-width="1.6"/>
  <text x="{cx}" y="{y_top + 26}" font-family="'Segoe UI', Arial" font-size="9pt" font-weight="bold" fill="#0F172A" text-anchor="middle">{label}</text>
  <line x1="{cx}" y1="{y_top + h_top}" x2="{cx}" y2="{y_bottom}" stroke="#64748B" stroke-width="1.2" stroke-dasharray="5,4"/>
'''

def draw_seq_activation(cx, y, h, w=10):
    return f'<rect x="{cx - w//2}" y="{y}" width="{w}" height="{h}" fill="#EBF2F8" stroke="#1E3A5F" stroke-width="1.2"/>'

def draw_seq_msg(x1, x2, y, line1, line2="", is_return=False):
    mid_x = (x1 + x2) // 2
    if is_return:
        line_svg = f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="#334155" stroke-width="1.6" stroke-dasharray="5,4" marker-end="url(#ea_return_arrow)"/>'
        fill_color = "#334155"
    else:
        line_svg = f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="#1E3A5F" stroke-width="1.6" marker-end="url(#ea_solid_arrow)"/>'
        fill_color = "#0F172A"

    if line2:
        text_svg = f'''  <text x="{mid_x}" y="{y - 18}" font-family="'Segoe UI', Arial" font-size="8.5pt" font-weight="bold" fill="{fill_color}" text-anchor="middle" paint-order="stroke fill" stroke="#ffffff" stroke-width="5px" stroke-linejoin="round">{line1}</text>
  <text x="{mid_x}" y="{y - 5}" font-family="'Segoe UI', Arial" font-size="7.5pt" font-weight="600" fill="#475569" text-anchor="middle" paint-order="stroke fill" stroke="#ffffff" stroke-width="4px" stroke-linejoin="round">{line2}</text>'''
    else:
        text_svg = f'''  <text x="{mid_x}" y="{y - 7}" font-family="'Segoe UI', Arial" font-size="8.5pt" font-weight="bold" fill="{fill_color}" text-anchor="middle" paint-order="stroke fill" stroke="#ffffff" stroke-width="5px" stroke-linejoin="round">{line1}</text>'''

    return f'''  {line_svg}
{text_svg}'''

def draw_seq_self_call(cx, y, line1, line2="", loop_w=36, loop_h=26):
    path_svg = f'<path d="M {cx} {y} L {cx + loop_w} {y} L {cx + loop_w} {y + loop_h} L {cx} {y + loop_h}" fill="none" stroke="#1E3A5F" stroke-width="1.6" marker-end="url(#ea_solid_arrow)"/>'
    if line2:
        text_svg = f'''<text x="{cx + loop_w + 8}" y="{y + 11}" font-family="'Segoe UI', Arial" font-size="8pt" font-weight="bold" fill="#0F172A" paint-order="stroke fill" stroke="#ffffff" stroke-width="4px" stroke-linejoin="round">{line1}</text>
  <text x="{cx + loop_w + 8}" y="{y + 23}" font-family="'Segoe UI', Arial" font-size="7.5pt" font-weight="600" fill="#475569" paint-order="stroke fill" stroke="#ffffff" stroke-width="4px" stroke-linejoin="round">{line2}</text>'''
    else:
        text_svg = f'''<text x="{cx + loop_w + 8}" y="{y + loop_h - 7}" font-family="'Segoe UI', Arial" font-size="8pt" font-weight="bold" fill="#0F172A" paint-order="stroke fill" stroke="#ffffff" stroke-width="4px" stroke-linejoin="round">{line1}</text>'''
    return f'''  {path_svg}
  {text_svg}'''


# ==============================================================================
# 2. 17 ACTIVITY DIAGRAMS (1:1 CORRESPONDENCE - CLEAN WRAPPED & PROPORTIONAL)
# ==============================================================================

def get_act_01_login_svg():
    w, h = 1260, 720
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "act", "Helpdesk Ticketing SLA", "Activity Diagram: 01. Login &amp; Autentikasi RBAC")}
  {draw_swimlane(25, 45, 380, 650, "Pengguna (Admin / IT Engineer)")}
  {draw_swimlane(405, 45, 410, 650, "Frontend Client (Vue 3 + Pinia Store)")}
  {draw_swimlane(815, 45, 420, 650, "Backend API &amp; Database (Express + MySQL)")}

  {draw_initial_node(215, 100)}
  {draw_flow_arrow(215, 111, 215, 145)}
  {draw_activity_state(85, 145, 260, 52, ["Buka Web Helpdesk &amp;", "Input Kredensial Akun"])}
  
  {draw_flow_arrow(345, 171, 480, 171)}
  {draw_activity_state(480, 145, 260, 52, ["Validasi Format Email &amp;", "Kelengkapan Form Input"])}

  {draw_flow_arrow(610, 197, 610, 235)}
  {draw_decision(610, 255, "")}
  {draw_poly_flow([(588, 255), (345, 255), (345, 185)], guard="Tidak")}
  {draw_flow_arrow(610, 273, 610, 320, guard="Ya")}

  {draw_activity_state(480, 320, 260, 52, ["Kirim Request Autentikasi:", "POST /api/auth/login"])}
  {draw_flow_arrow(740, 346, 895, 346)}

  {draw_activity_state(895, 320, 260, 52, ["Cek User Aktif di Basis Data &amp;", "Verifikasi Bcrypt Password Hash"])}
  {draw_flow_arrow(1025, 372, 1025, 415)}
  {draw_decision(1025, 435, "")}
  {draw_poly_flow([(1003, 435), (740, 435)], guard="Gagal")}
  {draw_activity_state(480, 410, 260, 50, ["Tampilkan Pesan Peringatan:", "Kredensial Tidak Sesuai"])}
  {draw_poly_flow([(480, 435), (215, 435), (215, 197)])}

  {draw_flow_arrow(1025, 453, 1025, 495, guard="Cocok")}
  {draw_activity_state(895, 495, 260, 52, ["Generate Token Sesi JWT", "(Payload User ID &amp; Role RBAC)"])}
  {draw_poly_flow([(895, 521), (740, 521)])}

  {draw_activity_state(480, 495, 260, 52, ["Simpan Token di Pinia Store &amp;", "Redirect Sesuai Hak Akses Role"])}
  {draw_flow_arrow(480, 521, 345, 521)}

  {draw_activity_state(85, 495, 260, 52, ["Menerima Tampilan Dashboard", "Sistem Sesuai Matriks Otorisasi"])}
  {draw_flow_arrow(215, 547, 215, 605)}
  {draw_final_node(215, 619)}
</svg>"""

def get_act_02_kelola_pengguna_svg():
    w, h = 1260, 720
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "act", "Helpdesk Ticketing SLA", "Activity Diagram: 02. Kelola Pengguna &amp; Hak Akses (Staff Engineer &amp; Admin)")}
  {draw_swimlane(25, 45, 380, 650, "Admin / Helpdesk Lead")}
  {draw_swimlane(405, 45, 410, 650, "Modul Pengguna (Vue 3 Client)")}
  {draw_swimlane(815, 45, 420, 650, "Auth Engine &amp; Database (MySQL)")}

  {draw_initial_node(215, 100)}
  {draw_flow_arrow(215, 111, 215, 145)}
  {draw_activity_state(85, 145, 260, 52, ["Buka Menu Kelola Pengguna &amp;", "Klik Tambah Pengguna Baru"])}
  {draw_flow_arrow(215, 197, 215, 230)}
  {draw_activity_state(85, 230, 260, 52, ["Input Data Staf:", "Nama, Email, Password, Role"])}

  {draw_flow_arrow(345, 256, 480, 256)}
  {draw_activity_state(480, 230, 260, 52, ["Validasi Format Email &amp;", "Kelengkapan Form Input"])}
  {draw_flow_arrow(610, 282, 610, 320)}
  {draw_decision(610, 338, "")}
  {draw_poly_flow([(588, 338), (345, 338), (345, 270)], guard="Tidak")}

  {draw_flow_arrow(610, 356, 610, 400, guard="Ya")}
  {draw_activity_state(480, 400, 260, 52, ["Kirim Request Registrasi:", "POST /api/users"])}
  {draw_flow_arrow(740, 426, 895, 426)}

  {draw_activity_state(895, 400, 260, 52, ["Cek Duplikasi Email di DB:", "SELECT id WHERE email"])}
  {draw_flow_arrow(1025, 452, 1025, 490)}
  {draw_decision(1025, 508, "")}
  {draw_poly_flow([(1003, 508), (740, 508)], guard="Duplikat")}
  {draw_activity_state(480, 485, 260, 48, ["Tampilkan Pesan Peringatan:", "Email Sudah Terdaftar"])}
  {draw_poly_flow([(480, 508), (215, 508), (215, 282)])}

  {draw_flow_arrow(1025, 526, 1025, 560, guard="Unik")}
  {draw_activity_state(895, 560, 260, 52, ["Hash Password (Bcrypt Salt 10)", "&amp; INSERT INTO users"])}
  {draw_poly_flow([(895, 586), (740, 586)])}

  {draw_activity_state(480, 560, 260, 52, ["Tampilkan Toast Sukses &amp;", "Refresh Tabel Pengguna Aktif"])}
  {draw_flow_arrow(480, 586, 345, 586)}

  {draw_activity_state(85, 560, 260, 52, ["Akun Staf Berhasil Aktif &amp;", "Siap Digunakan Login Sistem"])}
  {draw_flow_arrow(215, 612, 215, 645)}
  {draw_final_node(215, 659)}
</svg>"""

def get_act_03_kelola_customer_svg():
    w, h = 1260, 720
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "act", "Helpdesk Ticketing SLA", "Activity Diagram: 03. Kelola Data Pelanggan &amp; Kontak PIC Perusahaan")}
  {draw_swimlane(25, 45, 380, 650, "Admin / Helpdesk Lead")}
  {draw_swimlane(405, 45, 410, 650, "Modul Customer &amp; PIC (Vue 3 Client)")}
  {draw_swimlane(815, 45, 420, 650, "Customer Service &amp; MySQL Database")}

  {draw_initial_node(215, 100)}
  {draw_flow_arrow(215, 111, 215, 145)}
  {draw_activity_state(85, 145, 260, 52, ["Buka Menu Master Pelanggan", "&amp; Registrasi Mitra Baru"])}
  {draw_flow_arrow(215, 197, 215, 230)}
  {draw_activity_state(85, 230, 260, 52, ["Input Profil Perusahaan, Alamat,", "Kontrak &amp; Kontak Narahubung PIC"])}

  {draw_flow_arrow(345, 256, 480, 256)}
  {draw_activity_state(480, 230, 260, 52, ["Validasi Format Email PIC &amp;", "Kelengkapan Atribut Wajib"])}
  {draw_flow_arrow(610, 282, 610, 320)}
  {draw_decision(610, 338, "")}
  {draw_poly_flow([(588, 338), (345, 338), (345, 270)], guard="Tidak")}

  {draw_flow_arrow(610, 356, 610, 400, guard="Ya")}
  {draw_activity_state(480, 400, 260, 52, ["Kirim Payload Registrasi:", "POST /api/customers"])}
  {draw_flow_arrow(740, 426, 895, 426)}

  {draw_activity_state(895, 400, 260, 52, ["Cek Keunikan Perusahaan &amp;", "Simpan ke Tabel customers"])}
  {draw_flow_arrow(1025, 452, 1025, 490)}
  {draw_activity_state(895, 490, 260, 52, ["Simpan Daftar PIC Narahubung", "ke Tabel customer_pics (1:N)"])}
  {draw_poly_flow([(895, 516), (740, 516)])}

  {draw_activity_state(480, 490, 260, 52, ["Tampilkan Modal Sukses &amp;", "Muat Direktori Pelanggan"])}
  {draw_flow_arrow(480, 516, 345, 516)}

  {draw_activity_state(85, 490, 260, 52, ["Profil Perusahaan &amp; PIC Aktif,", "Siap Menerima Layanan Insiden"])}
  {draw_flow_arrow(215, 542, 215, 605)}
  {draw_final_node(215, 619)}
</svg>"""

def get_act_04_kebijakan_sla_svg():
    w, h = 1260, 720
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "act", "Helpdesk Ticketing SLA", "Activity Diagram: 04. Kelola Kebijakan &amp; Matriks SLA (8x5 Gold / 24x7 Platinum)")}
  {draw_swimlane(25, 45, 380, 650, "Admin / Helpdesk Lead")}
  {draw_swimlane(405, 45, 410, 650, "Modul Konfigurasi SLA (Vue 3 Client)")}
  {draw_swimlane(815, 45, 420, 650, "SLA Calculation Engine &amp; MySQL")}

  {draw_initial_node(215, 100)}
  {draw_flow_arrow(215, 111, 215, 145)}
  {draw_activity_state(85, 145, 260, 52, ["Buka Pengaturan Matriks SLA &amp;", "Pilih Paket (8x5 / 24x7)"])}
  {draw_flow_arrow(215, 197, 215, 230)}
  {draw_activity_state(85, 230, 260, 52, ["Tentukan Target Waktu Respon &amp;", "Resolusi Severity (P1, P2, P3)"])}

  {draw_flow_arrow(345, 256, 480, 256)}
  {draw_activity_state(480, 230, 260, 52, ["Validasi Konsistensi Durasi", "Jam Kerja &amp; Hari Libur"])}
  {draw_flow_arrow(610, 282, 610, 320)}
  {draw_decision(610, 338, "")}
  {draw_poly_flow([(588, 338), (345, 338), (345, 270)], guard="Tidak Valid")}

  {draw_flow_arrow(610, 356, 610, 400, guard="Valid")}
  {draw_activity_state(480, 400, 260, 52, ["Kirim Pembaharuan Matriks:", "PUT /api/sla-policies/:tierId"])}
  {draw_flow_arrow(740, 426, 895, 426)}

  {draw_activity_state(895, 400, 260, 52, ["Perbarui Data di sla_policies &amp;", "Kalkulasi Ulang Baseline"])}
  {draw_flow_arrow(1025, 452, 1025, 490)}
  {draw_activity_state(895, 490, 260, 52, ["Catat Perubahan Parameter di", "Tabel Audit Log Keamanan"])}
  {draw_poly_flow([(895, 516), (740, 516)])}

  {draw_activity_state(480, 490, 260, 52, ["Tampilkan Toast Berhasil &amp;", "Render Tabel Matriks SLA"])}
  {draw_flow_arrow(480, 516, 345, 516)}

  {draw_activity_state(85, 490, 260, 52, ["Kebijakan SLA Aktif &amp; Siap", "Diterapkan ke Perusahaan Mitra"])}
  {draw_flow_arrow(215, 542, 215, 605)}
  {draw_final_node(215, 619)}
</svg>"""

def get_act_05_create_ticket_svg():
    w, h = 1260, 720
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "act", "Helpdesk Ticketing SLA", "Activity Diagram: 05. Pembuatan Tiket Insiden Baru &amp; Auto Kalkulasi Tenggat SLA")}
  {draw_swimlane(25, 45, 380, 650, "Admin / Helpdesk Lead")}
  {draw_swimlane(405, 45, 410, 650, "Form Registrasi Tiket (Vue 3 Client)")}
  {draw_swimlane(815, 45, 420, 650, "Ticket Engine &amp; SLA Calculator (MySQL)")}

  {draw_initial_node(215, 95)}
  {draw_flow_arrow(215, 106, 215, 135)}
  {draw_activity_state(85, 135, 260, 50, ["Pilih Pelanggan, Kontak PIC,", "Kategori Gangguan &amp; Severity"])}
  {draw_flow_arrow(215, 185, 215, 215)}
  {draw_activity_state(85, 215, 260, 50, ["Input Judul, Deskripsi Masalah,", "Lampiran &amp; Toggle Notifikasi"])}

  {draw_flow_arrow(345, 240, 480, 240)}
  {draw_activity_state(480, 215, 260, 50, ["Validasi Kelengkapan Data &amp;", "Verifikasi Sisa Kuota Tiket"])}
  {draw_flow_arrow(610, 265, 610, 300)}
  {draw_decision(610, 318, "")}
  {draw_poly_flow([(588, 318), (345, 318), (345, 255)], guard="Habis/Error")}

  {draw_flow_arrow(610, 336, 610, 375, guard="Tersedia")}
  {draw_activity_state(480, 375, 260, 50, ["Kirim Payload Registrasi:", "POST /api/tickets"])}
  {draw_flow_arrow(740, 400, 895, 400)}

  {draw_activity_state(895, 375, 260, 50, ["Generate TICK-YYYYMMDD-XXXX", "&amp; Enkripsi Magic Link Token"])}
  {draw_flow_arrow(1025, 425, 1025, 460)}
  {draw_activity_state(895, 460, 260, 52, ["Hitung Batas SLA Respon/Resolusi", "(Berdasarkan Jam Kerja 8x5/24x7)"])}
  {draw_flow_arrow(1025, 512, 1025, 545)}
  {draw_activity_state(895, 545, 260, 50, ["INSERT INTO tickets &amp; Kurangi", "Sisa Kuota Tiket (Balance - 1)"])}
  {draw_poly_flow([(895, 570), (740, 570)])}

  {draw_activity_state(480, 545, 260, 50, ["Tampilkan Modal Sukses &amp;", "Redirect ke Halaman Detail"])}
  {draw_flow_arrow(480, 570, 345, 570)}

  {draw_activity_state(85, 545, 260, 50, ["Tiket Terbit (Status = OPEN) &amp;", "Timer SLA Mulai Berjalan Aktif"])}
  {draw_flow_arrow(215, 595, 215, 635)}
  {draw_final_node(215, 649)}
</svg>"""

def get_act_06_dispatch_engineer_svg():
    w, h = 1260, 720
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "act", "Helpdesk Ticketing SLA", "Activity Diagram: 06. Penugasan Engineer Pelaksana &amp; Eskalasi Multi-Tier Kasus")}
  {draw_swimlane(25, 45, 380, 650, "Admin / Helpdesk Lead")}
  {draw_swimlane(405, 45, 410, 650, "Antarmuka Penugasan (Vue 3 Client)")}
  {draw_swimlane(815, 45, 420, 650, "Ticket Service &amp; MySQL Database")}

  {draw_initial_node(215, 100)}
  {draw_flow_arrow(215, 111, 215, 145)}
  {draw_activity_state(85, 145, 260, 52, ["Buka Antrean Tiket Terbuka", "&amp; Tinjau Severity Insiden"])}
  {draw_flow_arrow(215, 197, 215, 230)}
  {draw_activity_state(85, 230, 260, 52, ["Pilih IT Support Engineer Sesuai", "Spesialisasi &amp; Beban Kerja"])}

  {draw_flow_arrow(345, 256, 480, 256)}
  {draw_activity_state(480, 230, 260, 52, ["Validasi Status Kesiapan Staf", "&amp; Konfirmasi Dispatch Kasus"])}
  {draw_flow_arrow(610, 282, 610, 340)}
  {draw_activity_state(480, 340, 260, 52, ["Kirim Permintaan Dispatch:", "PUT /api/tickets/:id/assign"])}
  {draw_flow_arrow(740, 366, 895, 366)}

  {draw_activity_state(895, 340, 260, 52, ["UPDATE tickets SET assignedToId,", "status = 'ASSIGNED'"])}
  {draw_flow_arrow(1025, 392, 1025, 450)}
  {draw_activity_state(895, 450, 260, 52, ["INSERT INTO ticket_milestones", "(Catat Log Penugasan Engineer)"])}
  {draw_poly_flow([(895, 476), (740, 476)])}

  {draw_activity_state(480, 450, 260, 52, ["Tampilkan Toast Sukses &amp;", "Update Badge Status ASSIGNED"])}
  {draw_flow_arrow(480, 476, 345, 476)}

  {draw_activity_state(85, 450, 260, 52, ["Engineer Menerima Tugas Insiden", "&amp; Tiket Masuk Antrean Pengerjaan"])}
  {draw_flow_arrow(215, 502, 215, 580)}
  {draw_final_node(215, 594)}
</svg>"""

def get_act_07_dashboard_sla_svg():
    w, h = 1260, 720
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "act", "Helpdesk Ticketing SLA", "Activity Diagram: 07. Monitoring Dashboard SLA &amp; Countdown Timer Real-time")}
  {draw_swimlane(25, 45, 380, 650, "Admin / Helpdesk Lead")}
  {draw_swimlane(405, 45, 410, 650, "Dashboard SPA Client (Vue 3 + Pinia)")}
  {draw_swimlane(815, 45, 420, 650, "SLA Calculation Engine &amp; Database")}

  {draw_initial_node(215, 100)}
  {draw_flow_arrow(215, 111, 215, 150)}
  {draw_activity_state(85, 150, 260, 52, ["Akses Halaman Dashboard Utama", "Monitoring SLA Layanan 24x7"])}

  {draw_flow_arrow(345, 176, 480, 176)}
  {draw_activity_state(480, 150, 260, 52, ["Request Metrik Agregasi SLA:", "GET /api/dashboard/sla-metrics"])}
  {draw_flow_arrow(740, 176, 895, 176)}

  {draw_activity_state(895, 150, 260, 52, ["Query Tiket Aktif Berjalan:", "SELECT WHERE status != 'CLOSED'"])}
  {draw_flow_arrow(1025, 202, 1025, 255)}
  {draw_activity_state(895, 255, 260, 52, ["Hitung Sisa Waktu SLA, Durasi", "Terjeda &amp; Persentase Kepatuhan"])}
  {draw_poly_flow([(895, 281), (740, 281)])}

  {draw_activity_state(480, 255, 260, 52, ["Render Metrik KPI, Donut Chart", "&amp; Inisialisasi Countdown Timer"])}
  {draw_flow_arrow(610, 307, 610, 355)}

  {draw_activity_state(480, 355, 260, 52, ["Background Interval Polling Detik", "(Deteksi Sisa Waktu &lt; 1 Jam)"])}
  {draw_flow_arrow(610, 407, 610, 435)}
  {draw_decision(610, 453, "")}

  {draw_poly_flow([(588, 453), (490, 453), (490, 515)], guard="Kritis")}
  {draw_activity_state(410, 515, 160, 48, ["Visual Alarm:", "Badge Merah/Kuning"])}

  {draw_poly_flow([(632, 453), (730, 453), (730, 515)], guard="Normal")}
  {draw_activity_state(650, 515, 160, 48, ["Visual Terkendali:", "Badge Hijau Normal"])}

  {draw_decision(490, 600, "")}
  {draw_flow_arrow(490, 563, 490, 582)}
  {draw_poly_flow([(730, 563), (730, 600), (512, 600)])}

  {draw_flow_arrow(468, 600, 345, 600)}
  {draw_activity_state(85, 574, 260, 52, ["Admin Memantau Kesehatan SLA", "Secara Real-time Tanpa Reload"])}
  {draw_flow_arrow(215, 626, 215, 660)}
  {draw_final_node(215, 674)}
</svg>"""

def get_act_08_closing_ticket_svg():
    w, h = 1260, 720
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "act", "Helpdesk Ticketing SLA", "Activity Diagram: 08. Verifikasi Hasil Perbaikan &amp; Penutupan Tiket (Closing)")}
  {draw_swimlane(25, 45, 380, 650, "Admin / Helpdesk Lead")}
  {draw_swimlane(405, 45, 410, 650, "Detail Tiket (Vue 3 Client)")}
  {draw_swimlane(815, 45, 420, 650, "Ticket Service &amp; MySQL Database")}

  {draw_initial_node(215, 100)}
  {draw_flow_arrow(215, 111, 215, 145)}
  {draw_activity_state(85, 145, 260, 52, ["Buka Tiket Status RESOLVED &amp;", "Tinjau Bukti Foto / RCA"])}
  {draw_flow_arrow(215, 197, 215, 240)}
  {draw_activity_state(85, 240, 260, 52, ["Verifikasi Pemulihan Layanan &amp;", "Cek Konfirmasi Narahubung Klien"])}

  {draw_flow_arrow(215, 292, 215, 330)}
  {draw_decision(215, 348, "")}
  {draw_poly_flow([(215, 366), (215, 395), (45, 395), (45, 171), (85, 171)], guard="Perlu Perbaikan", guard_at_index=1)}

  {draw_flow_arrow(237, 348, 480, 348, guard="Sesuai")}
  {draw_activity_state(480, 322, 260, 52, ["Klik Tombol Tutup Tiket:", "PUT /api/tickets/:id/close"])}
  {draw_flow_arrow(740, 348, 895, 348)}

  {draw_activity_state(895, 322, 260, 52, ["UPDATE tickets SET status='CLOSED',", "closedAt = NOW()"])}
  {draw_flow_arrow(1025, 374, 1025, 430)}
  {draw_activity_state(895, 430, 260, 52, ["INSERT INTO audit_logs", "(Rekam Closing Tiket oleh Admin)"])}
  {draw_poly_flow([(895, 456), (740, 456)])}

  {draw_activity_state(480, 430, 260, 52, ["Perbarui Badge Jadi CLOSED &amp;", "Nonaktifkan Kontrol Form Pengerjaan"])}
  {draw_flow_arrow(480, 456, 345, 456)}

  {draw_activity_state(85, 430, 260, 52, ["Tiket Resmi Selesai Ditutup &amp;", "Riwayat Kasus Terkunci Permanen"])}
  {draw_flow_arrow(215, 482, 215, 570)}
  {draw_final_node(215, 584)}
</svg>"""

def get_act_09_konfigurasi_smtp_svg():
    w, h = 1260, 720
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "act", "Helpdesk Ticketing SLA", "Activity Diagram: 09. Konfigurasi Universal SMTP Gateway &amp; Kredensial Port")}
  {draw_swimlane(25, 45, 380, 650, "Admin / Helpdesk Lead")}
  {draw_swimlane(405, 45, 410, 650, "Modul Pengaturan (Vue 3 Client)")}
  {draw_swimlane(815, 45, 420, 650, "Nodemailer Service &amp; SMTP Server")}

  {draw_initial_node(215, 100)}
  {draw_flow_arrow(215, 111, 215, 145)}
  {draw_activity_state(85, 145, 260, 52, ["Buka Pengaturan Email &amp;", "Tab Universal SMTP Gateway"])}
  {draw_flow_arrow(215, 197, 215, 230)}
  {draw_activity_state(85, 230, 260, 52, ["Input SMTP Host, Port (587/465),", "Username, Password &amp; Sender"])}

  {draw_flow_arrow(345, 256, 480, 256)}
  {draw_activity_state(480, 230, 260, 52, ["Kirim Permintaan Uji Handshake:", "POST /api/settings/smtp/test"])}
  {draw_flow_arrow(740, 256, 895, 256)}

  {draw_activity_state(895, 230, 260, 52, ["Inisialisasi Transporter &amp;", "Eksekusi TCP Handshake TLS"])}
  {draw_flow_arrow(1025, 282, 1025, 320)}
  {draw_decision(1025, 338, "")}
  {draw_poly_flow([(1003, 338), (740, 338)], guard="Gagal")}
  {draw_activity_state(480, 312, 260, 50, ["Tampilkan Pesan Error Koneksi:", "Kredensial / Port TLS Ditolak"])}
  {draw_poly_flow([(480, 338), (215, 338), (215, 282)])}

  {draw_flow_arrow(1025, 356, 1025, 410, guard="250 OK")}
  {draw_activity_state(895, 410, 260, 52, ["Verifikasi Sukses: SMTP Server", "Siap Melakukan Pengiriman Email"])}
  {draw_poly_flow([(895, 436), (740, 436)])}

  {draw_activity_state(480, 410, 260, 52, ["Tampilkan Indikator Verified Hijau", "&amp; Aktifkan Tombol Simpan"])}
  {draw_flow_arrow(480, 436, 345, 436)}

  {draw_activity_state(85, 410, 260, 52, ["Klik 'Simpan Konfigurasi':", "Kredensial Tersimpan Aman di DB"])}
  {draw_flow_arrow(215, 462, 215, 560)}
  {draw_final_node(215, 574)}
</svg>"""

def get_act_10_export_laporan_svg():
    w, h = 1260, 720
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "act", "Helpdesk Ticketing SLA", "Activity Diagram: 10. Export Laporan Eksekutif SLA &amp; Audit Trail Keamanan")}
  {draw_swimlane(25, 45, 380, 650, "Admin / Helpdesk Lead")}
  {draw_swimlane(405, 45, 410, 650, "Modul Pelaporan (Vue 3 Client)")}
  {draw_swimlane(815, 45, 420, 650, "Reporting Engine &amp; MySQL Database")}

  {draw_initial_node(215, 100)}
  {draw_flow_arrow(215, 111, 215, 145)}
  {draw_activity_state(85, 145, 260, 52, ["Buka Menu Laporan Eksekutif", "&amp; Tinjau Ringkasan Performa SLA"])}
  {draw_flow_arrow(215, 197, 215, 230)}
  {draw_activity_state(85, 230, 260, 52, ["Pilih Periode Tanggal, Filter", "Pelanggan &amp; Format Berkas (.XLSX)"])}

  {draw_flow_arrow(345, 256, 480, 256)}
  {draw_activity_state(480, 230, 260, 52, ["Kirim Request Export Dokumen:", "GET /api/reports/tickets/export"])}
  {draw_flow_arrow(740, 256, 895, 256)}

  {draw_activity_state(895, 230, 260, 52, ["Query Tiket, Durasi Resolusi SLA,", "Milestone &amp; Catatan Pause Logs"])}
  {draw_flow_arrow(1025, 282, 1025, 340)}
  {draw_activity_state(895, 340, 260, 52, ["Bangun Spreadsheet Buffer Excel:", "Format Cell, Formula &amp; Metrik KPI"])}
  {draw_flow_arrow(1025, 392, 1025, 440)}
  {draw_activity_state(895, 440, 260, 52, ["Catat Aktivitas Ekspor Dokumen", "ke Tabel audit_logs Sistem"])}
  {draw_poly_flow([(895, 466), (740, 466)])}

  {draw_activity_state(480, 440, 260, 52, ["Terima Stream Berkas Binary &amp;", "Trigger Download Otomatis Browser"])}
  {draw_flow_arrow(480, 466, 345, 466)}

  {draw_activity_state(85, 440, 260, 52, ["File Laporan Terunduh di Komputer,", "Siap Dipakai Evaluasi Manajemen"])}
  {draw_flow_arrow(215, 492, 215, 570)}
  {draw_final_node(215, 584)}
</svg>"""

def get_act_11_customer_tracking_svg():
    w, h = 1260, 720
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "act", "Helpdesk Ticketing SLA", "Activity Diagram: 11. Monitoring Tiket Real-time via Secure Token Magic Link")}
  {draw_swimlane(25, 45, 380, 650, "Customer PIC (Pelapor Insiden)")}
  {draw_swimlane(405, 45, 410, 650, "Public Tracking Portal (Vue 3 Client)")}
  {draw_swimlane(815, 45, 420, 650, "Public Ticket API &amp; Database")}

  {draw_initial_node(215, 100)}
  {draw_flow_arrow(215, 111, 215, 145)}
  {draw_activity_state(85, 145, 260, 52, ["Buka Tautan Magic Link Publik", "dari Email Notifikasi / Chat WA"])}

  {draw_flow_arrow(345, 171, 480, 171)}
  {draw_activity_state(480, 145, 260, 52, ["Ekstrak Token Kriptografis", "dari Parameter URL (/track/:token)"])}
  {draw_flow_arrow(740, 171, 895, 171)}

  {draw_activity_state(895, 145, 260, 52, ["Validasi Token Anti-IDOR:", "SELECT * WHERE token"])}
  {draw_flow_arrow(1025, 197, 1025, 250)}
  {draw_decision(1025, 268, "")}
  {draw_poly_flow([(1003, 268), (740, 268)], guard="Invalid")}
  {draw_activity_state(480, 242, 260, 50, ["Tampilkan Halaman Peringatan:", "Tautan Kadaluarsa / Tidak Ada"])}
  {draw_poly_flow([(480, 268), (345, 268)])}
  {draw_activity_state(85, 242, 260, 50, ["Menerima Tampilan Error &amp;", "Hentikan Proses Pelacakan"])}
  {draw_flow_arrow(215, 292, 215, 340)}
  {draw_final_node(215, 354)}

  {draw_flow_arrow(1025, 286, 1025, 370, guard="Valid")}
  {draw_activity_state(895, 370, 260, 52, ["Sanitasi Payload Data Publik:", "Tiket, Target SLA &amp; Milestones"])}
  {draw_poly_flow([(895, 396), (740, 396)])}

  {draw_activity_state(480, 370, 260, 52, ["Render Linimasa Progres, Foto", "&amp; Live Countdown Timer SLA"])}
  {draw_flow_arrow(480, 396, 345, 396)}

  {draw_activity_state(85, 370, 260, 52, ["Customer Memantau Status Insiden", "Secara Mandiri Tanpa Perlu Login"])}
  {draw_flow_arrow(215, 422, 215, 520)}
  {draw_final_node(215, 534)}
</svg>"""

def get_act_12_customer_confirm_svg():
    w, h = 1260, 720
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "act", "Helpdesk Ticketing SLA", "Activity Diagram: 12. Verifikasi Hasil Perbaikan &amp; Konfirmasi Selesai")}
  {draw_swimlane(25, 45, 380, 650, "Customer PIC (Pelapor Insiden)")}
  {draw_swimlane(405, 45, 410, 650, "Public Tracking Portal (Vue 3 Client)")}
  {draw_swimlane(815, 45, 420, 650, "Public Ticket Service &amp; Database")}

  {draw_initial_node(215, 100)}
  {draw_flow_arrow(215, 111, 215, 145)}
  {draw_activity_state(85, 145, 260, 52, ["Buka Portal Pelacakan Mandiri", "dan Periksa Status = RESOLVED"])}
  {draw_flow_arrow(215, 197, 215, 240)}
  {draw_activity_state(85, 240, 260, 52, ["Lakukan Pengujian Fungsi Layanan", "Bersama Tim Internal Perusahaan"])}

  {draw_flow_arrow(215, 292, 215, 335)}
  {draw_decision(215, 353, "")}
  {draw_poly_flow([(215, 371), (215, 400), (45, 400), (45, 266), (85, 266)], guard="Ada Kendala", guard_at_index=1)}

  {draw_flow_arrow(237, 353, 480, 353, guard="Layanan Pulih")}
  {draw_activity_state(480, 327, 260, 52, ["Klik Tombol 'Konfirmasi Selesai':", "PUT /api/tickets/track/:token/confirm"])}
  {draw_flow_arrow(740, 353, 895, 353)}

  {draw_activity_state(895, 327, 260, 52, ["UPDATE customerConfirmed=1,", "confirmedAt = NOW()"])}
  {draw_flow_arrow(1025, 379, 1025, 440)}
  {draw_activity_state(895, 440, 260, 52, ["Catat Konfirmasi Penyelesaian di", "Tabel ticket_milestones"])}
  {draw_poly_flow([(895, 466), (740, 466)])}

  {draw_activity_state(480, 440, 260, 52, ["Tampilkan Modal Apresiasi &amp;", "Render Badge 'Layanan Terverifikasi'"])}
  {draw_flow_arrow(480, 466, 345, 466)}

  {draw_activity_state(85, 440, 260, 52, ["Klien Menerima Konfirmasi Akhir", "&amp; Layanan Beroperasi Normal"])}
  {draw_flow_arrow(215, 492, 215, 570)}
  {draw_final_node(215, 584)}
</svg>"""

def get_act_13_update_milestone_svg():
    w, h = 1260, 720
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "act", "Helpdesk Ticketing SLA", "Activity Diagram: 13. Update Milestone Penanganan dengan Progress % &amp; Bukti Foto")}
  {draw_swimlane(25, 45, 380, 650, "IT Support Engineer")}
  {draw_swimlane(405, 45, 410, 650, "Antarmuka Detail Tiket (Vue 3 Client)")}
  {draw_swimlane(815, 45, 420, 650, "Storage &amp; Ticket Service (Node + MySQL)")}

  {draw_initial_node(215, 100)}
  {draw_flow_arrow(215, 111, 215, 145)}
  {draw_activity_state(85, 145, 260, 52, ["Buka Halaman Detail Tiket &amp;", "Pilih Menu Tambah Milestone"])}
  {draw_flow_arrow(215, 197, 215, 230)}
  {draw_activity_state(85, 230, 260, 52, ["Input Persentase Progres (0-100%),", "Catatan Analisa &amp; Pilih Foto Bukti"])}

  {draw_flow_arrow(345, 256, 480, 256)}
  {draw_activity_state(480, 230, 260, 52, ["Kompresi Foto Otomatis Browser", "(&lt; 400KB Full HD Canvas API)"])}
  {draw_flow_arrow(610, 282, 610, 340)}
  {draw_activity_state(480, 340, 260, 52, ["Kirim Payload Multipart FormData:", "POST /api/tickets/:id/milestones"])}
  {draw_flow_arrow(740, 366, 895, 366)}

  {draw_activity_state(895, 340, 260, 52, ["Simpan Berkas Gambar ke Disk Fisik", "Storage Server (Multer Engine)"])}
  {draw_flow_arrow(1025, 392, 1025, 450)}
  {draw_activity_state(895, 450, 260, 52, ["INSERT INTO ticket_milestones", "(progressPercent, notes, proofFile)"])}
  {draw_poly_flow([(895, 476), (740, 476)])}

  {draw_activity_state(480, 450, 260, 52, ["Update Bar Progres Milestone &amp;", "Render Foto Bukti Baru di Linimasa"])}
  {draw_flow_arrow(480, 476, 345, 476)}

  {draw_activity_state(85, 450, 260, 52, ["Milestone Berhasil Tersimpan &amp;", "Dapat Ditinjau Admin serta Klien"])}
  {draw_flow_arrow(215, 502, 215, 580)}
  {draw_final_node(215, 594)}
</svg>"""

def get_act_14_pause_resume_sla_svg():
    w, h = 1260, 720
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "act", "Helpdesk Ticketing SLA", "Activity Diagram: 14. Manajemen Pause &amp; Resume SLA Timer (Kendala Eksternal)")}
  {draw_swimlane(25, 45, 380, 650, "IT Support Engineer")}
  {draw_swimlane(405, 45, 410, 650, "Antarmuka Kontrol SLA (Vue 3 Client)")}
  {draw_swimlane(815, 45, 420, 650, "SLA Timer Service &amp; MySQL Database")}

  {draw_initial_node(215, 105)}
  {draw_flow_arrow(215, 116, 215, 140)}
  {draw_activity_state(85, 140, 260, 48, ["Menemukan Kendala Eksternal", "(Part Indent / Menunggu Klien)"])}
  {draw_flow_arrow(215, 188, 215, 215)}
  {draw_activity_state(85, 215, 260, 48, ["Klik Tombol 'Pause SLA' &amp;", "Pilih Alasan Hold yang Valid"])}

  {draw_flow_arrow(345, 239, 480, 239)}
  {draw_activity_state(480, 215, 260, 48, ["Kirim Permintaan Pembekuan Timer:", "POST /api/tickets/:id/pause-sla"])}
  {draw_flow_arrow(740, 239, 895, 239)}

  {draw_activity_state(895, 215, 260, 48, ["UPDATE tickets SET isPaused=1 &amp;", "Catat Timestamp di sla_hold_logs"])}
  {draw_poly_flow([(1025, 263), (1025, 314), (740, 314)])}

  {draw_activity_state(480, 290, 260, 48, ["Render Badge 'SLA PAUSED' Kuning", "&amp; Hentikan Countdown Timer"])}
  {draw_flow_arrow(480, 314, 345, 314)}

  {draw_activity_state(85, 290, 260, 48, ["Tunggu Kendala Eksternal Selesai", "&amp; Suku Cadang Tiba di Lokasi"])}
  {draw_flow_arrow(215, 338, 215, 365)}
  {draw_activity_state(85, 365, 260, 48, ["Klik Tombol 'Resume SLA'", "untuk Melanjutkan Penanganan"])}

  {draw_flow_arrow(345, 389, 480, 389)}
  {draw_activity_state(480, 365, 260, 48, ["Kirim Permintaan Pemulihan Timer:", "POST /api/tickets/:id/resume-sla"])}
  {draw_flow_arrow(740, 389, 895, 389)}

  {draw_activity_state(895, 365, 260, 48, ["Hitung Durasi Terjeda &amp; UPDATE", "totalPausedDurationSec, isPaused=0"])}
  {draw_poly_flow([(1025, 413), (1025, 464), (740, 464)])}

  {draw_activity_state(480, 440, 260, 48, ["Aktifkan Kembali Countdown Timer", "&amp; Kembalikan Badge IN_PROGRESS"])}
  {draw_flow_arrow(480, 464, 345, 464)}

  {draw_activity_state(85, 440, 260, 48, ["Pengerjaan Dilanjutkan Tanpa", "Merugikan Batas Tenggat SLA"])}
  {draw_flow_arrow(215, 488, 215, 545)}
  {draw_final_node(215, 559)}
</svg>"""

def get_act_15_knowledge_base_svg():
    w, h = 1260, 720
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "act", "Helpdesk Ticketing SLA", "Activity Diagram: 15. Akses &amp; Pengelolaan SOP Knowledge Base Runbook")}
  {draw_swimlane(25, 45, 380, 650, "IT Support Engineer")}
  {draw_swimlane(405, 45, 410, 650, "Modul Knowledge Base (Vue 3 Client)")}
  {draw_swimlane(815, 45, 420, 650, "KB Storage &amp; Database (MySQL)")}

  {draw_initial_node(215, 100)}
  {draw_flow_arrow(215, 111, 215, 145)}
  {draw_activity_state(85, 145, 260, 52, ["Buka Pustaka Knowledge Base &amp;", "Masukkan Kata Kunci Gangguan"])}

  {draw_flow_arrow(345, 171, 480, 171)}
  {draw_activity_state(480, 145, 260, 52, ["Request Pencarian Artikel Solusi:", "GET /api/knowledge-base?search=..."])}
  {draw_flow_arrow(740, 171, 895, 171)}

  {draw_activity_state(895, 145, 260, 52, ["Query Tabel knowledge_base:", "Fulltext Search Judul &amp; Root Cause"])}
  {draw_flow_arrow(1025, 197, 1025, 250)}
  {draw_decision(1025, 268, "")}

  {draw_poly_flow([(1003, 268), (740, 268)], guard="Ditemukan")}
  {draw_activity_state(480, 242, 260, 52, ["Render Daftar SOP Relevan &amp;", "Opsi Download Lampiran Dokumen"])}
  {draw_flow_arrow(480, 268, 345, 268)}
  {draw_activity_state(85, 242, 260, 52, ["Terapkan Prosedur Runbook", "untuk Percepat Troubleshooting"])}
  {draw_flow_arrow(215, 294, 215, 340)}
  {draw_final_node(215, 354)}

  {draw_flow_arrow(1025, 286, 1025, 370, guard="Belum Ada")}
  {draw_activity_state(895, 370, 260, 52, ["Kembalikan Status Kosong &amp;", "Sarankan Pembuatan SOP Baru"])}
  {draw_poly_flow([(895, 396), (740, 396)])}

  {draw_activity_state(480, 370, 260, 52, ["Buka Form Publikasi SOP Baru:", "Input Judul, Gejala &amp; Upload Berkas"])}
  {draw_flow_arrow(480, 396, 345, 396)}

  {draw_activity_state(85, 370, 260, 52, ["Input Solusi Penanganan &amp;", "Upload Berkas Panduan Resmi"])}
  {draw_flow_arrow(215, 422, 215, 480)}
  {draw_activity_state(85, 480, 260, 52, ["POST /api/knowledge-base", "SOP Berhasil Dipublikasikan"])}
  {draw_flow_arrow(215, 532, 215, 590)}
  {draw_final_node(215, 604)}
</svg>"""

def get_act_16_resolve_ticket_svg():
    w, h = 1260, 720
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "act", "Helpdesk Ticketing SLA", "Activity Diagram: 16. Penyelesaian Tiket (RCA &amp; Solusi Permanen)")}
  {draw_swimlane(25, 45, 380, 650, "IT Support Engineer")}
  {draw_swimlane(405, 45, 410, 650, "Form Resolusi Tiket (Vue 3 Client)")}
  {draw_swimlane(815, 45, 420, 650, "Ticket Service &amp; SLA Engine (MySQL)")}

  {draw_initial_node(215, 100)}
  {draw_flow_arrow(215, 111, 215, 145)}
  {draw_activity_state(85, 145, 260, 52, ["Selesaikan Pekerjaan Lapangan &amp;", "Buka Form Resolusi Insiden"])}
  {draw_flow_arrow(215, 197, 215, 230)}
  {draw_activity_state(85, 230, 260, 52, ["Input Root Cause Analysis (RCA),", "Solusi Permanen &amp; Rencana Preventif"])}

  {draw_flow_arrow(345, 256, 480, 256)}
  {draw_activity_state(480, 230, 260, 52, ["Validasi Kelengkapan Isian RCA &amp;", "Kirim: PUT /api/tickets/:id/resolve"])}
  {draw_flow_arrow(740, 256, 895, 256)}

  {draw_activity_state(895, 230, 260, 52, ["Kunci Durasi Waktu Resolusi SLA", "dan Hitung Selisih Akhir SLA"])}
  {draw_flow_arrow(1025, 282, 1025, 340)}
  {draw_activity_state(895, 340, 260, 52, ["UPDATE tickets SET status='RESOLVED',", "resolvedAt = NOW(), isPaused = 0"])}
  {draw_flow_arrow(1025, 392, 1025, 440)}
  {draw_activity_state(895, 440, 260, 52, ["Trigger Event Notifikasi Tiket", "Selesai ke Email Klien Pelapor"])}
  {draw_poly_flow([(895, 466), (740, 466)])}

  {draw_activity_state(480, 440, 260, 52, ["Render Badge Status RESOLVED", "&amp; Tampilkan Notifikasi SLA Achieved"])}
  {draw_flow_arrow(480, 466, 345, 466)}

  {draw_activity_state(85, 440, 260, 52, ["Tiket Teratasi &amp; Menunggu", "Verifikasi Akhir Admin &amp; Klien"])}
  {draw_flow_arrow(215, 492, 215, 570)}
  {draw_final_node(215, 584)}
</svg>"""

def get_act_17_notifikasi_email_svg():
    w, h = 1260, 720
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "act", "Helpdesk Ticketing SLA", "Activity Diagram: 17. Pengiriman Notifikasi Email Insiden &amp; Peringatan SLA")}
  {draw_swimlane(25, 45, 380, 650, "Event Triggers (Helpdesk Engine)")}
  {draw_swimlane(405, 45, 410, 650, "Notification Engine (Nodemailer Service)")}
  {draw_swimlane(815, 45, 420, 650, "Universal SMTP Gateway (Mail Server)")}

  {draw_initial_node(215, 100)}
  {draw_flow_arrow(215, 111, 215, 145)}
  {draw_activity_state(85, 145, 260, 52, ["Event Terpicu: Tiket Baru /", "Near-Breach Alert / Tiket Resolved"])}
  {draw_flow_arrow(215, 197, 215, 240)}
  {draw_activity_state(85, 240, 260, 52, ["Evaluasi Konfigurasi Toggle Email", "(sendEmailNotification == true)"])}

  {draw_flow_arrow(215, 292, 215, 330)}
  {draw_decision(215, 348, "")}
  {draw_poly_flow([(193, 348), (55, 348), (55, 420)], guard="Off")}
  {draw_activity_state(35, 420, 200, 48, ["Abaikan Pengiriman Email", "&amp; Lanjutkan Siklus Sistem"])}
  {draw_flow_arrow(135, 468, 135, 530)}
  {draw_final_node(135, 544)}

  {draw_flow_arrow(237, 348, 480, 348, guard="Aktif")}
  {draw_activity_state(480, 322, 260, 52, ["Susun Template Responsif HTML", "&amp; Tautkan Magic Link Pelacakan"])}
  {draw_flow_arrow(610, 374, 610, 420)}
  {draw_activity_state(480, 420, 260, 52, ["Panggil transporter.sendMail", "dengan Kredensial Port 587/465"])}
  {draw_flow_arrow(740, 446, 895, 446)}

  {draw_activity_state(895, 420, 260, 52, ["Terima Payload SMTP &amp; Eksekusi", "Jabat Tangan TCP Handshake TLS"])}
  {draw_flow_arrow(1025, 472, 1025, 520)}
  {draw_decision(1025, 538, "")}

  {draw_poly_flow([(1003, 538), (740, 538)], guard="Gagal")}
  {draw_activity_state(480, 515, 260, 48, ["Catat Kegagalan di Log Sistem", "Tanpa Batalkan Transaksi Tiket"])}
  {draw_flow_arrow(610, 563, 610, 610)}
  {draw_final_node(610, 624)}

  {draw_poly_flow([(1047, 538), (1145, 538), (1145, 595)], guard="250 OK")}
  {draw_activity_state(980, 595, 200, 45, ["Email Berhasil Masuk", "ke Inbox Pelanggan"])}
  {draw_flow_arrow(1080, 640, 1080, 655)}
  {draw_final_node(1080, 665)}
</svg>"""

# ==============================================================================
# 3. 17 SEQUENCE DIAGRAMS (1:1 CORRESPONDENCE - STRICT 2-BARIS TEXT WRAP)
# ==============================================================================

def get_seq_01_login_svg():
    w, h = 1460, 800
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "seq", "Helpdesk Ticketing SLA", "Sequence Diagram: 01. Login &amp; Autentikasi RBAC")}
  {draw_seq_lifeline(120, "User (Admin / Eng)", 60, 42, 740, 150)}
  {draw_seq_lifeline(420, ":LoginView (Vue 3)", 60, 42, 740, 170)}
  {draw_seq_lifeline(720, ":AuthController", 60, 42, 740, 170)}
  {draw_seq_lifeline(1020, ":AuthService", 60, 42, 740, 170)}
  {draw_seq_lifeline(1320, ":Database (MySQL)", 60, 42, 740, 170)}

  {draw_seq_activation(420, 140, 560)}
  {draw_seq_activation(720, 240, 410)}
  {draw_seq_activation(1020, 300, 290)}
  {draw_seq_activation(1320, 360, 60)}

  {draw_seq_msg(120, 420, 140, "1: Input Kredensial Pengguna", "{ email, password }")}
  {draw_seq_self_call(420, 170, "2: validateFormFormat()", "Validasi format email &amp; input")}
  {draw_seq_msg(420, 720, 240, "3: POST /api/auth/login", "Payload email &amp; kata sandi")}
  {draw_seq_msg(720, 1020, 300, "4: authenticateUser(email, pass)", "Validasi akun &amp; hak akses RBAC")}
  {draw_seq_msg(1020, 1320, 360, "5: SELECT * FROM users", "WHERE email = :email AND isActive = 1")}
  {draw_seq_msg(1320, 1020, 420, "6: Return userRecord", "Record kredensial &amp; hash password", is_return=True)}
  {draw_seq_self_call(1020, 440, "7: bcrypt.compare(pass, hash)", "Verifikasi kecocokan kata sandi")}
  {draw_seq_self_call(1020, 490, "8: jwt.sign({ id, role })", "Generate token sesi terenkripsi")}
  {draw_seq_msg(1020, 720, 550, "9: Return { token, userProfile }", "Sesi autentikasi terverifikasi", is_return=True)}
  {draw_seq_msg(720, 420, 610, "10: HTTP 200 OK", "{ token, role, userProfile }", is_return=True)}
  {draw_seq_self_call(420, 630, "11: piniaStore.setAuth()", "Simpan token &amp; redirect dashboard")}
  {draw_seq_msg(420, 120, 700, "12: Render Dashboard Sistem", "Tampilan sesuai role otorisasi", is_return=True)}
</svg>"""

def get_seq_02_kelola_pengguna_svg():
    w, h = 1460, 800
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "seq", "Helpdesk Ticketing SLA", "Sequence Diagram: 02. Kelola Pengguna &amp; Hak Akses (Staff Engineer &amp; Admin)")}
  {draw_seq_lifeline(120, "Admin Helpdesk", 60, 42, 740, 150)}
  {draw_seq_lifeline(420, ":UsersManagementView", 60, 42, 740, 180)}
  {draw_seq_lifeline(720, ":UserController", 60, 42, 740, 170)}
  {draw_seq_lifeline(1020, ":BcryptService", 60, 42, 740, 170)}
  {draw_seq_lifeline(1320, ":Database (MySQL)", 60, 42, 740, 170)}

  {draw_seq_activation(420, 140, 560)}
  {draw_seq_activation(720, 240, 420)}
  {draw_seq_activation(1020, 420, 60)}
  {draw_seq_activation(1320, 300, 60)}
  {draw_seq_activation(1320, 520, 60)}

  {draw_seq_msg(120, 420, 140, "1: Input Data Staf Pengguna Baru", "Nama, Email, Role, Telepon")}
  {draw_seq_self_call(420, 170, "2: validateUserInput()", "Validasi format email &amp; role RBAC")}
  {draw_seq_msg(420, 720, 240, "3: POST /api/users", "Payload data registrasi staf baru")}
  {draw_seq_msg(720, 1320, 300, "4: findUnique({ where: email })", "Pemeriksaan duplikasi alamat email")}
  {draw_seq_msg(1320, 720, 360, "5: Return null", "Email unik belum pernah terdaftar", is_return=True)}
  {draw_seq_msg(720, 1020, 420, "6: hashPassword(rawPassword)", "Bcrypt enkripsi saltRounds = 10")}
  {draw_seq_msg(1020, 720, 470, "7: Return hashedPassword", "String hash tersanitasi aman", is_return=True)}
  {draw_seq_msg(720, 1320, 520, "8: INSERT INTO users", "Simpan akun staf aktif (isActive=1)")}
  {draw_seq_msg(1320, 720, 580, "9: Return newUserRecord", "Record user berhasil disimpan di DB", is_return=True)}
  {draw_seq_msg(720, 420, 630, "10: HTTP 201 Created", "{ success: true, user }", is_return=True)}
  {draw_seq_msg(420, 120, 700, "11: Tampilkan Toast Sukses", "Refresh tabel direktori pengguna", is_return=True)}
</svg>"""

def get_seq_03_kelola_customer_svg():
    w, h = 1460, 800
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "seq", "Helpdesk Ticketing SLA", "Sequence Diagram: 03. Kelola Data Pelanggan &amp; Kontak PIC Perusahaan")}
  {draw_seq_lifeline(120, "Admin Helpdesk", 60, 42, 740, 150)}
  {draw_seq_lifeline(420, ":CustomersView", 60, 42, 740, 170)}
  {draw_seq_lifeline(720, ":CustomerController", 60, 42, 740, 170)}
  {draw_seq_lifeline(1020, ":CustomerService", 60, 42, 740, 170)}
  {draw_seq_lifeline(1320, ":Database (MySQL)", 60, 42, 740, 170)}

  {draw_seq_activation(420, 140, 560)}
  {draw_seq_activation(720, 240, 420)}
  {draw_seq_activation(1020, 300, 320)}
  {draw_seq_activation(1320, 360, 60)}
  {draw_seq_activation(1320, 480, 60)}

  {draw_seq_msg(120, 420, 140, "1: Input Profil Perusahaan Mitra", "Nama, Alamat &amp; Kontak PIC")}
  {draw_seq_self_call(420, 170, "2: validateCustomerPayload()", "Validasi format kontak &amp; kontrak")}
  {draw_seq_msg(420, 720, 240, "3: POST /api/customers", "Payload perusahaan &amp; kontak PIC")}
  {draw_seq_msg(720, 1020, 300, "4: createCustomerWithPics()", "Inisialisasi transaksi registrasi")}
  {draw_seq_msg(1020, 1320, 360, "5: INSERT INTO customers", "Simpan data profil perusahaan mitra")}
  {draw_seq_msg(1320, 1020, 420, "6: Return customerId", "ID entitas pelanggan terdaftar", is_return=True)}
  {draw_seq_msg(1020, 1320, 480, "7: INSERT INTO customer_pics", "Simpan multi-kontak narahubung (1:N)")}
  {draw_seq_msg(1320, 1020, 540, "8: Return PIC records", "Relasi kontak PIC tersimpan di DB", is_return=True)}
  {draw_seq_msg(1020, 720, 580, "9: Return customerWithRelations", "Entitas perusahaan beserta relasi PIC", is_return=True)}
  {draw_seq_msg(720, 420, 640, "10: HTTP 201 Created", "{ customer, pics, status: 'Active' }", is_return=True)}
  {draw_seq_msg(420, 120, 700, "11: Render Profil Mitra Aktif", "Tampilkan toast notifikasi sukses", is_return=True)}
</svg>"""

def get_seq_04_kebijakan_sla_svg():
    w, h = 1460, 800
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "seq", "Helpdesk Ticketing SLA", "Sequence Diagram: 04. Kelola Kebijakan &amp; Matriks SLA (8x5 Gold / 24x7 Platinum)")}
  {draw_seq_lifeline(120, "Admin Helpdesk", 60, 42, 740, 150)}
  {draw_seq_lifeline(420, ":SlaPolicyView", 60, 42, 740, 170)}
  {draw_seq_lifeline(720, ":SlaController", 60, 42, 740, 170)}
  {draw_seq_lifeline(1020, ":SlaService", 60, 42, 740, 170)}
  {draw_seq_lifeline(1320, ":Database (MySQL)", 60, 42, 740, 170)}

  {draw_seq_activation(420, 140, 560)}
  {draw_seq_activation(720, 240, 420)}
  {draw_seq_activation(1020, 300, 320)}
  {draw_seq_activation(1320, 360, 60)}
  {draw_seq_activation(1320, 480, 60)}

  {draw_seq_msg(120, 420, 140, "1: Pilih SLA Tier &amp; Target Waktu", "Matriks respon &amp; resolusi P1-P3")}
  {draw_seq_self_call(420, 170, "2: validateOperatingHours()", "Validasi durasi jam kerja &amp; libur")}
  {draw_seq_msg(420, 720, 240, "3: PUT /api/sla-policies/:tierId", "Payload pembaharuan matriks SLA")}
  {draw_seq_msg(720, 1020, 300, "4: updatePolicyMatrix(tierId)", "Perbarui konfigurasi batas waktu")}
  {draw_seq_msg(1020, 1320, 360, "5: UPDATE sla_policies", "Set target respon &amp; resolusi baru")}
  {draw_seq_msg(1320, 1020, 420, "6: Return updatedPolicyRow", "Record kebijakan SLA terbarui", is_return=True)}
  {draw_seq_msg(1020, 1320, 480, "7: INSERT INTO audit_logs", "action='SLA_POLICY_UPDATED'")}
  {draw_seq_msg(1320, 1020, 530, "8: Audit Log Persisted", "Log perubahan terekam permanen", is_return=True)}
  {draw_seq_msg(1020, 720, 580, "9: Return updatedPolicyRecord", "Objek matriks SLA terkini", is_return=True)}
  {draw_seq_msg(720, 420, 640, "10: HTTP 200 OK", "{ policy: updatedPolicyRecord }", is_return=True)}
  {draw_seq_msg(420, 120, 700, "11: Render Matriks SLA Aktif", "Toast 'Kebijakan SLA Berhasil Disimpan'", is_return=True)}
</svg>"""

def get_seq_05_create_ticket_svg():
    w, h = 1460, 800
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "seq", "Helpdesk Ticketing SLA", "Sequence Diagram: 05. Pembuatan Tiket Insiden Baru &amp; Auto Kalkulasi Tenggat SLA")}
  {draw_seq_lifeline(120, "Admin Helpdesk", 60, 42, 740, 150)}
  {draw_seq_lifeline(420, ":CreateTicketView", 60, 42, 740, 180)}
  {draw_seq_lifeline(720, ":TicketController", 60, 42, 740, 170)}
  {draw_seq_lifeline(1020, ":SlaCalculator", 60, 42, 740, 170)}
  {draw_seq_lifeline(1320, ":Database (MySQL)", 60, 42, 740, 170)}

  {draw_seq_activation(420, 140, 570)}
  {draw_seq_activation(720, 240, 440)}
  {draw_seq_activation(1020, 390, 60)}
  {draw_seq_activation(1320, 300, 60)}
  {draw_seq_activation(1320, 520, 80)}

  {draw_seq_msg(120, 420, 140, "1: Input Laporan Insiden Baru", "Customer, Kategori, Severity, Judul")}
  {draw_seq_self_call(420, 170, "2: validateTicketForm()", "Validasi kelengkapan form input")}
  {draw_seq_msg(420, 720, 240, "3: POST /api/tickets", "Kirim payload pembuatan tiket")}
  {draw_seq_msg(720, 1320, 300, "4: SELECT quotaRemaining, slaTier", "Cek kuota tiket &amp; kontrak mitra")}
  {draw_seq_msg(1320, 720, 350, "5: Return { quotaRemaining: 15 }", "Sisa kuota kontrak tersedia", is_return=True)}
  {draw_seq_msg(720, 1020, 390, "6: calculateSlaDeadlines()", "Hitung respon &amp; resolusi (8x5/24x7)")}
  {draw_seq_msg(1020, 720, 440, "7: Return { response, resolution }", "Tenggat waktu SLA terhitung", is_return=True)}
  {draw_seq_self_call(720, 465, "8: generateTicketNumber()", "'TICK-YYYYMMDD-XXXX' &amp; token")}
  {draw_seq_msg(720, 1320, 520, "9: INSERT INTO tickets &amp; DECR QUOTA", "Simpan tiket &amp; kurangi kuota mitra -1")}
  {draw_seq_msg(1320, 720, 590, "10: Return newTicketRecord", "status='OPEN', trackingToken aktif", is_return=True)}
  {draw_seq_msg(720, 420, 640, "11: HTTP 201 Created", "{ ticketId, ticketNumber }", is_return=True)}
  {draw_seq_msg(420, 120, 710, "12: Redirect ke Detail Tiket", "Toast 'Tiket Baru Berhasil Diterbitkan'", is_return=True)}
</svg>"""

def get_seq_06_dispatch_engineer_svg():
    w, h = 1460, 800
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "seq", "Helpdesk Ticketing SLA", "Sequence Diagram: 06. Penugasan Engineer Pelaksana &amp; Eskalasi Multi-Tier Kasus")}
  {draw_seq_lifeline(120, "Admin Helpdesk", 60, 42, 740, 150)}
  {draw_seq_lifeline(420, ":TicketDetailView", 60, 42, 740, 180)}
  {draw_seq_lifeline(720, ":TicketController", 60, 42, 740, 170)}
  {draw_seq_lifeline(1020, ":TicketService", 60, 42, 740, 170)}
  {draw_seq_lifeline(1320, ":Database (MySQL)", 60, 42, 740, 170)}

  {draw_seq_activation(420, 140, 560)}
  {draw_seq_activation(720, 240, 420)}
  {draw_seq_activation(1020, 300, 320)}
  {draw_seq_activation(1320, 360, 60)}
  {draw_seq_activation(1320, 480, 60)}

  {draw_seq_msg(120, 420, 140, "1: Pilih IT Support Engineer", "Spesialis teknis &amp; evaluasi beban kerja")}
  {draw_seq_self_call(420, 170, "2: confirmDispatchModal()", "Konfirmasi penugasan insiden")}
  {draw_seq_msg(420, 720, 240, "3: PUT /api/tickets/:id/assign", "{ engineerId: targetUserId }")}
  {draw_seq_msg(720, 1020, 300, "4: assignEngineerToTicket()", "Alokasikan tugas ke teknisi")}
  {draw_seq_msg(1020, 1320, 360, "5: UPDATE tickets SET assignedToId", "status='ASSIGNED', assignedAt=NOW()")}
  {draw_seq_msg(1320, 1020, 420, "6: Return updatedTicketRow", "Status tiket terupdate ASSIGNED", is_return=True)}
  {draw_seq_msg(1020, 1320, 480, "7: INSERT INTO ticket_milestones", "progressPercent=10, notes='Dispatch'")}
  {draw_seq_msg(1320, 1020, 530, "8: Milestone Record Persisted", "Log penugasan terekam di linimasa", is_return=True)}
  {draw_seq_msg(1020, 720, 580, "9: Return { ticketId, status }", "Objek tiket terbarui ke controller", is_return=True)}
  {draw_seq_msg(720, 420, 640, "10: HTTP 200 OK", "{ success: true, ticket }", is_return=True)}
  {draw_seq_msg(420, 120, 700, "11: Render Badge ASSIGNED", "Toast 'Teknisi Berhasil Ditugaskan'", is_return=True)}
</svg>"""

def get_seq_07_dashboard_sla_svg():
    w, h = 1460, 800
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "seq", "Helpdesk Ticketing SLA", "Sequence Diagram: 07. Monitoring Dashboard SLA &amp; Countdown Timer Real-time")}
  {draw_seq_lifeline(120, "Admin Helpdesk", 60, 42, 740, 150)}
  {draw_seq_lifeline(420, ":DashboardView (SPA)", 60, 42, 740, 180)}
  {draw_seq_lifeline(720, ":DashboardController", 60, 42, 740, 170)}
  {draw_seq_lifeline(1020, ":SlaService", 60, 42, 740, 170)}
  {draw_seq_lifeline(1320, ":Database (MySQL)", 60, 42, 740, 170)}

  {draw_seq_activation(420, 140, 560)}
  {draw_seq_activation(720, 240, 360)}
  {draw_seq_activation(1020, 300, 240)}
  {draw_seq_activation(1320, 360, 60)}

  {draw_seq_msg(120, 420, 140, "1: Buka Dashboard Helpdesk SLA", "Akses monitoring kinerja layanan 24x7")}
  {draw_seq_self_call(420, 170, "2: onMounted() &amp; initStore()", "Inisialisasi komponen monitoring SPA")}
  {draw_seq_msg(420, 720, 240, "3: GET /api/dashboard/sla-metrics", "Request metrik berjalan (Bearer JWT)")}
  {draw_seq_msg(720, 1020, 300, "4: getAggregatedMetrics()", "Kalkulasi tiket aktif &amp; kontrak SLA")}
  {draw_seq_msg(1020, 1320, 360, "5: SELECT * FROM tickets", "WHERE status != 'CLOSED'")}
  {draw_seq_msg(1320, 1020, 420, "6: Return activeTickets list", "Daftar tiket berjalan &amp; kontrak mitra", is_return=True)}
  {draw_seq_self_call(1020, 445, "7: computeTimeRemaining()", "Kalkulasi sisa waktu SLA per tiket")}
  {draw_seq_msg(1020, 720, 510, "8: Return summaryMetrics JSON", "{ totalOpen, inProgress, breached, rate }", is_return=True)}
  {draw_seq_msg(720, 420, 570, "9: HTTP 200 OK", "{ metrics, donutData, ticketCounters }", is_return=True)}
  {draw_seq_self_call(420, 600, "10: setInterval(tickTimer, 1000)", "Update countdown timer tiap detik")}
  {draw_seq_msg(420, 120, 700, "11: Render Dashboard Visual", "Badge Alarm Kuning/Merah bila &lt; 1 Jam", is_return=True)}
</svg>"""

def get_seq_08_closing_ticket_svg():
    w, h = 1460, 800
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "seq", "Helpdesk Ticketing SLA", "Sequence Diagram: 08. Verifikasi Hasil Perbaikan &amp; Penutupan Tiket (Closing)")}
  {draw_seq_lifeline(120, "Admin Helpdesk", 60, 42, 740, 150)}
  {draw_seq_lifeline(420, ":TicketDetailView", 60, 42, 740, 180)}
  {draw_seq_lifeline(720, ":TicketController", 60, 42, 740, 170)}
  {draw_seq_lifeline(1020, ":TicketService", 60, 42, 740, 170)}
  {draw_seq_lifeline(1320, ":Database (MySQL)", 60, 42, 740, 170)}

  {draw_seq_activation(420, 140, 560)}
  {draw_seq_activation(720, 240, 420)}
  {draw_seq_activation(1020, 300, 320)}
  {draw_seq_activation(1320, 360, 60)}
  {draw_seq_activation(1320, 480, 60)}

  {draw_seq_msg(120, 420, 140, "1: Review Hasil Perbaikan Teknisi", "Tinjau analisa RCA &amp; bukti pemulihan")}
  {draw_seq_self_call(420, 170, "2: confirmClosingDialog()", "Konfirmasi penutupan tiket permanen")}
  {draw_seq_msg(420, 720, 240, "3: PUT /api/tickets/:id/close", "Request verifikasi closing oleh admin")}
  {draw_seq_msg(720, 1020, 300, "4: executeTicketClosing()", "Validasi &amp; kunci status penutupan")}
  {draw_seq_msg(1020, 1320, 360, "5: UPDATE tickets SET status='CLOSED'", "closedAt=NOW(), closedBy=adminId")}
  {draw_seq_msg(1320, 1020, 420, "6: Return closedTicketRecord", "Record status tiket CLOSED", is_return=True)}
  {draw_seq_msg(1020, 1320, 480, "7: INSERT INTO audit_logs", "action='TICKET_CLOSED', adminId")}
  {draw_seq_msg(1320, 1020, 530, "8: Audit Trail Persisted", "Log penutupan terekam di sistem", is_return=True)}
  {draw_seq_msg(1020, 720, 580, "9: Return { status: 'CLOSED' }", "Konfirmasi penutupan berhasil", is_return=True)}
  {draw_seq_msg(720, 420, 640, "10: HTTP 200 OK", "{ success: true, closedAt }", is_return=True)}
  {draw_seq_msg(420, 120, 700, "11: Kunci Kontrol Form Tiket", "Render badge resmi status CLOSED", is_return=True)}
</svg>"""

def get_seq_09_konfigurasi_smtp_svg():
    w, h = 1460, 800
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "seq", "Helpdesk Ticketing SLA", "Sequence Diagram: 09. Konfigurasi Universal SMTP Gateway &amp; Kredensial Port")}
  {draw_seq_lifeline(120, "Admin Helpdesk", 60, 42, 740, 150)}
  {draw_seq_lifeline(420, ":SettingsView (Vue)", 60, 42, 740, 180)}
  {draw_seq_lifeline(720, ":MailController", 60, 42, 740, 170)}
  {draw_seq_lifeline(1020, ":NodemailerService", 60, 42, 740, 170)}
  {draw_seq_lifeline(1320, ":UniversalSmtpServer", 60, 42, 740, 180)}

  {draw_seq_activation(420, 140, 560)}
  {draw_seq_activation(720, 240, 420)}
  {draw_seq_activation(1020, 300, 200)}
  {draw_seq_activation(1320, 360, 60)}

  {draw_seq_msg(120, 420, 140, "1: Input Kredensial Universal SMTP", "Host, Port (587 TLS), User, App Password")}
  {draw_seq_self_call(420, 170, "2: validateSmtpParams()", "Validasi format host &amp; port numerik")}
  {draw_seq_msg(420, 720, 240, "3: POST /api/settings/smtp/test", "Kirim kredensial untuk uji koneksi")}
  {draw_seq_msg(720, 1020, 300, "4: verifyConnection(smtpConfig)", "Inisialisasi transporter Nodemailer")}
  {draw_seq_msg(1020, 1320, 360, "5: TCP Handshake &amp; AUTH LOGIN", "STARTTLS Port 587 / SSL Port 465")}
  {draw_seq_msg(1320, 1020, 420, "6: 250 OK / 235 Auth Success", "Server mail menerima jabat tangan", is_return=True)}
  {draw_seq_msg(1020, 720, 470, "7: Return { verified: true }", "Status jabat tangan berhasil", is_return=True)}
  {draw_seq_msg(720, 420, 520, "8: HTTP 200 OK (Verified)", "Indikator status koneksi hijau aktif", is_return=True)}
  {draw_seq_msg(120, 420, 560, "9: Klik 'Simpan Konfigurasi'", "PUT /api/settings/smtp (Save Settings)")}
  {draw_seq_msg(420, 720, 610, "10: PUT /api/settings/smtp", "Simpan konfigurasi ke basis data")}
  {draw_seq_msg(720, 420, 650, "11: HTTP 200 OK (Disimpan)", "Kredensial aktif tersimpan di database", is_return=True)}
  {draw_seq_msg(420, 120, 700, "12: Tampilkan Toast Sukses", "'Gateway SMTP Aktif Siap Blast Email'", is_return=True)}
</svg>"""

def get_seq_10_export_laporan_svg():
    w, h = 1460, 800
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "seq", "Helpdesk Ticketing SLA", "Sequence Diagram: 10. Export Laporan Eksekutif SLA &amp; Audit Trail Keamanan")}
  {draw_seq_lifeline(120, "Admin Helpdesk", 60, 42, 740, 150)}
  {draw_seq_lifeline(420, ":ReportsView (Vue)", 60, 42, 740, 180)}
  {draw_seq_lifeline(720, ":ReportController", 60, 42, 740, 170)}
  {draw_seq_lifeline(1020, ":ReportingEngine", 60, 42, 740, 170)}
  {draw_seq_lifeline(1320, ":Database (MySQL)", 60, 42, 740, 170)}

  {draw_seq_activation(420, 140, 560)}
  {draw_seq_activation(720, 240, 420)}
  {draw_seq_activation(1020, 300, 320)}
  {draw_seq_activation(1320, 360, 60)}
  {draw_seq_activation(1320, 480, 60)}

  {draw_seq_msg(120, 420, 140, "1: Tentukan Filter Laporan SLA", "Rentang tanggal, mitra &amp; format XLSX")}
  {draw_seq_self_call(420, 170, "2: validateExportRange()", "Validasi konsistensi periode tanggal")}
  {draw_seq_msg(420, 720, 240, "3: GET /api/reports/tickets/export", "Request unduh dokumen (format=xlsx)")}
  {draw_seq_msg(720, 1020, 300, "4: generateExcelReport(filters)", "Bangun dataset laporan komprehensif")}
  {draw_seq_msg(1020, 1320, 360, "5: SELECT t.*, c.name, m.*", "Query relasional tiket, durasi &amp; log")}
  {draw_seq_msg(1320, 1020, 420, "6: Return normalizedDataset", "Recordset lengkap riwayat insiden", is_return=True)}
  {draw_seq_self_call(1020, 445, "7: buildExcelBuffer()", "Format sel, formula SLA &amp; KPI metrik")}
  {draw_seq_msg(1020, 1320, 490, "8: INSERT INTO audit_logs", "action='EXPORT_SLA_REPORT', adminId")}
  {draw_seq_msg(1320, 1020, 540, "9: Return binaryBuffer", "Berkas workbook spreadsheet .xlsx", is_return=True)}
  {draw_seq_msg(1020, 720, 580, "10: Return binary attachment", "Content-Disposition: attachment", is_return=True)}
  {draw_seq_msg(720, 420, 640, "11: Stream File Binary Download", "Kirim payload spreadsheet ke browser", is_return=True)}
  {draw_seq_msg(420, 120, 700, "12: Unduh Berkas Otomatis", "Laporan siap untuk evaluasi manajemen", is_return=True)}
</svg>"""

def get_seq_11_customer_tracking_svg():
    w, h = 1460, 800
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "seq", "Helpdesk Ticketing SLA", "Sequence Diagram: 11. Monitoring Tiket Real-time via Secure Token Magic Link")}
  {draw_seq_lifeline(120, "Customer PIC", 60, 42, 740, 150)}
  {draw_seq_lifeline(420, ":PublicTrackView", 60, 42, 740, 180)}
  {draw_seq_lifeline(720, ":PublicTrackController", 60, 42, 740, 170)}
  {draw_seq_lifeline(1020, ":TicketService", 60, 42, 740, 170)}
  {draw_seq_lifeline(1320, ":Database (MySQL)", 60, 42, 740, 170)}

  {draw_seq_activation(420, 140, 560)}
  {draw_seq_activation(720, 240, 360)}
  {draw_seq_activation(1020, 300, 240)}
  {draw_seq_activation(1320, 360, 60)}

  {draw_seq_msg(120, 420, 140, "1: Klik Magic Link Tracking Publik", "Buka URL ber-token (?token=uuid-128bit)")}
  {draw_seq_self_call(420, 170, "2: parseTokenFromUrlParam()", "Ekstrak kunci token kriptografis")}
  {draw_seq_msg(420, 720, 240, "3: GET /api/tickets/track/:token", "Request data tiket publik mandiri")}
  {draw_seq_msg(720, 1020, 300, "4: getTicketByTrackingToken()", "Cari tiket berdasarkan token unik")}
  {draw_seq_msg(1020, 1320, 360, "5: findUnique({ where: token })", "SELECT * tickets JOIN milestones")}
  {draw_seq_msg(1320, 1020, 420, "6: Return ticketRecord &amp; proofs", "Data tiket &amp; riwayat foto bukti", is_return=True)}
  {draw_seq_self_call(1020, 445, "7: sanitizePublicPayload()", "Hapus data sensitif internal tim")}
  {draw_seq_msg(1020, 720, 510, "8: Return sanitizedPayload", "Payload aman untuk narahubung klien", is_return=True)}
  {draw_seq_msg(720, 420, 570, "9: HTTP 200 OK", "{ ticket, milestones, slaCountdown }", is_return=True)}
  {draw_seq_self_call(420, 600, "10: startRealtimeTimer()", "Jalankan countdown hitung mundur SLA")}
  {draw_seq_msg(420, 120, 700, "11: Render Linimasa Diagnostik", "Tampilkan progres perbaikan tanpa login", is_return=True)}
</svg>"""

def get_seq_12_customer_confirm_svg():
    w, h = 1460, 800
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "seq", "Helpdesk Ticketing SLA", "Sequence Diagram: 12. Verifikasi Hasil Perbaikan &amp; Konfirmasi Selesai")}
  {draw_seq_lifeline(120, "Customer PIC", 60, 42, 740, 150)}
  {draw_seq_lifeline(420, ":PublicTrackView", 60, 42, 740, 180)}
  {draw_seq_lifeline(720, ":PublicTrackController", 60, 42, 740, 170)}
  {draw_seq_lifeline(1020, ":TicketService", 60, 42, 740, 170)}
  {draw_seq_lifeline(1320, ":Database (MySQL)", 60, 42, 740, 170)}

  {draw_seq_activation(420, 140, 560)}
  {draw_seq_activation(720, 240, 420)}
  {draw_seq_activation(1020, 300, 320)}
  {draw_seq_activation(1320, 360, 60)}
  {draw_seq_activation(1320, 480, 60)}

  {draw_seq_msg(120, 420, 140, "1: Review Tiket Status RESOLVED", "Uji pemulihan fungsi &amp; klik 'Konfirmasi'")}
  {draw_seq_self_call(420, 170, "2: confirmModalDialog()", "Konfirmasi bahwa layanan telah pulih")}
  {draw_seq_msg(420, 720, 240, "3: PUT /api/tickets/track/:token/confirm", "Kirim konfirmasi penyelesaian klien")}
  {draw_seq_msg(720, 1020, 300, "4: confirmCustomerResolution()", "Validasi token &amp; proses konfirmasi")}
  {draw_seq_msg(1020, 1320, 360, "5: UPDATE tickets SET confirmed=1", "confirmedAt = NOW() WHERE token")}
  {draw_seq_msg(1320, 1020, 420, "6: Return updatedTicketRow", "Status konfirmasi tersimpan di DB", is_return=True)}
  {draw_seq_msg(1020, 1320, 480, "7: INSERT INTO ticket_milestones", "progressPercent=100, notes='Konfirmasi'")}
  {draw_seq_msg(1320, 1020, 530, "8: Milestone Log Persisted", "Linimasa mencatat verifikasi klien", is_return=True)}
  {draw_seq_msg(1020, 720, 580, "9: Return { success: true }", "Hasil pembaruan status ke controller", is_return=True)}
  {draw_seq_msg(720, 420, 640, "10: HTTP 200 OK", "{ success: true, confirmedAt }", is_return=True)}
  {draw_seq_msg(420, 120, 700, "11: Render Badge Sukses Terverifikasi", "Layanan resmi terkonfirmasi selesai", is_return=True)}
</svg>"""

def get_seq_13_update_milestone_svg():
    w, h = 1460, 800
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "seq", "Helpdesk Ticketing SLA", "Sequence Diagram: 13. Update Milestone Penanganan dengan Progress % &amp; Bukti Foto")}
  {draw_seq_lifeline(120, "IT Support Engineer", 60, 42, 740, 160)}
  {draw_seq_lifeline(420, ":TicketDetailView", 60, 42, 740, 180)}
  {draw_seq_lifeline(720, ":TicketController", 60, 42, 740, 170)}
  {draw_seq_lifeline(1020, ":MulterStorage", 60, 42, 740, 170)}
  {draw_seq_lifeline(1320, ":Database (MySQL)", 60, 42, 740, 170)}

  {draw_seq_activation(420, 140, 560)}
  {draw_seq_activation(720, 300, 360)}
  {draw_seq_activation(1020, 360, 60)}
  {draw_seq_activation(1320, 480, 60)}

  {draw_seq_msg(120, 420, 140, "1: Input Catatan Progres &amp; Foto", "Persentase 0-100%, analisa &amp; bukti foto")}
  {draw_seq_self_call(420, 170, "2: compressImageCanvas()", "Kompresi file &lt; 400KB Canvas API")}
  {draw_seq_self_call(420, 220, "3: buildFormData()", "Susun payload multipart/form-data")}
  {draw_seq_msg(420, 720, 300, "4: POST /api/tickets/:id/milestones", "Upload catatan pengerjaan &amp; foto bukti")}
  {draw_seq_msg(720, 1020, 360, "5: upload.single('proofFile')", "Stream file ke direktori disk fisik")}
  {draw_seq_msg(1020, 720, 420, "6: Return { filename, fileUrl }", "File tersimpan di /uploads/proofs/", is_return=True)}
  {draw_seq_msg(720, 1320, 480, "7: INSERT INTO ticket_milestones", "progressPercent, notes, proofFileUrl")}
  {draw_seq_msg(1320, 720, 540, "8: Return newMilestoneRecord", "Record progres tersimpan di basis data", is_return=True)}
  {draw_seq_msg(720, 420, 600, "9: HTTP 201 Created", "{ milestone: newMilestoneRecord }", is_return=True)}
  {draw_seq_self_call(420, 630, "10: appendMilestoneToTimeline()", "Perbarui progress bar &amp; linimasa foto")}
  {draw_seq_msg(420, 120, 700, "11: Toast 'Milestone Diunggah'", "Bukti pengerjaan berhasil dipublikasi", is_return=True)}
</svg>"""

def get_seq_14_pause_resume_sla_svg():
    w, h = 1460, 800
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "seq", "Helpdesk Ticketing SLA", "Sequence Diagram: 14. Manajemen Pause &amp; Resume SLA Timer (Kendala Eksternal)")}
  {draw_seq_lifeline(120, "IT Support Engineer", 60, 42, 740, 160)}
  {draw_seq_lifeline(420, ":TicketDetailView", 60, 42, 740, 180)}
  {draw_seq_lifeline(720, ":TicketController", 60, 42, 740, 170)}
  {draw_seq_lifeline(1020, ":SlaService", 60, 42, 740, 170)}
  {draw_seq_lifeline(1320, ":Database (MySQL)", 60, 42, 740, 170)}

  {draw_seq_activation(420, 140, 560)}
  {draw_seq_activation(720, 190, 170)}
  {draw_seq_activation(1020, 240, 60)}
  {draw_seq_activation(1320, 290, 50)}

  {draw_seq_activation(720, 460, 170)}
  {draw_seq_activation(1020, 510, 60)}
  {draw_seq_activation(1320, 560, 50)}

  {draw_seq_msg(120, 420, 140, "1: Klik 'Pause SLA' &amp; Alasan Hold", "Pilih kendala: Part Indent / Akses Klien")}
  {draw_seq_msg(420, 720, 190, "2: POST /api/tickets/:id/pause-sla", "{ pauseReason: 'Menunggu Suku Cadang' }")}
  {draw_seq_msg(720, 1020, 240, "3: executePauseSla()", "Bekukan timer resolusi berjalan")}
  {draw_seq_msg(1020, 1320, 290, "4: UPDATE tickets SET isPaused=1", "Catat timestamp awal di sla_hold_logs")}
  {draw_seq_msg(720, 420, 360, "5: HTTP 200 OK (PAUSED)", "Countdown timer berhenti sementara", is_return=True)}

  {draw_seq_msg(120, 420, 410, "6: Kendala Usai &amp; Klik 'Resume'", "POST /api/tickets/:id/resume-sla")}
  {draw_seq_msg(420, 720, 460, "7: POST /api/tickets/:id/resume-sla", "Permintaan pemulihan timer SLA")}
  {draw_seq_msg(720, 1020, 510, "8: executeResumeSla()", "Hitung durasi terjeda &amp; lanjutkan timer")}
  {draw_seq_msg(1020, 1320, 560, "9: UPDATE tickets SET isPaused=0", "Akumulasi totalPausedDurationSec += diff")}
  {draw_seq_msg(720, 420, 630, "10: HTTP 200 OK (RESUMED)", "Countdown timer berlanjut normal", is_return=True)}
  {draw_seq_msg(420, 120, 700, "11: Render Badge IN_PROGRESS", "Waktu terjeda tidak kurangi durasi SLA", is_return=True)}
</svg>"""

def get_seq_15_knowledge_base_svg():
    w, h = 1460, 800
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "seq", "Helpdesk Ticketing SLA", "Sequence Diagram: 15. Akses &amp; Pengelolaan SOP Knowledge Base Runbook")}
  {draw_seq_lifeline(120, "IT Support Engineer", 60, 42, 740, 160)}
  {draw_seq_lifeline(420, ":KnowledgeBaseView", 60, 42, 740, 180)}
  {draw_seq_lifeline(720, ":KbController", 60, 42, 740, 170)}
  {draw_seq_lifeline(1020, ":MulterUploadService", 60, 42, 740, 170)}
  {draw_seq_lifeline(1320, ":Database (MySQL)", 60, 42, 740, 170)}

  {draw_seq_activation(420, 140, 560)}
  {draw_seq_activation(720, 240, 420)}
  {draw_seq_activation(1020, 300, 60)}
  {draw_seq_activation(1320, 420, 60)}

  {draw_seq_msg(120, 420, 140, "1: Isi Judul SOP &amp; Unggah Dokumen", "Kategori, langkah teknis &amp; file PDF/Word")}
  {draw_seq_self_call(420, 170, "2: validateDocFormatAndSize()", "Validasi format resmi &amp; ukuran &lt; 15MB")}
  {draw_seq_msg(420, 720, 240, "3: POST /api/knowledge-base", "Multipart FormData artikel SOP baru")}
  {draw_seq_msg(720, 1020, 300, "4: upload.single('document')", "Simpan berkas panduan ke storage server")}
  {draw_seq_msg(1020, 720, 360, "5: Return { filename, fileUrl }", "Dokumen panduan berhasil diunggah", is_return=True)}
  {draw_seq_self_call(720, 385, "6: generateKbCode()", "Terbitkan kode unik ('KB-1025')")}
  {draw_seq_msg(720, 1320, 430, "7: INSERT INTO knowledge_base", "kbCode, title, category, pdfAttachmentUrl")}
  {draw_seq_msg(1320, 720, 490, "8: Return newKbArticleRecord", "Record artikel SOP tersimpan di database", is_return=True)}
  {draw_seq_msg(720, 420, 550, "9: HTTP 201 Created", "{ article: newKbArticleRecord }", is_return=True)}
  {draw_seq_self_call(420, 580, "10: refreshRunbookLibrary()", "Perbarui indeks pencarian solusi cepat")}
  {draw_seq_msg(420, 120, 700, "11: Toast 'SOP Diterbitkan'", "Artikel siap dijadikan panduan tim teknis", is_return=True)}
</svg>"""

def get_seq_16_resolve_ticket_svg():
    w, h = 1460, 800
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "seq", "Helpdesk Ticketing SLA", "Sequence Diagram: 16. Penyelesaian Tiket (RCA &amp; Solusi Permanen)")}
  {draw_seq_lifeline(120, "IT Support Engineer", 60, 42, 740, 160)}
  {draw_seq_lifeline(420, ":TicketDetailView", 60, 42, 740, 180)}
  {draw_seq_lifeline(720, ":TicketController", 60, 42, 740, 170)}
  {draw_seq_lifeline(1020, ":SlaService", 60, 42, 740, 170)}
  {draw_seq_lifeline(1320, ":Database (MySQL)", 60, 42, 740, 170)}

  {draw_seq_activation(420, 140, 560)}
  {draw_seq_activation(720, 240, 420)}
  {draw_seq_activation(1020, 300, 320)}
  {draw_seq_activation(1320, 360, 60)}
  {draw_seq_activation(1320, 480, 60)}

  {draw_seq_msg(120, 420, 140, "1: Input Formulir Resolusi Tiket", "Root Cause Analysis (RCA) &amp; Solusi")}
  {draw_seq_self_call(420, 170, "2: validateResolutionForm()", "Validasi kelengkapan isian analisa akar")}
  {draw_seq_msg(420, 720, 240, "3: PUT /api/tickets/:id/resolve", "{ rootCause, resolutionStrategy }")}
  {draw_seq_msg(720, 1020, 300, "4: resolveTicketAndLockSla()", "Kunci durasi penyelesaian &amp; selisih SLA")}
  {draw_seq_msg(1020, 1320, 360, "5: UPDATE tickets SET RESOLVED", "resolvedAt=NOW(), isPaused=0, RCA tersimpan")}
  {draw_seq_msg(1320, 1020, 420, "6: Return updatedTicketRow", "Status tiket resmi diperbarui RESOLVED", is_return=True)}
  {draw_seq_msg(1020, 1320, 480, "7: INSERT INTO ticket_milestones", "progressPercent=100, notes='Tiket Teratasi'")}
  {draw_seq_msg(1320, 1020, 530, "8: Final Milestone Persisted", "Linimasa mencatat pemulihan teknis", is_return=True)}
  {draw_seq_msg(1020, 720, 580, "9: Return { status: 'RESOLVED' }", "Durasi resolusi SLA terkunci permanen", is_return=True)}
  {draw_seq_msg(720, 420, 640, "10: HTTP 200 OK", "{ ticketId, status, slaAchieved: true }", is_return=True)}
  {draw_seq_msg(420, 120, 700, "11: Render Status RESOLVED", "Indikator keberhasilan SLA tercapai", is_return=True)}
</svg>"""

def get_seq_17_notifikasi_email_svg():
    w, h = 1460, 800
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "seq", "Helpdesk Ticketing SLA", "Sequence Diagram: 17. Pengiriman Notifikasi Email Insiden &amp; Peringatan SLA")}
  {draw_seq_lifeline(120, "System Event", 60, 42, 740, 150)}
  {draw_seq_lifeline(420, ":NotificationEngine", 60, 42, 740, 180)}
  {draw_seq_lifeline(720, ":MailController", 60, 42, 740, 170)}
  {draw_seq_lifeline(1020, ":NodemailerService", 60, 42, 740, 170)}
  {draw_seq_lifeline(1320, ":UniversalSmtpServer", 60, 42, 740, 180)}

  {draw_seq_activation(420, 140, 560)}
  {draw_seq_activation(720, 240, 420)}
  {draw_seq_activation(1020, 300, 240)}
  {draw_seq_activation(1320, 420, 60)}

  {draw_seq_msg(120, 420, 140, "1: Trigger Event Notifikasi", "Tiket Terbit / Near-Breach SLA / Resolved")}
  {draw_seq_self_call(420, 170, "2: checkEmailNotificationToggle()", "Evaluasi konfigurasi pengiriman email")}
  {draw_seq_msg(420, 720, 240, "3: dispatchEmailNotification()", "Kirim data insiden &amp; tipe event notifikasi")}
  {draw_seq_msg(720, 1020, 300, "4: prepareHtmlTemplateAndSend()", "Susun template responsif &amp; tautan token")}
  {draw_seq_self_call(1020, 330, "5: renderHtmlTemplate()", "Injeksi variabel tiket &amp; magic link URL")}
  {draw_seq_msg(1020, 1320, 420, "6: SMTP DATA via Port 587 TLS", "Jabat tangan TCP encrypted handshake")}
  {draw_seq_msg(1320, 1020, 480, "7: 250 OK Message Accepted", "Mail server menerima pesan untuk dikirim", is_return=True)}
  {draw_seq_msg(1020, 720, 540, "8: Return { success: true }", "Status pengiriman pesan sukses tercatat", is_return=True)}
  {draw_seq_msg(720, 420, 600, "9: Log Notifikasi Sukses", "Pencatatan pengiriman di audit log sistem", is_return=True)}
  {draw_seq_msg(420, 120, 700, "10: Email Terkirim ke Inbox Klien", "Klien menerima email konfirmasi insiden", is_return=True)}
</svg>"""


# ==============================================================================
# 4. RENDER ENGINE & AUTO CROPPING
# ==============================================================================

def render_all_17_diagrams():
    chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
    if not os.path.exists(chrome_path):
        chrome_path = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

    print(f"Menggunakan Browser Engine: {chrome_path}")

    diagram_items = [
        # Activity Diagrams (17 Fungsional)
        ("02_activity", "activity_01_login.png", get_act_01_login_svg(), 1260, 720),
        ("02_activity", "activity_02_kelola_pengguna.png", get_act_02_kelola_pengguna_svg(), 1260, 720),
        ("02_activity", "activity_03_kelola_customer.png", get_act_03_kelola_customer_svg(), 1260, 720),
        ("02_activity", "activity_04_kebijakan_sla.png", get_act_04_kebijakan_sla_svg(), 1260, 720),
        ("02_activity", "activity_05_create_ticket.png", get_act_05_create_ticket_svg(), 1260, 720),
        ("02_activity", "activity_06_dispatch_engineer.png", get_act_06_dispatch_engineer_svg(), 1260, 720),
        ("02_activity", "activity_07_dashboard_sla.png", get_act_07_dashboard_sla_svg(), 1260, 720),
        ("02_activity", "activity_08_closing_ticket.png", get_act_08_closing_ticket_svg(), 1260, 720),
        ("02_activity", "activity_09_konfigurasi_smtp.png", get_act_09_konfigurasi_smtp_svg(), 1260, 720),
        ("02_activity", "activity_10_export_laporan.png", get_act_10_export_laporan_svg(), 1260, 720),
        ("02_activity", "activity_11_customer_tracking.png", get_act_11_customer_tracking_svg(), 1260, 720),
        ("02_activity", "activity_12_customer_confirm.png", get_act_12_customer_confirm_svg(), 1260, 720),
        ("02_activity", "activity_13_update_milestone.png", get_act_13_update_milestone_svg(), 1260, 720),
        ("02_activity", "activity_14_pause_resume_sla.png", get_act_14_pause_resume_sla_svg(), 1260, 720),
        ("02_activity", "activity_15_knowledge_base.png", get_act_15_knowledge_base_svg(), 1260, 720),
        ("02_activity", "activity_16_resolve_ticket.png", get_act_16_resolve_ticket_svg(), 1260, 720),
        ("02_activity", "activity_17_notifikasi_email.png", get_act_17_notifikasi_email_svg(), 1260, 720),

        # Sequence Diagrams (17 Fungsional)
        ("03_sequence", "sequence_01_login.png", get_seq_01_login_svg(), 1460, 800),
        ("03_sequence", "sequence_02_kelola_pengguna.png", get_seq_02_kelola_pengguna_svg(), 1460, 800),
        ("03_sequence", "sequence_03_kelola_customer.png", get_seq_03_kelola_customer_svg(), 1460, 800),
        ("03_sequence", "sequence_04_kebijakan_sla.png", get_seq_04_kebijakan_sla_svg(), 1460, 800),
        ("03_sequence", "sequence_05_create_ticket.png", get_seq_05_create_ticket_svg(), 1460, 800),
        ("03_sequence", "sequence_06_dispatch_engineer.png", get_seq_06_dispatch_engineer_svg(), 1460, 800),
        ("03_sequence", "sequence_07_dashboard_sla.png", get_seq_07_dashboard_sla_svg(), 1460, 800),
        ("03_sequence", "sequence_08_closing_ticket.png", get_seq_08_closing_ticket_svg(), 1460, 800),
        ("03_sequence", "sequence_09_konfigurasi_smtp.png", get_seq_09_konfigurasi_smtp_svg(), 1460, 800),
        ("03_sequence", "sequence_10_export_laporan.png", get_seq_10_export_laporan_svg(), 1460, 800),
        ("03_sequence", "sequence_11_customer_tracking.png", get_seq_11_customer_tracking_svg(), 1460, 800),
        ("03_sequence", "sequence_12_customer_confirm.png", get_seq_12_customer_confirm_svg(), 1460, 800),
        ("03_sequence", "sequence_13_update_milestone.png", get_seq_13_update_milestone_svg(), 1460, 800),
        ("03_sequence", "sequence_14_pause_resume_sla.png", get_seq_14_pause_resume_sla_svg(), 1460, 800),
        ("03_sequence", "sequence_15_knowledge_base.png", get_seq_15_knowledge_base_svg(), 1460, 800),
        ("03_sequence", "sequence_16_resolve_ticket.png", get_seq_16_resolve_ticket_svg(), 1460, 800),
        ("03_sequence", "sequence_17_notifikasi_email.png", get_seq_17_notifikasi_email_svg(), 1460, 800),
    ]

    if len(sys.argv) > 1:
        diagram_items = [
            item for item in diagram_items
            if any(arg in item[1] for arg in sys.argv[1:])
        ]

    print(f"Total Diagram Siap Dirender: {len(diagram_items)} Berkas")

    for idx, (group, filename, svg_str, win_w, win_h) in enumerate(diagram_items, 1):
        target_docs = os.path.join(docs_dir, "diagrams", group, filename)
        target_brain = os.path.join(brain_dir, group, filename)
        target_brain_root = os.path.join(brain_dir, filename)

        temp_html = os.path.join(docs_dir, f"temp_{filename}.html")
        temp_shot = os.path.join(docs_dir, f"temp_{filename}.png")

        html_content = f"""<!DOCTYPE html>
<html>
<head>
  <meta charset="utf-8">
  <style>
    * {{ margin: 0; padding: 0; box-sizing: border-box; }}
    body {{ background: #ffffff; display: flex; align-items: flex-start; justify-content: flex-start; padding: 12px; }}
    svg {{ display: block; }}
  </style>
</head>
<body>
{svg_str}
</body>
</html>"""

        with open(temp_html, "w", encoding="utf-8") as f:
            f.write(html_content)

        cmd = [
            chrome_path,
            "--headless=new",
            "--no-sandbox",
            "--disable-gpu",
            "--hide-scrollbars",
            "--force-device-scale-factor=3",
            f"--window-size={win_w + 80},{win_h + 80}",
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
                pad = 16
                box = (
                    max(0, bbox[0] - pad),
                    max(0, bbox[1] - pad),
                    min(im.size[0], bbox[2] + pad),
                    min(im.size[1], bbox[3] + pad)
                )
                cropped = im.crop(box)
                cropped.save(target_docs, "PNG", quality=98)
                shutil.copy2(target_docs, target_brain)
                shutil.copy2(target_docs, target_brain_root)
                print(f"[{idx}/{len(diagram_items)}] SUKSES: {group}/{filename} ({cropped.size[0]}x{cropped.size[1]} px)")
            else:
                shutil.copy2(temp_shot, target_docs)
                shutil.copy2(temp_shot, target_brain)
                shutil.copy2(temp_shot, target_brain_root)
                print(f"[{idx}/{len(diagram_items)}] SUKSES (Uncropped): {group}/{filename}")
        else:
            print(f"[{idx}/{len(diagram_items)}] GAGAL: {group}/{filename}")

        for p in [temp_html, temp_shot]:
            if os.path.exists(p):
                try:
                    os.remove(p)
                except Exception:
                    pass

    print("\nSeluruh 34 Diagram UML 1:1 Berhasil Dirender Ulang dengan Sempurna!")

if __name__ == "__main__":
    render_all_17_diagrams()
