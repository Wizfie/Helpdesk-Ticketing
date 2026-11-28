"""
Enterprise Architect (Sparx Systems) Compliant SVG Diagram Generator
Standard: UML 2.5 / SysML / ISO
Features:
- Official EA Diagram Frame with Header Tag (e.g., uc [package] ...)
- Official System Boundary with Actor placed externally
- Soft pastel Enterprise Architect color palette (#D8E8F8, #FFE6CC, #FEFEE6, #EBF2F8)
- Guaranteed zero overlapping (orthogonal routing, padded text labels with white halos)
- Proper UML stereotypes with guillemets «include» and «extend»
"""

def make_ea_frame(w, h, diagram_kind, package_name, diagram_title):
    tag_text = f"{diagram_kind} [package] {package_name} [{diagram_title}]"
    tab_w = max(320, len(tag_text) * 8.0 + 30)
    return f'''
  <!-- EA Diagram Frame -->
  <rect x="8" y="8" width="{w-16}" height="{h-16}" fill="#ffffff" stroke="#334155" stroke-width="1.6"/>
  <!-- EA Top-Left Folded Header Tab -->
  <path d="M 8 8 L 8 32 L {tab_w} 32 L {tab_w + 14} 20 L {tab_w + 14} 8 Z" fill="#ffffff" stroke="#334155" stroke-width="1.6"/>
  <text x="16" y="24" font-family="'Segoe UI', Arial, sans-serif" font-size="9.5pt" font-weight="700" fill="#0F172A">{tag_text}</text>
'''

def draw_ea_actor(x, y, name, role=""):
    sub_text = f'<text x="{x}" y="{y + 84}" font-family="\'Segoe UI\', Arial, sans-serif" font-size="9pt" font-weight="600" fill="#1E293B" text-anchor="middle">{role}</text>' if role else ''
    return f'''
  <g id="actor_{name.replace(' ', '_').replace('/', '_')}">
    <!-- Head with print-safe cream fill -->
    <circle cx="{x}" cy="{y}" r="13" fill="#FFFBEB" stroke="#1E3A5F" stroke-width="2.0"/>
    <!-- Body -->
    <line x1="{x}" y1="{y + 13}" x2="{x}" y2="{y + 38}" stroke="#1E3A5F" stroke-width="2.0"/>
    <!-- Arms -->
    <line x1="{x - 20}" y1="{y + 22}" x2="{x + 20}" y2="{y + 22}" stroke="#1E3A5F" stroke-width="2.0"/>
    <!-- Legs -->
    <line x1="{x}" y1="{y + 38}" x2="{x - 15}" y2="{y + 58}" stroke="#1E3A5F" stroke-width="2.0"/>
    <line x1="{x}" y1="{y + 38}" x2="{x + 15}" y2="{y + 58}" stroke="#1E3A5F" stroke-width="2.0"/>
    <!-- Label -->
    <text x="{x}" y="{y + 69}" font-family="'Segoe UI', Arial, sans-serif" font-size="10pt" font-weight="bold" fill="#000000" text-anchor="middle">{name}</text>
    {sub_text}
  </g>
'''

def draw_ea_usecase(x, y, text_lines, code="", rx=120, ry=32):
    code_svg = f'<text x="{x}" y="{y - 11}" font-family="\'Segoe UI\', Arial, sans-serif" font-size="8.5pt" font-weight="bold" fill="#1E40AF" text-anchor="middle">{code}</text>' if code else ''
    if len(text_lines) == 1:
        txt_svg = f'<text x="{x}" y="{y + (6 if code else 5)}" font-family="\'Segoe UI\', Arial, sans-serif" font-size="10.5pt" font-weight="700" fill="#000000" text-anchor="middle">{text_lines[0]}</text>'
    else:
        if code:
            txt_svg = f'''<text x="{x}" y="{y + 3}" font-family="'Segoe UI', Arial, sans-serif" font-size="9pt" font-weight="600" fill="#000000" text-anchor="middle">{text_lines[0]}</text>
  <text x="{x}" y="{y + 17}" font-family="'Segoe UI', Arial, sans-serif" font-size="9pt" font-weight="600" fill="#000000" text-anchor="middle">{text_lines[1]}</text>'''
        else:
            txt_svg = f'''<text x="{x}" y="{y - 4}" font-family="'Segoe UI', Arial, sans-serif" font-size="9.5pt" font-weight="600" fill="#000000" text-anchor="middle">{text_lines[0]}</text>
  <text x="{x}" y="{y + 12}" font-family="'Segoe UI', Arial, sans-serif" font-size="9.5pt" font-weight="600" fill="#000000" text-anchor="middle">{text_lines[1]}</text>'''

    return f'''
  <g>
    <ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#F1F6FC" stroke="#1E3A5F" stroke-width="1.8"/>
    {code_svg}
    {txt_svg}
  </g>
'''

def draw_ea_stereo_line(x1, y1, x2, y2, stereo, is_include=True):
    # EA dashed line with guillemets «include» or «extend» and open arrowhead
    mx = (x1 + x2) / 2
    my = (y1 + y2) / 2
    tag = f"«{stereo}»"
    color = "#1E3A5F"
    return f'''
  <line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="1.8" stroke-dasharray="6,4" marker-end="url(#ea_open_arrow)"/>
  <rect x="{mx - 38}" y="{my - 10}" width="76" height="20" fill="#ffffff" stroke="#64748B" stroke-width="1.0" rx="3"/>
  <text x="{mx}" y="{my + 4}" font-family="'Segoe UI', Arial, sans-serif" font-size="9pt" font-weight="600" font-style="italic" fill="#0F172A" text-anchor="middle">{tag}</text>
'''

def draw_ea_guard(x, y, text):
    # Guard condition badge [Ya] or [Tidak] with white background to avoid line collision
    w = max(34, len(text) * 8 + 14)
    return f'''
  <rect x="{x - w/2}" y="{y - 10}" width="{w}" height="20" fill="#ffffff" stroke="#475569" stroke-width="1.1" rx="3"/>
  <text x="{x}" y="{y + 4}" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="bold" fill="#000000" text-anchor="middle">[{text}]</text>
'''

def get_defs():
    return '''
  <defs>
    <!-- EA Open Arrowhead (UML Dependency / Include / Extend) -->
    <marker id="ea_open_arrow" markerWidth="11" markerHeight="9" refX="9.5" refY="4.5" orient="auto">
      <path d="M 0 0 L 9.5 4.5 L 0 9" fill="none" stroke="#1E3A5F" stroke-width="1.8"/>
    </marker>
    <!-- EA Solid Arrowhead (Activity / Control Flow) -->
    <marker id="ea_solid_arrow" markerWidth="9" markerHeight="7" refX="8" refY="3.5" orient="auto">
      <polygon points="0 0, 9 3.5, 0 7" fill="#1E3A5F"/>
    </marker>
    <!-- Return Message Open Arrow -->
    <marker id="ea_return_arrow" markerWidth="10" markerHeight="8" refX="8.5" refY="4" orient="auto">
      <path d="M 0 0 L 8.5 4 L 0 8" fill="none" stroke="#334155" stroke-width="1.8"/>
    </marker>
    <!-- Async Message Open Arrow -->
    <marker id="ea_async_arrow" markerWidth="10" markerHeight="8" refX="8.5" refY="4" orient="auto">
      <path d="M 0 0 L 8.5 4 L 0 8" fill="none" stroke="#166534" stroke-width="1.8"/>
    </marker>
  </defs>
'''

# ================= 1. USE CASE DIAGRAM (EXACT EA COMPLIANCE) =================
def get_use_case_diagram_svg():
    w = 1280
    h = 895
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <!-- Canvas -->
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "uc", "Helpdesk Ticketing", "Use Case Model")}

  <!-- System Boundary / Subject (Official EA Style) -->
  <rect x="205" y="50" width="870" height="820" fill="#FFFFFF" stroke="#334155" stroke-width="1.8"/>
  <!-- Boundary Header Box -->
  <rect x="205" y="50" width="870" height="34" fill="#E4EEF9" stroke="#334155" stroke-width="1.8"/>
  <text x="640" y="72" font-family="'Segoe UI', Arial, sans-serif" font-size="11pt" font-weight="bold" fill="#000000" text-anchor="middle">Sistem Helpdesk Ticketing (PT Global Transformasi Teknologi)</text>

  <!-- ================= 2 AKTOR RESMI SISTEM (ROLE-BASED) ================= -->
  <!-- Kiri: Admin / CPIG (Service Delivery Lead) -->
  {draw_ea_actor(102, 265, "Admin / CPIG", "Service Delivery Lead")}

  <!-- Kanan: IT Support Engineer (Technical Specialist) -->
  {draw_ea_actor(1178, 265, "IT Support Engineer", "Technical Specialist")}

  <!-- ================= USE CASES DI DALAM BOUNDARY ================= -->
  <!-- TENGAH ATAS: SHARED ENTRY POINT (Admin & IT Engineer) - Login & Autentikasi -->
  {draw_ea_usecase(640, 125, ["Login & Autentikasi RBAC"], rx=132, ry=32)}

  <!-- KOLOM KIRI (Administrasi, Master Data, Dispatch, SLA - Akses Admin) -->
  {draw_ea_usecase(395, 235, ["Kelola Master Data &", "Konfigurasi SLA Policy"], rx=120, ry=32)}
  {draw_ea_usecase(395, 347, ["Pembuatan Tiket Baru &", "Auto Penomoran Format GTT"], rx=120, ry=32)}
  {draw_ea_usecase(395, 459, ["Dispatch & Penugasan", "Tiket ke Engineer"], rx=120, ry=32)}
  {draw_ea_usecase(395, 571, ["Monitoring SLA Realtime", "& Countdown Indikator"], rx=120, ry=32)}
  {draw_ea_usecase(395, 683, ["Tracking Status Tiket", "& Kuota Pelanggan"], rx=120, ry=32)}
  {draw_ea_usecase(395, 795, ["Export Laporan SLA PDF/XLS", "& Audit Log Keamanan"], rx=120, ry=32)}

  <!-- KOLOM KANAN (Operasional Teknis, Milestone, Eskalasi, Runbook - Akses Engineer) -->
  {draw_ea_usecase(885, 250, ["Log Milestone Pengerjaan", "& Upload Bukti File"], rx=120, ry=32)}
  {draw_ea_usecase(885, 385, ["Freeze Timer SLA Hold", "(Part Indent / Klien)"], rx=120, ry=32)}
  {draw_ea_usecase(885, 520, ["Eskalasi Tier Vendor OEM", "& Registrasi Case ID TAC"], rx=120, ry=32)}
  {draw_ea_usecase(885, 655, ["Resolusi & Closing Tiket", "(Root Cause & Tindakan)"], rx=120, ry=32)}
  {draw_ea_usecase(885, 790, ["Kelola ITIL Knowledge Base", "& Runbook Prosedur"], rx=120, ry=32)}

  <!-- ================= ASOSIASI AKTOR KE PINTU MASUK LOGIN ================= -->
  <!-- Admin / CPIG -> Login & Autentikasi RBAC -->
  <path d="M 128 280 L 175 280 L 175 110 L 524 110" fill="none" stroke="#1E293B" stroke-width="1.9"/>

  <!-- IT Support Engineer -> Login & Autentikasi RBAC -->
  <path d="M 1152 280 L 1105 280 L 1105 110 L 756 110" fill="none" stroke="#1E293B" stroke-width="1.9"/>

  <!-- ================= RELASI INCLUDE LOGIN KE USE CASE FUNGSIONAL ================= -->
  <!-- 1. Distribusi Hak Akses Admin (Login -> Kolom Kiri Use Case Admin) -->
  <path d="M 528 142 L 240 142 L 240 795" fill="none" stroke="#1E3A5F" stroke-width="1.8" stroke-dasharray="6,4"/>
  <!-- Label Stereotype Include pada Trunk Distribusi Admin -->
  <rect x="345" y="132" width="78" height="20" fill="#ffffff" stroke="#64748B" stroke-width="1.0" rx="3"/>
  <text x="384" y="146" font-family="'Segoe UI', Arial, sans-serif" font-size="9pt" font-weight="600" font-style="italic" fill="#0F172A" text-anchor="middle">«include»</text>

  <!-- Percabangan Horizontal ke 6 Use Case Admin -->
  <line x1="240" y1="235" x2="275" y2="235" stroke="#1E3A5F" stroke-width="1.8" stroke-dasharray="5,3" marker-end="url(#ea_open_arrow)"/>
  <line x1="240" y1="347" x2="275" y2="347" stroke="#1E3A5F" stroke-width="1.8" stroke-dasharray="5,3" marker-end="url(#ea_open_arrow)"/>
  <line x1="240" y1="459" x2="275" y2="459" stroke="#1E3A5F" stroke-width="1.8" stroke-dasharray="5,3" marker-end="url(#ea_open_arrow)"/>
  <line x1="240" y1="571" x2="275" y2="571" stroke="#1E3A5F" stroke-width="1.8" stroke-dasharray="5,3" marker-end="url(#ea_open_arrow)"/>
  <line x1="240" y1="683" x2="275" y2="683" stroke="#1E3A5F" stroke-width="1.8" stroke-dasharray="5,3" marker-end="url(#ea_open_arrow)"/>
  <line x1="240" y1="795" x2="275" y2="795" stroke="#1E3A5F" stroke-width="1.8" stroke-dasharray="5,3" marker-end="url(#ea_open_arrow)"/>

  <!-- 2. Distribusi Hak Akses Engineer (Login -> Kolom Kanan Use Case Engineer) -->
  <path d="M 752 142 L 1040 142 L 1040 790" fill="none" stroke="#1E3A5F" stroke-width="1.8" stroke-dasharray="6,4"/>
  <!-- Label Stereotype Include pada Trunk Distribusi Engineer -->
  <rect x="857" y="132" width="78" height="20" fill="#ffffff" stroke="#64748B" stroke-width="1.0" rx="3"/>
  <text x="896" y="146" font-family="'Segoe UI', Arial, sans-serif" font-size="9pt" font-weight="600" font-style="italic" fill="#0F172A" text-anchor="middle">«include»</text>

  <!-- Percabangan Horizontal ke 5 Use Case Engineer -->
  <line x1="1040" y1="250" x2="1005" y2="250" stroke="#1E3A5F" stroke-width="1.8" stroke-dasharray="5,3" marker-end="url(#ea_open_arrow)"/>
  <line x1="1040" y1="385" x2="1005" y2="385" stroke="#1E3A5F" stroke-width="1.8" stroke-dasharray="5,3" marker-end="url(#ea_open_arrow)"/>
  <line x1="1040" y1="520" x2="1005" y2="520" stroke="#1E3A5F" stroke-width="1.8" stroke-dasharray="5,3" marker-end="url(#ea_open_arrow)"/>
  <line x1="1040" y1="655" x2="1005" y2="655" stroke="#1E3A5F" stroke-width="1.8" stroke-dasharray="5,3" marker-end="url(#ea_open_arrow)"/>
  <line x1="1040" y1="790" x2="1005" y2="790" stroke="#1E3A5F" stroke-width="1.8" stroke-dasharray="5,3" marker-end="url(#ea_open_arrow)"/>

  <!-- ================= RELASI INTERNAL (INCLUDE & EXTEND) ================= -->
  <!-- Pembuatan Tiket Baru Include Monitoring SLA Realtime -->
  <path d="M 515 347 L 570 347 L 570 571 L 515 571" fill="none" stroke="#1E3A5F" stroke-width="1.8" stroke-dasharray="6,4" marker-end="url(#ea_open_arrow)"/>
  <rect x="532" y="449" width="76" height="20" fill="#ffffff" stroke="#64748B" stroke-width="1.0" rx="3"/>
  <text x="570" y="463" font-family="'Segoe UI', Arial, sans-serif" font-size="9pt" font-weight="600" font-style="italic" fill="#0F172A" text-anchor="middle">«include»</text>

  <!-- Freeze Timer SLA Hold Extend Log Milestone Pengerjaan -->
  <line x1="885" y1="353" x2="885" y2="282" stroke="#1E3A5F" stroke-width="1.8" stroke-dasharray="6,4" marker-end="url(#ea_open_arrow)"/>
  <rect x="847" y="307" width="76" height="20" fill="#ffffff" stroke="#64748B" stroke-width="1.0" rx="3"/>
  <text x="885" y="321" font-family="'Segoe UI', Arial, sans-serif" font-size="9pt" font-weight="600" font-style="italic" fill="#0F172A" text-anchor="middle">«extend»</text>

  <!-- Eskalasi Tier Vendor Extend Log Milestone Pengerjaan -->
  <path d="M 765 520 L 710 520 L 710 250 L 765 250" fill="none" stroke="#1E3A5F" stroke-width="1.8" stroke-dasharray="6,4" marker-end="url(#ea_open_arrow)"/>
  <rect x="672" y="375" width="76" height="20" fill="#ffffff" stroke="#64748B" stroke-width="1.0" rx="3"/>
  <text x="710" y="389" font-family="'Segoe UI', Arial, sans-serif" font-size="9pt" font-weight="600" font-style="italic" fill="#0F172A" text-anchor="middle">«extend»</text>

  <!-- Kelola ITIL Knowledge Base Extend Resolusi & Closing Tiket -->
  <line x1="885" y1="758" x2="885" y2="687" stroke="#1E3A5F" stroke-width="1.8" stroke-dasharray="6,4" marker-end="url(#ea_open_arrow)"/>
  <rect x="847" y="712" width="76" height="20" fill="#ffffff" stroke="#64748B" stroke-width="1.0" rx="3"/>
  <text x="885" y="726" font-family="'Segoe UI', Arial, sans-serif" font-size="9pt" font-weight="600" font-style="italic" fill="#0F172A" text-anchor="middle">«extend»</text>

</svg>'''
    return svg

# ================= 2. ACTIVITY DIAGRAM SISTEM BERJALAN =================
def get_activity_diagram_sistem_berjalan_svg():
    w = 1220
    h = 650
    col_w = 240
    x0 = 10
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "act", "Helpdesk Ticketing", "Activity Alur Berjalan Existing")}

  <!-- Swimlanes (EA Partition Style) -->
  <!-- Headers -->
  <rect x="{x0}" y="45" width="{col_w}" height="44" fill="#E4EEF9" stroke="#334155" stroke-width="1.6"/>
  <text x="{x0 + col_w/2}" y="64" font-family="'Segoe UI', Arial, sans-serif" font-size="9.5pt" font-weight="bold" fill="#000000" text-anchor="middle">User / Client</text>
  <text x="{x0 + col_w/2}" y="80" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="600" fill="#1E293B" text-anchor="middle">(Employee)</text>

  <rect x="{x0 + col_w}" y="45" width="{col_w}" height="44" fill="#E4EEF9" stroke="#334155" stroke-width="1.6"/>
  <text x="{x0 + 1.5*col_w}" y="64" font-family="'Segoe UI', Arial, sans-serif" font-size="9.5pt" font-weight="bold" fill="#000000" text-anchor="middle">IT Support / Engineer</text>
  <text x="{x0 + 1.5*col_w}" y="80" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="600" fill="#1E293B" text-anchor="middle">(Support Team)</text>

  <rect x="{x0 + 2*col_w}" y="45" width="{col_w}" height="44" fill="#E4EEF9" stroke="#334155" stroke-width="1.6"/>
  <text x="{x0 + 2.5*col_w}" y="64" font-family="'Segoe UI', Arial, sans-serif" font-size="9.5pt" font-weight="bold" fill="#000000" text-anchor="middle">Koordinasi / Eskalasi</text>
  <text x="{x0 + 2.5*col_w}" y="80" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="600" fill="#1E293B" text-anchor="middle">(Internal / Vendor)</text>

  <rect x="{x0 + 3*col_w}" y="45" width="{col_w}" height="44" fill="#E4EEF9" stroke="#334155" stroke-width="1.6"/>
  <text x="{x0 + 3.5*col_w}" y="64" font-family="'Segoe UI', Arial, sans-serif" font-size="9.5pt" font-weight="bold" fill="#000000" text-anchor="middle">Penanganan Kendala</text>
  <text x="{x0 + 3.5*col_w}" y="80" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="600" fill="#1E293B" text-anchor="middle">(IT Support / Engineer)</text>

  <rect x="{x0 + 4*col_w}" y="45" width="{col_w}" height="44" fill="#E4EEF9" stroke="#334155" stroke-width="1.6"/>
  <text x="{x0 + 4.5*col_w}" y="64" font-family="'Segoe UI', Arial, sans-serif" font-size="9.5pt" font-weight="bold" fill="#000000" text-anchor="middle">Dokumentasi &amp; Pelaporan</text>
  <text x="{x0 + 4.5*col_w}" y="80" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="600" fill="#1E293B" text-anchor="middle">(IT Support / Admin)</text>

  <!-- Vertical Partition Boundaries -->
  <line x1="{x0}" y1="89" x2="{x0}" y2="{h-18}" stroke="#334155" stroke-width="1.4"/>
  <line x1="{x0 + col_w}" y1="89" x2="{x0 + col_w}" y2="{h-18}" stroke="#64748B" stroke-width="1.2"/>
  <line x1="{x0 + 2*col_w}" y1="89" x2="{x0 + 2*col_w}" y2="{h-18}" stroke="#64748B" stroke-width="1.2"/>
  <line x1="{x0 + 3*col_w}" y1="89" x2="{x0 + 3*col_w}" y2="{h-18}" stroke="#64748B" stroke-width="1.2"/>
  <line x1="{x0 + 4*col_w}" y1="89" x2="{x0 + 4*col_w}" y2="{h-18}" stroke="#64748B" stroke-width="1.2"/>
  <line x1="{x0 + 5*col_w}" y1="89" x2="{x0 + 5*col_w}" y2="{h-18}" stroke="#334155" stroke-width="1.4"/>

  <!-- ================= NODES ================= -->
  <!-- Col 1: Start -->
  <circle cx="{x0 + 120}" cy="120" r="11" fill="#000000"/>
  <line x1="{x0 + 120}" y1="131" x2="{x0 + 120}" y2="160" stroke="#1E3A5F" stroke-width="1.8" marker-end="url(#ea_solid_arrow)"/>

  <!-- Col 1: Mengalami Kendala -->
  <rect x="{x0 + 25}" y="160" width="190" height="48" rx="8" fill="#F1F6FC" stroke="#1E3A5F" stroke-width="1.8"/>
  <text x="{x0 + 120}" y="180" font-family="'Segoe UI', Arial, sans-serif" font-size="9pt" font-weight="600" fill="#000000" text-anchor="middle">Mengalami kendala /</text>
  <text x="{x0 + 120}" y="196" font-family="'Segoe UI', Arial, sans-serif" font-size="9pt" font-weight="600" fill="#000000" text-anchor="middle">permintaan bantuan IT</text>
  <line x1="{x0 + 120}" y1="208" x2="{x0 + 120}" y2="240" stroke="#1E3A5F" stroke-width="1.8" marker-end="url(#ea_solid_arrow)"/>

  <!-- Col 1: Menyampaikan Kendala -->
  <rect x="{x0 + 20}" y="240" width="200" height="58" rx="8" fill="#F1F6FC" stroke="#1E3A5F" stroke-width="1.8"/>
  <text x="{x0 + 120}" y="260" font-family="'Segoe UI', Arial, sans-serif" font-size="9pt" font-weight="600" fill="#000000" text-anchor="middle">Menyampaikan kendala via</text>
  <text x="{x0 + 120}" y="275" font-family="'Segoe UI', Arial, sans-serif" font-size="9pt" font-weight="600" fill="#000000" text-anchor="middle">WhatsApp / Email / Telepon</text>
  <text x="{x0 + 120}" y="289" font-family="'Segoe UI', Arial, sans-serif" font-size="8pt" font-weight="600" fill="#1E293B" text-anchor="middle">(atau lapor langsung)</text>

  <!-- Flow to Col 2 -->
  <path d="M {x0 + 220} 269 L {x0 + col_w + 120} 269 L {x0 + col_w + 120} 295" fill="none" stroke="#1E3A5F" stroke-width="1.8" marker-end="url(#ea_solid_arrow)"/>

  <!-- Col 2: Menerima info kendala -->
  <rect x="{x0 + col_w + 25}" y="295" width="190" height="48" rx="8" fill="#F1F6FC" stroke="#1E3A5F" stroke-width="1.8"/>
  <text x="{x0 + col_w + 120}" y="315" font-family="'Segoe UI', Arial, sans-serif" font-size="9pt" font-weight="600" fill="#000000" text-anchor="middle">Menerima informasi</text>
  <text x="{x0 + col_w + 120}" y="331" font-family="'Segoe UI', Arial, sans-serif" font-size="9pt" font-weight="600" fill="#000000" text-anchor="middle">kendala dari user</text>
  <line x1="{x0 + col_w + 120}" y1="343" x2="{x0 + col_w + 120}" y2="373" stroke="#1E3A5F" stroke-width="1.8" marker-end="url(#ea_solid_arrow)"/>

  <!-- Col 2: Decision 1 (Informasi lengkap?) -->
  <polygon points="{x0 + col_w + 120},373 {x0 + col_w + 198},397 {x0 + col_w + 120},421 {x0 + col_w + 42},397" fill="#FFFBEB" stroke="#1E3A5F" stroke-width="1.8"/>
  <text x="{x0 + col_w + 120}" y="401" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="bold" fill="#78350F" text-anchor="middle">Info Lengkap?</text>

  <!-- Tidak -> Meminta info tambahan (Col 1) -->
  <path d="M {x0 + col_w + 42} 397 L {x0 + 120} 397 L {x0 + 120} 442" fill="none" stroke="#1E3A5F" stroke-width="1.8" marker-end="url(#ea_solid_arrow)"/>
  {draw_ea_guard(x0 + col_w - 22, 397, "Tidak")}

  <!-- Col 1: Meminta info tambahan -->
  <rect x="{x0 + 25}" y="442" width="190" height="46" rx="8" fill="#F1F6FC" stroke="#1E3A5F" stroke-width="1.8"/>
  <text x="{x0 + 120}" y="462" font-family="'Segoe UI', Arial, sans-serif" font-size="9pt" font-weight="600" fill="#000000" text-anchor="middle">Meminta informasi</text>
  <text x="{x0 + 120}" y="478" font-family="'Segoe UI', Arial, sans-serif" font-size="9pt" font-weight="600" fill="#000000" text-anchor="middle">tambahan ke user</text>
  <!-- Loopback to Menyampaikan kendala -->
  <path d="M {x0 + 25} 465 L {x0 + 12} 465 L {x0 + 12} 269 L {x0 + 20} 269" fill="none" stroke="#1E3A5F" stroke-width="1.8" marker-end="url(#ea_solid_arrow)"/>

  <!-- Ya -> Analisa awal (Col 2) -->
  <line x1="{x0 + col_w + 120}" y1="421" x2="{x0 + col_w + 120}" y2="472" stroke="#1E3A5F" stroke-width="1.8" marker-end="url(#ea_solid_arrow)"/>
  {draw_ea_guard(x0 + col_w + 120, 444, "Ya")}

  <!-- Col 2: Analisa awal & klasifikasi -->
  <rect x="{x0 + col_w + 25}" y="472" width="190" height="48" rx="8" fill="#F1F6FC" stroke="#1E3A5F" stroke-width="1.8"/>
  <text x="{x0 + col_w + 120}" y="492" font-family="'Segoe UI', Arial, sans-serif" font-size="9pt" font-weight="600" fill="#000000" text-anchor="middle">Melakukan analisa awal</text>
  <text x="{x0 + col_w + 120}" y="508" font-family="'Segoe UI', Arial, sans-serif" font-size="9pt" font-weight="600" fill="#000000" text-anchor="middle">dan klasifikasi kendala</text>

  <!-- Flow to Decision 2 (Col 3) -->
  <path d="M {x0 + col_w + 120} 520 L {x0 + col_w + 120} 546 L {x0 + 2*col_w + 120} 546 L {x0 + 2*col_w + 120} 404" fill="none" stroke="#1E3A5F" stroke-width="1.8" marker-end="url(#ea_solid_arrow)"/>

  <!-- Col 3: Decision 2 (Perlu bantuan tim/vendor?) -->
  <polygon points="{x0 + 2*col_w + 120},356 {x0 + 2*col_w + 200},380 {x0 + 2*col_w + 120},404 {x0 + 2*col_w + 40},380" fill="#FFFBEB" stroke="#1E3A5F" stroke-width="1.8"/>
  <text x="{x0 + 2*col_w + 120}" y="384" font-family="'Segoe UI', Arial, sans-serif" font-size="8pt" font-weight="bold" fill="#78350F" text-anchor="middle">Bantuan Vendor?</text>

  <!-- Ya -> Koordinasi (Col 3) -->
  <line x1="{x0 + 2*col_w + 120}" y1="356" x2="{x0 + 2*col_w + 120}" y2="305" stroke="#1E3A5F" stroke-width="1.8" marker-end="url(#ea_solid_arrow)"/>
  {draw_ea_guard(x0 + 2*col_w + 120, 333, "Ya")}

  <!-- Col 3: Koordinasi Vendor -->
  <rect x="{x0 + 2*col_w + 20}" y="246" width="200" height="58" rx="8" fill="#F1F6FC" stroke="#1E3A5F" stroke-width="1.8"/>
  <text x="{x0 + 2*col_w + 120}" y="266" font-family="'Segoe UI', Arial, sans-serif" font-size="9pt" font-weight="600" fill="#000000" text-anchor="middle">Koordinasi dengan teknisi /</text>
  <text x="{x0 + 2*col_w + 120}" y="281" font-family="'Segoe UI', Arial, sans-serif" font-size="9pt" font-weight="600" fill="#000000" text-anchor="middle">vendor (network, sysadmin)</text>
  <text x="{x0 + 2*col_w + 120}" y="295" font-family="'Segoe UI', Arial, sans-serif" font-size="8pt" font-weight="600" fill="#1E293B" text-anchor="middle">(third party external)</text>

  <!-- Flow Koordinasi -> Penanganan Kendala (Col 4) -->
  <path d="M {x0 + 2*col_w + 220} 275 L {x0 + 3*col_w + 120} 275 L {x0 + 3*col_w + 120} 305" fill="none" stroke="#1E3A5F" stroke-width="1.8" marker-end="url(#ea_solid_arrow)"/>

  <!-- Decision 2: Tidak -> Penanganan Kendala (Col 4) -->
  <path d="M {x0 + 2*col_w + 200} 380 L {x0 + 3*col_w + 120} 380 L {x0 + 3*col_w + 120} 353" fill="none" stroke="#1E3A5F" stroke-width="1.8" marker-end="url(#ea_solid_arrow)"/>
  {draw_ea_guard(x0 + 2*col_w + 220, 380, "Tidak")}

  <!-- Col 4: Melakukan Penanganan Kendala -->
  <rect x="{x0 + 3*col_w + 25}" y="305" width="190" height="48" rx="8" fill="#F1F6FC" stroke="#1E3A5F" stroke-width="1.8"/>
  <text x="{x0 + 3*col_w + 120}" y="325" font-family="'Segoe UI', Arial, sans-serif" font-size="9pt" font-weight="600" fill="#000000" text-anchor="middle">Melakukan penanganan</text>
  <text x="{x0 + 3*col_w + 120}" y="341" font-family="'Segoe UI', Arial, sans-serif" font-size="9pt" font-weight="600" fill="#000000" text-anchor="middle">kendala teknis</text>
  <line x1="{x0 + 3*col_w + 120}" y1="353" x2="{x0 + 3*col_w + 120}" y2="395" stroke="#1E3A5F" stroke-width="1.8" marker-end="url(#ea_solid_arrow)"/>

  <!-- Col 4: Melakukan Testing -->
  <rect x="{x0 + 3*col_w + 25}" y="395" width="190" height="48" rx="8" fill="#F1F6FC" stroke="#1E3A5F" stroke-width="1.8"/>
  <text x="{x0 + 3*col_w + 120}" y="415" font-family="'Segoe UI', Arial, sans-serif" font-size="9pt" font-weight="600" fill="#000000" text-anchor="middle">Melakukan testing</text>
  <text x="{x0 + 3*col_w + 120}" y="431" font-family="'Segoe UI', Arial, sans-serif" font-size="9pt" font-weight="600" fill="#000000" text-anchor="middle">fungsi bersama user</text>
  <line x1="{x0 + 3*col_w + 120}" y1="443" x2="{x0 + 3*col_w + 120}" y2="478" stroke="#1E3A5F" stroke-width="1.8" marker-end="url(#ea_solid_arrow)"/>

  <!-- Col 4: Decision 3 (Kendala terselesaikan?) -->
  <polygon points="{x0 + 3*col_w + 120},478 {x0 + 3*col_w + 188},502 {x0 + 3*col_w + 120},526 {x0 + 3*col_w + 52},502" fill="#FFFBEB" stroke="#1E3A5F" stroke-width="1.8"/>
  <text x="{x0 + 3*col_w + 120}" y="506" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="bold" fill="#78350F" text-anchor="middle">Selesai?</text>

  <!-- Tidak -> Loopback to Penanganan Kendala -->
  <path d="M {x0 + 3*col_w + 188} 502 L {x0 + 3*col_w + 230} 502 L {x0 + 3*col_w + 230} 329 L {x0 + 3*col_w + 215} 329" fill="none" stroke="#1E3A5F" stroke-width="1.8" marker-end="url(#ea_solid_arrow)"/>
  {draw_ea_guard(x0 + 3*col_w + 206, 488, "Tidak")}

  <!-- Ya -> Memberikan Info Selesai -->
  <line x1="{x0 + 3*col_w + 120}" y1="526" x2="{x0 + 3*col_w + 120}" y2="570" stroke="#1E3A5F" stroke-width="1.8" marker-end="url(#ea_solid_arrow)"/>
  {draw_ea_guard(x0 + 3*col_w + 120, 548, "Ya")}

  <!-- Col 4: Memberikan info selesai -->
  <rect x="{x0 + 3*col_w + 18}" y="570" width="204" height="50" rx="8" fill="#F1F6FC" stroke="#1E3A5F" stroke-width="1.8"/>
  <text x="{x0 + 3*col_w + 120}" y="591" font-family="'Segoe UI', Arial, sans-serif" font-size="9pt" font-weight="600" fill="#000000" text-anchor="middle">Memberikan informasi bahwa</text>
  <text x="{x0 + 3*col_w + 120}" y="607" font-family="'Segoe UI', Arial, sans-serif" font-size="9pt" font-weight="600" fill="#000000" text-anchor="middle">kendala sudah selesai ke user</text>

  <!-- Flow to Col 5 (Dokumentasi & Excel) -->
  <path d="M {x0 + 3*col_w + 222} 595 L {x0 + 4*col_w + 120} 595 L {x0 + 4*col_w + 120} 332" fill="none" stroke="#1E3A5F" stroke-width="1.8" marker-end="url(#ea_solid_arrow)"/>

  <!-- Col 5: Mencatat case selesai ke Excel -->
  <rect x="{x0 + 4*col_w + 18}" y="280" width="204" height="52" rx="8" fill="#F1F6FC" stroke="#1E3A5F" stroke-width="1.8"/>
  <text x="{x0 + 4*col_w + 120}" y="301" font-family="'Segoe UI', Arial, sans-serif" font-size="9pt" font-weight="600" fill="#000000" text-anchor="middle">Mencatat case yang sudah selesai</text>
  <text x="{x0 + 4*col_w + 120}" y="317" font-family="'Segoe UI', Arial, sans-serif" font-size="9pt" font-weight="600" fill="#000000" text-anchor="middle">ke dalam file Excel (manual)</text>
  <line x1="{x0 + 4*col_w + 120}" y1="332" x2="{x0 + 4*col_w + 120}" y2="375" stroke="#1E3A5F" stroke-width="1.8" marker-end="url(#ea_solid_arrow)"/>

  <!-- Col 5: Mengisi detail case -->
  <rect x="{x0 + 4*col_w + 18}" y="375" width="204" height="58" rx="8" fill="#F1F6FC" stroke="#1E3A5F" stroke-width="1.8"/>
  <text x="{x0 + 4*col_w + 120}" y="395" font-family="'Segoe UI', Arial, sans-serif" font-size="9pt" font-weight="600" fill="#000000" text-anchor="middle">Mengisi detail case</text>
  <text x="{x0 + 4*col_w + 120}" y="410" font-family="'Segoe UI', Arial, sans-serif" font-size="8pt" font-weight="500" fill="#1E293B" text-anchor="middle">(tanggal, user, kategori,</text>
  <text x="{x0 + 4*col_w + 120}" y="423" font-family="'Segoe UI', Arial, sans-serif" font-size="8pt" font-weight="500" fill="#1E293B" text-anchor="middle">deskripsi masalah, solusi)</text>
  <line x1="{x0 + 4*col_w + 120}" y1="433" x2="{x0 + 4*col_w + 120}" y2="475" stroke="#1E3A5F" stroke-width="1.8" marker-end="url(#ea_solid_arrow)"/>

  <!-- Col 5: Menyimpan file Excel -->
  <rect x="{x0 + 4*col_w + 18}" y="475" width="204" height="50" rx="8" fill="#F1F6FC" stroke="#1E3A5F" stroke-width="1.8"/>
  <text x="{x0 + 4*col_w + 120}" y="496" font-family="'Segoe UI', Arial, sans-serif" font-size="9pt" font-weight="600" fill="#000000" text-anchor="middle">Menyimpan file Excel sebagai</text>
  <text x="{x0 + 4*col_w + 120}" y="512" font-family="'Segoe UI', Arial, sans-serif" font-size="9pt" font-weight="600" fill="#000000" text-anchor="middle">dokumentasi helpdesk</text>
  <line x1="{x0 + 4*col_w + 120}" y1="525" x2="{x0 + 4*col_w + 120}" y2="578" stroke="#1E3A5F" stroke-width="1.8" marker-end="url(#ea_solid_arrow)"/>

  <!-- Col 5: End Node (Bullseye) -->
  <circle cx="{x0 + 4*col_w + 120}" cy="596" r="15" fill="none" stroke="#000000" stroke-width="2.0"/>
  <circle cx="{x0 + 4*col_w + 120}" cy="596" r="8.5" fill="#000000"/>

</svg>'''
    return svg

# ================= 3. ACTIVITY DIAGRAM SISTEM USULAN =================
def get_activity_diagram_sistem_usulan_svg():
    import generate_all_ea_diagrams as gea
    return gea.get_activity_diagram_sistem_usulan_svg()

# ================= 4. SEQUENCE DIAGRAMS (EXACT EA COMPLIANCE) =================
def get_sequence_diagram_svg(seq_type):
    if seq_type == "create_ticket":
        w = 1280
        h = 835
        title = "Pembuatan Tiket & SLA Dispatch"
        lifelines = [
            ("Admin / CPIG", 120),
            (":WebClient (UI)", 390),
            (":TicketController", 660),
            (":SLAService", 930),
            (":Database (MySQL)", 1170)
        ]
        messages = [
            ("1. Buka form Buat Tiket", 1, 2, 140, "sync"),
            ("2. Render form\n(Master Customer & SLA Policy)", 2, 1, 198, "reply"),
            ("3. Submit data insiden & quick preset", 1, 2, 256, "sync"),
            ("4. POST /api/tickets\n(payload data insiden)", 2, 3, 314, "sync"),
            ("5. calculateDeadlines()\n(contractTier, severity)", 3, 4, 372, "sync"),
            ("6. Return deadlines\n(target respon & resolusi)", 4, 3, 430, "reply"),
            ("7. generateTicketNumber()\n& generateSecurityToken()", 3, 3, 482, "self"),
            ("8. INSERT INTO tickets & audit_logs", 3, 5, 548, "sync", 795),
            ("9. Record tiket berhasil disimpan", 5, 3, 606, "reply", 1050),
            ("10. Trigger notifikasi email\n& live timer countdown", 3, 2, 664, "async"),
            ("11. HTTP 201 Created\n(Nomor Tiket + Token)", 3, 2, 722, "reply"),
            ("12. Toast sukses &\nredirect ke detail tiket", 2, 1, 780, "reply")
        ]
        activations = [
            (1, 130, 208),
            (1, 246, 790),
            (2, 130, 208),
            (2, 246, 790),
            (3, 304, 732),
            (4, 362, 440),
            (5, 538, 616)
        ]
    elif seq_type == "troubleshoot_hold":
        w = 1280
        h = 835
        title = "Troubleshooting & Pengajuan SLA Hold"
        lifelines = [
            ("IT Engineer", 120),
            (":WebClient (UI)", 390),
            (":MilestoneController", 660),
            (":SLAService", 930),
            (":Database (MySQL)", 1170)
        ]
        messages = [
            ("1. Klik 'Mulai Penanganan'", 1, 2, 140, "sync"),
            ("2. PUT /api/tickets/:id/status\n(IN_PROGRESS)", 2, 3, 198, "sync"),
            ("3. Update respondedAt &\nstatus = IN_PROGRESS", 3, 5, 256, "sync", 795),
            ("4. Input catatan milestone & bukti file", 1, 2, 314, "sync"),
            ("5. POST /api/tickets/:id/milestones\n(FormData multipart)", 2, 3, 372, "sync"),
            ("6. INSERT INTO milestones\n& attachments", 3, 5, 430, "sync", 795),
            ("7. Pilih 'Request SLA Hold'\n(Part Indent / Klien)", 1, 2, 488, "sync"),
            ("8. POST /api/tickets/:id/hold\n(reasonType, detail)", 2, 4, 546, "sync", 525),
            ("9. pauseSlaTimer()\n(ticketId, reasonType)", 4, 5, 604, "sync"),
            ("10. isPaused=true, pausedAt=now,\nINSERT sla_hold_logs", 5, 4, 662, "reply"),
            ("11. Update status SLA FROZEN\npada visual badge", 4, 2, 720, "async", 525),
            ("12. Toast: 'Timer SLA\nBerhasil Dibekukan'", 2, 1, 778, "reply")
        ]
        activations = [
            (1, 130, 266),
            (1, 304, 440),
            (1, 478, 788),
            (2, 130, 266),
            (2, 304, 440),
            (2, 478, 788),
            (3, 188, 266),
            (3, 362, 440),
            (4, 536, 730),
            (5, 246, 268),
            (5, 420, 442),
            (5, 594, 672)
        ]
    elif seq_type == "escalation_resolve":
        w = 1480
        h = 950
        title = "Eskalasi Vendor OEM TAC & Resolusi Tiket"
        lifelines = [
            ("IT Engineer", 110),
            (":WebClient (UI)", 365),
            (":TicketController", 625),
            (":VendorOEM (TAC)", 885),
            (":KnowledgeBaseService", 1145),
            (":Database (MySQL)", 1370)
        ]
        messages = [
            ("1. Pilih Eskalasi Tier:\nVENDOR_PRINCIPAL", 1, 2, 140, "sync"),
            ("2. PUT /api/tickets/:id/escalation\n(HPE/Cisco, TAC Case ID)", 2, 3, 198, "sync"),
            ("3. Simpan Principal Case ID\n& dispatch log", 3, 6, 256, "sync", 755),
            ("4. Koordinasi teknis insiden\n& klaim RMA sparepart", 1, 4, 314, "sync", 237),
            ("5. Vendor mengirimkan\npenggantian suku cadang", 4, 1, 372, "reply", 495),
            ("6. Input form Resolusi\n(Root Cause & Tindakan)", 1, 2, 430, "sync"),
            ("7. POST /api/tickets/:id/resolve\n(data penanganan)", 2, 3, 488, "sync"),
            ("8. Kalkulasi akhir durasi SLA\n& update status tiket", 3, 6, 546, "sync", 755),
            ("9. Status = RESOLVED,\nresolvedAt = now", 6, 3, 604, "reply", 1257),
            ("10. Centang opsi:\n'Ajukan ke Knowledge Base'", 1, 2, 662, "sync"),
            ("11. proposeRunbook()\n(symptom, rootCause, solution)", 3, 5, 720, "sync", 1015),
            ("12. INSERT INTO knowledge_base\n(status: DRAFT)", 5, 6, 778, "sync"),
            ("13. HTTP 200 OK\n(Tiket berhasil diselesaikan)", 3, 2, 836, "reply"),
            ("14. Notifikasi sukses &\nrating kepuasan klien", 2, 1, 894, "reply")
        ]
        activations = [
            (1, 130, 266),
            (1, 304, 382),
            (1, 420, 614),
            (1, 652, 904),
            (2, 130, 266),
            (2, 420, 614),
            (2, 652, 904),
            (3, 188, 266),
            (3, 478, 846),
            (4, 304, 382),
            (5, 710, 788),
            (6, 246, 268),
            (6, 536, 614),
            (6, 768, 790)
        ]

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "sd", "Helpdesk Ticketing", title)}

  <!-- Lifeline Headers & Dashed Guides (EA Style) -->
'''
    for name, x in lifelines:
        box_w = max(168, len(name) * 9.2 + 24)
        svg += f'''
  <g transform="translate({x - box_w/2}, 52)">
    <rect x="0" y="0" width="{box_w}" height="34" fill="#F1F6FC" stroke="#1E3A5F" stroke-width="1.8"/>
    <text x="{box_w/2}" y="22" font-family="'Segoe UI', Arial, sans-serif" font-size="10pt" font-weight="bold" fill="#000000" text-anchor="middle">{name}</text>
  </g>
  <line x1="{x}" y1="86" x2="{x}" y2="{h-22}" stroke="#334155" stroke-width="1.5" stroke-dasharray="5,4"/>
'''

    # Execution Occurrences / Activation Bars (EA standard 16px width)
    svg += '\n  <!-- Execution Occurrences (Activation Bars) -->\n'
    for l_idx, y_s, y_e in activations:
        lx = lifelines[l_idx - 1][1]
        svg += f'''  <rect x="{lx - 8}" y="{y_s}" width="16" height="{y_e - y_s}" fill="#FFFFFF" stroke="#1E3A5F" stroke-width="1.8" rx="1"/>\n'''

    def is_active_at(lifeline_idx, y_val):
        for l_idx, y_s, y_e in activations:
            if l_idx == lifeline_idx and (y_s <= y_val <= y_e):
                return True
        return False

    act_half = 8
    for msg in messages:
        text, src_idx, dst_idx, y, m_type = msg[0], msg[1], msg[2], msg[3], msg[4]
        custom_txt_x = msg[5] if len(msg) > 5 else None

        x1 = lifelines[src_idx - 1][1]
        x2 = lifelines[dst_idx - 1][1]
        txt_x = custom_txt_x if custom_txt_x is not None else (x1 + x2) / 2

        lines = text.split("\n") if "\n" in text else [text]

        if m_type == "self":
            start_x = x1 + (act_half if is_active_at(src_idx, y) else 0)
            if len(lines) == 1:
                t_svg = f'<text x="{start_x + 42}" y="{y + 16}" font-family="\'Segoe UI\', Arial, sans-serif" font-size="9pt" font-weight="600" fill="#000000" stroke="#ffffff" stroke-width="5" paint-order="stroke fill">{lines[0]}</text>'
            else:
                t_svg = f'''<text x="{start_x + 42}" y="{y + 10}" font-family="'Segoe UI', Arial, sans-serif" font-size="9pt" font-weight="600" fill="#000000" stroke="#ffffff" stroke-width="5" paint-order="stroke fill">{lines[0]}</text>
  <text x="{start_x + 42}" y="{y + 25}" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="500" fill="#1E293B" stroke="#ffffff" stroke-width="5" paint-order="stroke fill">{lines[1]}</text>'''
            svg += f'''
  <!-- Self call -->
  <path d="M {start_x} {y} L {start_x + 34} {y} L {start_x + 34} {y+26} L {start_x} {y+26}" fill="none" stroke="#1E3A5F" stroke-width="1.8" marker-end="url(#ea_solid_arrow)"/>
  {t_svg}
'''
        else:
            line_style = 'stroke="#1E3A5F" stroke-width="1.8"' if m_type == "sync" else ('stroke="#334155" stroke-width="1.7" stroke-dasharray="5,4"' if m_type == "reply" else 'stroke="#166534" stroke-width="1.7" stroke-dasharray="5,3"')
            arrow = "url(#ea_solid_arrow)" if m_type == "sync" else ("url(#ea_return_arrow)" if m_type == "reply" else "url(#ea_async_arrow)")
            start_x = x1 + (act_half if x2 > x1 else -act_half) if is_active_at(src_idx, y) else x1
            end_x = x2 - (act_half if x2 > x1 else -act_half) if is_active_at(dst_idx, y) else x2

            if len(lines) == 1:
                t_svg = f'<text x="{txt_x}" y="{y - 8}" font-family="\'Segoe UI\', Arial, sans-serif" font-size="9pt" font-weight="600" fill="#000000" text-anchor="middle" stroke="#ffffff" stroke-width="5" paint-order="stroke fill">{lines[0]}</text>'
            else:
                t_svg = f'''<text x="{txt_x}" y="{y - 22}" font-family="'Segoe UI', Arial, sans-serif" font-size="9pt" font-weight="600" fill="#000000" text-anchor="middle" stroke="#ffffff" stroke-width="5" paint-order="stroke fill">{lines[0]}</text>
  <text x="{txt_x}" y="{y - 8}" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="500" fill="#1E293B" text-anchor="middle" stroke="#ffffff" stroke-width="5" paint-order="stroke fill">{lines[1]}</text>'''

            svg += f'''
  <!-- Message: {text.replace(chr(10), ' ')} -->
  <line x1="{start_x}" y1="{y}" x2="{end_x}" y2="{y}" {line_style} marker-end="{arrow}"/>
  {t_svg}
'''

    svg += '</svg>'
    return svg

# ================= 5. RELASI TABEL (PDM) & ERD (EXACT EA COMPLIANCE) =================
def draw_ea_table_class(x, y, table_name, pk_list, col_list, w=215):
    header_h = 40
    pk_h = len(pk_list) * 20 + 6
    col_h = len(col_list) * 19 + 10
    total_h = header_h + pk_h + col_h

    pk_svg = ""
    curr_y = header_h + 17
    for pk_col, pk_type in pk_list:
        pk_svg += f'''<text x="10" y="{curr_y}" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="bold" fill="#991B1B">PK</text>
        <text x="34" y="{curr_y}" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="bold" fill="#000000">{pk_col}</text>
        <text x="{w - 10}" y="{curr_y}" font-family="'Consolas', monospace" font-size="8pt" font-weight="600" fill="#1E293B" text-anchor="end">{pk_type}</text>'''
        curr_y += 20

    col_svg = ""
    curr_y = header_h + pk_h + 16
    for col_name, col_type, is_fk in col_list:
        fk_tag = f'<text x="10" y="{curr_y}" font-family="\'Segoe UI\', Arial, sans-serif" font-size="8pt" font-weight="bold" fill="#1E40AF">FK</text>' if is_fk else ''
        indent = 34 if is_fk else 12
        col_svg += f'''{fk_tag}
        <text x="{indent}" y="{curr_y}" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="600" fill="#000000">{col_name}</text>
        <text x="{w - 10}" y="{curr_y}" font-family="'Consolas', monospace" font-size="8pt" font-weight="500" fill="#1E293B" text-anchor="end">{col_type}</text>'''
        curr_y += 19

    return f'''
  <g transform="translate({x}, {y})">
    <rect x="0" y="0" width="{w}" height="{total_h}" fill="#ffffff" stroke="#1E3A5F" stroke-width="1.6"/>
    <!-- Table Header Compartment -->
    <rect x="0" y="0" width="{w}" height="{header_h}" fill="#E4EEF9" stroke="#1E3A5F" stroke-width="1.6"/>
    <text x="{w/2}" y="15" font-family="'Segoe UI', Arial, sans-serif" font-size="7.5pt" font-weight="600" font-style="italic" fill="#1E293B" text-anchor="middle">«table»</text>
    <text x="{w/2}" y="32" font-family="'Segoe UI', Arial, sans-serif" font-size="10.5pt" font-weight="bold" fill="#000000" text-anchor="middle">{table_name}</text>
    <!-- PK Compartment Line -->
    <line x1="0" y1="{header_h + pk_h}" x2="{w}" y2="{header_h + pk_h}" stroke="#475569" stroke-width="1.2"/>
    {pk_svg}
    {col_svg}
  </g>
'''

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

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  <rect width="{w}" height="{h}" fill="#ffffff"/>

  <!-- Outer EA Frame -->
  <rect x="5" y="5" width="{w-10}" height="{h-10}" fill="none" stroke="#1E3A5F" stroke-width="1.8"/>
  <path d="M 5 5 L 5 32 L 530 32 L 550 5 Z" fill="#FFFFFF" stroke="#1E3A5F" stroke-width="1.8"/>
  <text x="14" y="23" font-family="'Segoe UI', Arial, sans-serif" font-size="9pt" font-weight="bold" fill="#1E3A5F">erd [package] Logical Data Model [Entity Relationship Diagram: Skema Konseptual Helpdesk GTT]</text>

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
  </g>

  <!-- ================= 1. ENTITAS UTAMA ================= -->
  <!-- USERS (x=60, y=150) -->
  {draw_entity(60, 150, "USERS", ew=140, eh=46)}
  {draw_attr(55, 105, "id", is_pk=True, rx=32, ry=15)}
  {draw_attr(135, 105, "email", rx=40, ry=15)}
  {draw_attr(220, 105, "role", rx=35, ry=15)}
  <line x1="55" y1="105" x2="85" y2="150" stroke="#475569" stroke-width="1.2"/>
  <line x1="135" y1="105" x2="130" y2="150" stroke="#475569" stroke-width="1.2"/>
  <line x1="220" y1="105" x2="175" y2="150" stroke="#475569" stroke-width="1.2"/>

  <!-- Relasi USERS -> TICKETS [MEMBUAT] -->
  {draw_relation(130, 275, "MEMBUAT", rw=105, rh=42)}
  <line x1="130" y1="196" x2="130" y2="254" stroke="#1E3A5F" stroke-width="1.8"/>
  <text x="142" y="222" font-family="'Segoe UI', Arial" font-size="9pt" font-weight="bold" fill="#000">1</text>
  <!-- Route from MEMBUAT bottom down to y=440, across to x=730, and straight up to TICKETS bottom at (730, 300) -->
  <path d="M 130 296 L 130 440 L 730 440 L 730 300" fill="none" stroke="#1E3A5F" stroke-width="1.8"/>
  <text x="742" y="325" font-family="'Segoe UI', Arial" font-size="9pt" font-weight="bold" fill="#000">N</text>

  <!-- CUSTOMERS (x=370, y=150) -->
  {draw_entity(370, 150, "CUSTOMERS", ew=150, eh=46)}
  {draw_attr(360, 105, "id", is_pk=True, rx=32, ry=15)}
  {draw_attr(445, 105, "name", rx=42, ry=15)}
  {draw_attr(540, 105, "slaTier", rx=44, ry=15)}
  <line x1="360" y1="105" x2="390" y2="150" stroke="#475569" stroke-width="1.2"/>
  <line x1="445" y1="105" x2="445" y2="150" stroke="#475569" stroke-width="1.2"/>
  <line x1="540" y1="105" x2="500" y2="150" stroke="#475569" stroke-width="1.2"/>

  <!-- Relasi CUSTOMERS -> CUSTOMER_PICS (Vertical) -->
  {draw_relation(445, 245, "MEMILIKI", rw=105, rh=42)}
  <line x1="445" y1="196" x2="445" y2="224" stroke="#1E3A5F" stroke-width="1.8"/>
  <text x="458" y="214" font-family="'Segoe UI', Arial" font-size="9pt" font-weight="bold" fill="#000">1</text>
  <line x1="445" y1="266" x2="445" y2="295" stroke="#1E3A5F" stroke-width="1.8"/>
  <text x="458" y="286" font-family="'Segoe UI', Arial" font-size="9pt" font-weight="bold" fill="#000">N</text>

  <!-- CUSTOMER_PICS (x=370, y=295) -->
  {draw_entity(370, 295, "CUSTOMER_PICS", ew=150, eh=46)}
  {draw_attr(360, 385, "id", is_pk=True, rx=32, ry=15)}
  {draw_attr(445, 385, "name", rx=42, ry=15)}
  {draw_attr(540, 385, "phone", rx=40, ry=15)}
  <line x1="360" y1="385" x2="390" y2="341" stroke="#475569" stroke-width="1.2"/>
  <line x1="445" y1="385" x2="445" y2="341" stroke="#475569" stroke-width="1.2"/>
  <line x1="540" y1="385" x2="500" y2="341" stroke="#475569" stroke-width="1.2"/>

  <!-- Relasi CUSTOMERS -> TICKETS [MENGAJUKAN] -->
  {draw_relation(600, 165, "MENGAJUKAN", rw=115, rh=42)}
  <line x1="520" y1="165" x2="542" y2="165" stroke="#1E3A5F" stroke-width="1.8"/>
  <text x="528" y="157" font-family="'Segoe UI', Arial" font-size="9pt" font-weight="bold" fill="#000">1</text>
  <!-- Enters TICKETS top at x=720 (clear from ticketNumber at cx=800) -->
  <path d="M 658 165 L 720 165 L 720 240" fill="none" stroke="#1E3A5F" stroke-width="1.8"/>
  <text x="732" y="230" font-family="'Segoe UI', Arial" font-size="9pt" font-weight="bold" fill="#000">N</text>

  <!-- Relasi CUSTOMER_PICS -> TICKETS [MELAPORKAN] -->
  {draw_relation(600, 270, "MELAPORKAN", rw=115, rh=42)}
  <path d="M 520 318 L 542 318 L 542 270 L 542 270" fill="none" stroke="#1E3A5F" stroke-width="1.8"/>
  <line x1="520" y1="318" x2="542" y2="270" stroke="#1E3A5F" stroke-width="1.8"/>
  <text x="525" y="305" font-family="'Segoe UI', Arial" font-size="9pt" font-weight="bold" fill="#000">1</text>
  <!-- Straight from MELAPORKAN right (658, 270) to TICKETS left at (700, 270) -->
  <line x1="658" y1="270" x2="700" y2="270" stroke="#1E3A5F" stroke-width="1.8"/>
  <text x="682" y="262" font-family="'Segoe UI', Arial" font-size="9pt" font-weight="bold" fill="#000">N</text>

  <!-- KB_OPTIONS (x=370, y=470) -->
  {draw_entity(370, 470, "KB_OPTIONS", ew=150, eh=46)}
  {draw_attr(400, 545, "id", is_pk=True, rx=32, ry=15)}
  {draw_attr(495, 545, "name", rx=42, ry=15)}
  <line x1="400" y1="545" x2="420" y2="516" stroke="#475569" stroke-width="1.2"/>
  <line x1="495" y1="545" x2="475" y2="516" stroke="#475569" stroke-width="1.2"/>

  <!-- Relasi KB_OPTIONS -> TICKETS [KLASIFIKASI] -->
  {draw_relation(600, 493, "KLASIFIKASI", rw=115, rh=42)}
  <line x1="520" y1="493" x2="542" y2="493" stroke="#1E3A5F" stroke-width="1.8"/>
  <text x="528" y="485" font-family="'Segoe UI', Arial" font-size="9pt" font-weight="bold" fill="#000">1</text>
  <!-- Route right to x=850, then straight up to TICKETS bottom at (850, 300) -->
  <path d="M 658 493 L 850 493 L 850 300" fill="none" stroke="#1E3A5F" stroke-width="1.8"/>
  <text x="862" y="325" font-family="'Segoe UI', Arial" font-size="9pt" font-weight="bold" fill="#000">N</text>

  <!-- TICKETS (Central Entity x=700, y=240, w=180, h=60) -->
  {draw_entity(700, 240, "TICKETS", ew=180, eh=60)}
  
  <!-- TICKETS Attributes Top (y=165) -->
  {draw_attr(800, 165, "ticketNumber", rx=48, ry=15)}
  {draw_attr(900, 165, "status", rx=36, ry=15)}
  <line x1="800" y1="165" x2="800" y2="240" stroke="#475569" stroke-width="1.2"/>
  <line x1="900" y1="165" x2="860" y2="240" stroke="#475569" stroke-width="1.2"/>

  <!-- TICKETS Attributes Bottom & Sides (Generous Spacing, Zero Line Collision) -->
  {draw_attr(630, 360, "id", is_pk=True, rx=32, ry=15)}
  {draw_attr(790, 380, "severity", rx=38, ry=15)}
  {draw_attr(940, 360, "trackingToken", rx=46, ry=15)}
  <line x1="630" y1="360" x2="700" y2="295" stroke="#475569" stroke-width="1.2"/>
  <line x1="790" y1="380" x2="790" y2="300" stroke="#475569" stroke-width="1.2"/>
  <line x1="940" y1="360" x2="880" y2="295" stroke="#475569" stroke-width="1.2"/>

  <!-- Relasi TICKETS -> TICKET_MILESTONES [MEMILIKI] -->
  {draw_relation(980, 270, "MEMILIKI", rw=105, rh=42)}
  <line x1="880" y1="270" x2="927" y2="270" stroke="#1E3A5F" stroke-width="1.8"/>
  <text x="892" y="260" font-family="'Segoe UI', Arial" font-size="9pt" font-weight="bold" fill="#000">1</text>
  <line x1="1033" y1="270" x2="1080" y2="270" stroke="#1E3A5F" stroke-width="1.8"/>
  <text x="1060" y="260" font-family="'Segoe UI', Arial" font-size="9pt" font-weight="bold" fill="#000">N</text>

  <!-- TICKET_MILESTONES (x=1080, y=240, w=170, h=60) -->
  {draw_entity(1080, 240, "TICKET_MILESTONES", ew=170, eh=60)}
  <!-- Top attributes (y=165) -->
  {draw_attr(1085, 165, "id", is_pk=True, rx=32, ry=15)}
  {draw_attr(1175, 165, "stepName", rx=46, ry=15)}
  {draw_attr(1275, 165, "status", rx=36, ry=15)}
  <line x1="1085" y1="165" x2="1115" y2="240" stroke="#475569" stroke-width="1.2"/>
  <line x1="1175" y1="165" x2="1175" y2="240" stroke="#475569" stroke-width="1.2"/>
  <line x1="1275" y1="165" x2="1235" y2="240" stroke="#475569" stroke-width="1.2"/>
  <!-- Bottom attributes (y=360) -->
  {draw_attr(1125, 360, "progress", rx=40, ry=15)}
  {draw_attr(1230, 360, "proofFile", rx=44, ry=15)}
  <line x1="1125" y1="360" x2="1140" y2="300" stroke="#475569" stroke-width="1.2"/>
  <line x1="1230" y1="360" x2="1210" y2="300" stroke="#475569" stroke-width="1.2"/>

  <!-- ================= 2. ENTITAS MASTER & LOG PENDUKUNG ================= -->
  <!-- SLA_POLICIES (x=60, y=580) -->
  {draw_entity(60, 580, "SLA_POLICIES", ew=140, eh=46)}
  {draw_attr(55, 660, "id", is_pk=True, rx=32, ry=15)}
  {draw_attr(135, 660, "tierName", rx=40, ry=15)}
  {draw_attr(220, 660, "hours", rx=35, ry=15)}
  <line x1="55" y1="660" x2="85" y2="626" stroke="#475569" stroke-width="1.2"/>
  <line x1="135" y1="660" x2="130" y2="626" stroke="#475569" stroke-width="1.2"/>
  <line x1="220" y1="660" x2="175" y2="626" stroke="#475569" stroke-width="1.2"/>

  <!-- INDUSTRY_SECTORS (x=370, y=620) -->
  {draw_entity(370, 620, "INDUSTRY_SECTORS", ew=160, eh=46)}
  {draw_attr(400, 695, "id", is_pk=True, rx=32, ry=15)}
  {draw_attr(495, 695, "name", rx=42, ry=15)}
  <line x1="400" y1="695" x2="420" y2="666" stroke="#475569" stroke-width="1.2"/>
  <line x1="495" y1="695" x2="475" y2="666" stroke="#475569" stroke-width="1.2"/>

  <!-- KNOWLEDGE_BASE (x=720, y=580) -->
  {draw_entity(720, 580, "KNOWLEDGE_BASE", ew=160, eh=46)}
  {draw_attr(710, 660, "id", is_pk=True, rx=32, ry=15)}
  {draw_attr(800, 660, "kbCode", rx=42, ry=15)}
  {draw_attr(890, 660, "title", rx=38, ry=15)}
  <line x1="710" y1="660" x2="745" y2="626" stroke="#475569" stroke-width="1.2"/>
  <line x1="800" y1="660" x2="800" y2="626" stroke="#475569" stroke-width="1.2"/>
  <line x1="890" y1="660" x2="855" y2="626" stroke="#475569" stroke-width="1.2"/>

  <!-- AUDIT_LOGS (x=1080, y=580) -->
  {draw_entity(1080, 580, "AUDIT_LOGS", ew=160, eh=46)}
  {draw_attr(1075, 660, "id", is_pk=True, rx=32, ry=15)}
  {draw_attr(1165, 660, "action", rx=42, ry=15)}
  {draw_attr(1265, 660, "timestamp", rx=44, ry=15)}
  <line x1="1075" y1="660" x2="1105" y2="626" stroke="#475569" stroke-width="1.2"/>
  <line x1="1165" y1="660" x2="1165" y2="626" stroke="#475569" stroke-width="1.2"/>
  <line x1="1265" y1="660" x2="1225" y2="626" stroke="#475569" stroke-width="1.2"/>

</svg>'''
    return svg

def get_flowchart_sistem_usulan_svg():
    w = 1140
    h = 840
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {get_defs()}
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  {make_ea_frame(w, h, "act", "Software Logic", "Flowchart Logika Perangkat Lunak")}

  <!-- ================= KOLOM 1: AUTENTIKASI & MENU (Center x = 250) ================= -->
  <!-- START -->
  <rect x="195" y="52" width="110" height="36" rx="18" fill="#F1F6FC" stroke="#1E3A5F" stroke-width="1.8"/>
  <text x="250" y="75" font-family="'Segoe UI', Arial, sans-serif" font-size="10pt" font-weight="bold" fill="#000000" text-anchor="middle">START</text>
  <line x1="250" y1="88" x2="250" y2="124" stroke="#1E3A5F" stroke-width="1.8" marker-end="url(#ea_solid_arrow)"/>

  <!-- Input Login -->
  <polygon points="140,168 158,124 360,124 342,168" fill="#E4EEF9" stroke="#1E3A5F" stroke-width="1.8"/>
  <text x="250" y="151" font-family="'Segoe UI', Arial, sans-serif" font-size="9pt" font-weight="600" fill="#000000" text-anchor="middle">Input Email &amp; Password</text>
  <line x1="250" y1="168" x2="250" y2="205" stroke="#1E3A5F" stroke-width="1.8" marker-end="url(#ea_solid_arrow)"/>

  <!-- Decision: Kredensial Valid? -->
  <polygon points="250,205 322,232 250,259 178,232" fill="#FFFBEB" stroke="#1E3A5F" stroke-width="1.8"/>
  <text x="250" y="236" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="bold" fill="#78350F" text-anchor="middle">Valid?</text>

  <!-- Tidak -> Loopback ke Input Login -->
  <path d="M 178 232 L 96 232 L 96 146 L 148 146" fill="none" stroke="#1E3A5F" stroke-width="1.8" marker-end="url(#ea_solid_arrow)"/>
  {draw_ea_guard(96, 189, "Tidak")}

  <!-- Ya -> Otorisasi RBAC -->
  <line x1="250" y1="259" x2="250" y2="316" stroke="#1E3A5F" stroke-width="1.8" marker-end="url(#ea_solid_arrow)"/>
  {draw_ea_guard(250, 287, "Ya")}

  <!-- Proses Otorisasi RBAC -->
  <rect x="148" y="316" width="204" height="50" rx="6" fill="#F1F6FC" stroke="#1E3A5F" stroke-width="1.8"/>
  <text x="250" y="337" font-family="'Segoe UI', Arial, sans-serif" font-size="9pt" font-weight="600" fill="#000000" text-anchor="middle">Otorisasi Hak Akses RBAC</text>
  <text x="250" y="354" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="600" fill="#1E293B" text-anchor="middle">(Admin / Engineer)</text>
  <line x1="250" y1="366" x2="250" y2="408" stroke="#1E3A5F" stroke-width="1.8" marker-end="url(#ea_solid_arrow)"/>

  <!-- Decision: Menu / Aksi Pengguna? -->
  <polygon points="250,408 332,435 250,462 168,435" fill="#FFFBEB" stroke="#1E3A5F" stroke-width="1.8"/>
  <text x="250" y="439" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="bold" fill="#78350F" text-anchor="middle">Aksi Menu?</text>

  <!-- Cabang Buat Tiket Baru -->
  <path d="M 332 435 L 395 435 L 395 94 L 575 94 L 575 124" fill="none" stroke="#1E3A5F" stroke-width="1.8" marker-end="url(#ea_solid_arrow)"/>
  {draw_ea_guard(485, 94, "Buat Tiket Baru")}

  <!-- ================= KOLOM 2: PROSES TIKET & RESOLUSI (Center x = 575) ================= -->
  <!-- Input Form Tiket -->
  <polygon points="435,170 454,124 715,124 696,170" fill="#E4EEF9" stroke="#1E3A5F" stroke-width="1.8"/>
  <text x="575" y="152" font-family="'Segoe UI', Arial, sans-serif" font-size="9pt" font-weight="600" fill="#000000" text-anchor="middle">Input: Customer, Severity, Preset</text>
  <line x1="575" y1="170" x2="575" y2="205" stroke="#1E3A5F" stroke-width="1.8" marker-end="url(#ea_solid_arrow)"/>

  <!-- Kalkulasi SLA Engine -->
  <rect x="458" y="205" width="234" height="58" rx="6" fill="#F1F6FC" stroke="#1E3A5F" stroke-width="1.8"/>
  <text x="575" y="226" font-family="'Segoe UI', Arial, sans-serif" font-size="9pt" font-weight="bold" fill="#1E40AF" text-anchor="middle">Kalkulasi SLA Engine</text>
  <text x="575" y="242" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="600" fill="#000000" text-anchor="middle">Nomor TICK-YYYYMMDD-XXXX &amp;</text>
  <text x="575" y="256" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="600" fill="#000000" text-anchor="middle">Batas Deadline Respon/Resolusi</text>
  <line x1="575" y1="263" x2="575" y2="298" stroke="#1E3A5F" stroke-width="1.8" marker-end="url(#ea_solid_arrow)"/>

  <!-- Simpan & Dispatch -->
  <rect x="458" y="298" width="234" height="50" rx="6" fill="#F1F6FC" stroke="#1E3A5F" stroke-width="1.8"/>
  <text x="575" y="319" font-family="'Segoe UI', Arial, sans-serif" font-size="9pt" font-weight="600" fill="#000000" text-anchor="middle">Simpan Tiket ke Database &amp;</text>
  <text x="575" y="336" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="600" fill="#1E293B" text-anchor="middle">Notifikasi Email Dispatch</text>
  <line x1="575" y1="348" x2="575" y2="388" stroke="#1E3A5F" stroke-width="1.8" marker-end="url(#ea_solid_arrow)"/>

  <!-- Engineer: Ambil Tiket -->
  <rect x="458" y="388" width="234" height="50" rx="6" fill="#F1F6FC" stroke="#1E3A5F" stroke-width="1.8"/>
  <text x="575" y="409" font-family="'Segoe UI', Arial, sans-serif" font-size="9pt" font-weight="600" fill="#000000" text-anchor="middle">Engineer: Ubah Status ke</text>
  <text x="575" y="426" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="bold" fill="#1E40AF" text-anchor="middle">IN_PROGRESS (Stop Respon)</text>
  <line x1="575" y1="438" x2="575" y2="486" stroke="#1E3A5F" stroke-width="1.8" marker-end="url(#ea_solid_arrow)"/>

  <!-- Decision: Perlu SLA Hold? -->
  <polygon points="575,486 655,513 575,540 495,513" fill="#FFFBEB" stroke="#1E3A5F" stroke-width="1.8"/>
  <text x="575" y="517" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="bold" fill="#78350F" text-anchor="middle">SLA Hold?</text>

  <!-- Ya -> Freeze Timer -->
  <path d="M 655 513 L 915 513 L 915 128" fill="none" stroke="#1E3A5F" stroke-width="1.8" marker-end="url(#ea_solid_arrow)"/>
  {draw_ea_guard(768, 501, "Ya (Part/Customer)")}

  <!-- Tidak (dari SLA Hold) -> Form Resolusi -->
  <line x1="575" y1="540" x2="575" y2="602" stroke="#1E3A5F" stroke-width="1.8" marker-end="url(#ea_solid_arrow)"/>
  {draw_ea_guard(575, 571, "Tidak")}

  <!-- Form Resolusi -->
  <polygon points="445,650 464,602 705,602 686,650" fill="#E4EEF9" stroke="#1E3A5F" stroke-width="1.8"/>
  <text x="575" y="631" font-family="'Segoe UI', Arial, sans-serif" font-size="9pt" font-weight="600" fill="#000000" text-anchor="middle">Input Root Cause &amp; Tindakan</text>
  <line x1="575" y1="650" x2="575" y2="684" stroke="#1E3A5F" stroke-width="1.8" marker-end="url(#ea_solid_arrow)"/>

  <!-- Status = RESOLVED -->
  <rect x="458" y="684" width="234" height="50" rx="6" fill="#F1F6FC" stroke="#1E3A5F" stroke-width="1.8"/>
  <text x="575" y="705" font-family="'Segoe UI', Arial, sans-serif" font-size="9.5pt" font-weight="bold" fill="#166534" text-anchor="middle">Status = RESOLVED</text>
  <text x="575" y="722" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="600" fill="#1E293B" text-anchor="middle">Kunci durasi SLA resolusi</text>

  <!-- Connect to END -->
  <path d="M 458 709 L 250 709 L 250 755" fill="none" stroke="#1E3A5F" stroke-width="1.8" marker-end="url(#ea_solid_arrow)"/>

  <!-- END -->
  <rect x="195" y="755" width="110" height="36" rx="18" fill="#F1F6FC" stroke="#1E3A5F" stroke-width="1.8"/>
  <text x="250" y="778" font-family="'Segoe UI', Arial, sans-serif" font-size="10pt" font-weight="bold" fill="#000000" text-anchor="middle">END</text>

  <!-- ================= KOLOM 3: SLA FREEZE CYCLE (Center x = 915) ================= -->
  <rect x="812" y="128" width="206" height="54" rx="6" fill="#F1F6FC" stroke="#1E3A5F" stroke-width="1.8"/>
  <text x="915" y="150" font-family="'Segoe UI', Arial, sans-serif" font-size="9pt" font-weight="bold" fill="#92400E" text-anchor="middle">SLA Freeze Active</text>
  <text x="915" y="167" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="600" fill="#000000" text-anchor="middle">Hentikan timer &amp; catat log</text>
  <line x1="915" y1="182" x2="915" y2="226" stroke="#1E3A5F" stroke-width="1.8" marker-end="url(#ea_solid_arrow)"/>

  <rect x="812" y="226" width="206" height="54" rx="6" fill="#F1F6FC" stroke="#1E3A5F" stroke-width="1.8"/>
  <text x="915" y="248" font-family="'Segoe UI', Arial, sans-serif" font-size="9pt" font-weight="bold" fill="#1E40AF" text-anchor="middle">Resume SLA Timer</text>
  <text x="915" y="265" font-family="'Segoe UI', Arial, sans-serif" font-size="8.5pt" font-weight="600" fill="#000000" text-anchor="middle">Kalkulasi durasi hold offset</text>

  <path d="M 915 280 L 915 413 L 692 413" fill="none" stroke="#1E3A5F" stroke-width="1.8" marker-end="url(#ea_solid_arrow)"/>

</svg>'''
    return svg

# ================= 7. DIAGRAM NORMALISASI =================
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

# ================= 8. SIMBOL-SIMBOL DIAGRAM (EA COMPLIANT TABLE) =================
def get_simbol_table_svg(diagram_type):
    if diagram_type == "use_case":
        items = [
            ("Actor", "Menspesifikasikan himpunan peran yang dimainkan pengguna ketika berinteraksi dengan use case sistem.",
             '<circle cx="35" cy="18" r="9.5" fill="#FFFBEB" stroke="#1E3A5F" stroke-width="1.8"/><line x1="35" y1="27.5" x2="35" y2="45" stroke="#1E3A5F" stroke-width="1.8"/><line x1="21" y1="33" x2="49" y2="33" stroke="#1E3A5F" stroke-width="1.8"/><line x1="35" y1="45" x2="24" y2="61" stroke="#1E3A5F" stroke-width="1.8"/><line x1="35" y1="45" x2="46" y2="61" stroke="#1E3A5F" stroke-width="1.8"/>'),
            ("Use Case", "Deskripsi urutan aksi yang dijalankan sistem yang menghasilkan hasil terukur bagi aktor.",
             '<ellipse cx="40" cy="37" rx="38" ry="19" fill="#F1F6FC" stroke="#1E3A5F" stroke-width="1.8"/><text x="40" y="42" font-family="\'Segoe UI\', Arial" font-size="9pt" font-weight="700" fill="#000000" text-anchor="middle">Use Case</text>'),
            ("Association", "Menghubungkan keterkaitan atau interaksi langsung antara aktor dengan use case.",
             '<line x1="8" y1="37" x2="72" y2="37" stroke="#1E3A5F" stroke-width="2.0"/>'),
            ("Include («include»)", "Menunjukkan bahwa use case sumber secara mutlak memerlukan fungsionalitas use case lain.",
             '<line x1="8" y1="37" x2="68" y2="37" stroke="#1E3A5F" stroke-width="1.8" stroke-dasharray="5,3"/><path d="M 59 32 L 69 37 L 59 42" fill="none" stroke="#1E3A5F" stroke-width="1.8"/><rect x="16" y="27" width="44" height="18" fill="#ffffff" stroke="#64748B" stroke-width="0.8" rx="2"/><text x="38" y="40" font-family="\'Segoe UI\', Arial" font-size="8pt" font-weight="600" font-style="italic" fill="#0F172A" text-anchor="middle">«include»</text>'),
            ("Extend («extend»)", "Menunjukkan perluasan perilaku use case target jika kondisi tertentu terpenuhi.",
             '<line x1="8" y1="37" x2="68" y2="37" stroke="#1E3A5F" stroke-width="1.8" stroke-dasharray="5,3"/><path d="M 59 32 L 69 37 L 59 42" fill="none" stroke="#1E3A5F" stroke-width="1.8"/><rect x="16" y="27" width="44" height="18" fill="#ffffff" stroke="#64748B" stroke-width="0.8" rx="2"/><text x="38" y="40" font-family="\'Segoe UI\', Arial" font-size="8pt" font-weight="600" font-style="italic" fill="#0F172A" text-anchor="middle">«extend»</text>'),
            ("System Boundary", "Membatasi ruang lingkup sistem yang sedang dibangun dari aktor atau sistem eksternal.",
             '<rect x="10" y="11" width="60" height="52" fill="#FFFFFF" stroke="#1E3A5F" stroke-width="1.8"/><rect x="10" y="11" width="60" height="16" fill="#EBF2F8" stroke="#1E3A5F" stroke-width="1.8"/><text x="40" y="23" font-family="\'Segoe UI\', Arial" font-size="7.5pt" font-weight="bold" fill="#1E3A5F" text-anchor="middle">Boundary</text>')
        ]
        title = "Simbol-Simbol Standar Use Case Diagram (Enterprise Architect)"

    elif diagram_type == "activity":
        items = [
            ("Initial Node", "Titik awal dimulainya suatu aliran proses atau aktivitas di dalam diagram.",
             '<circle cx="40" cy="37" r="11" fill="#000000"/>'),
            ("Activity / Action", "Menggambarkan proses, tugas, atau aksi yang dilakukan oleh sistem atau aktor.",
             '<rect x="8" y="20" width="64" height="34" rx="8" fill="#F1F6FC" stroke="#1E3A5F" stroke-width="1.8"/><text x="40" y="42" font-family="\'Segoe UI\', Arial" font-size="9pt" font-weight="700" fill="#000000" text-anchor="middle">Aktivitas</text>'),
            ("Decision Node", "Titik percabangan kondisi dengan satu aliran masuk dan dua atau lebih aliran keluar ber-guard.",
             '<polygon points="40,15 75,37 40,59 5,37" fill="#FFFBEB" stroke="#92400E" stroke-width="1.8"/><text x="40" y="41" font-family="\'Segoe UI\', Arial" font-size="8pt" font-weight="bold" fill="#78350F" text-anchor="middle">Kondisi?</text>'),
            ("Control Flow", "Menunjukkan urutan jalannya alur aktivitas satu ke aktivitas berikutnya.",
             '<line x1="8" y1="37" x2="64" y2="37" stroke="#1E3A5F" stroke-width="2.0"/><polygon points="58 32, 70 37, 58 42" fill="#1E3A5F"/>'),
            ("Swimlane (Partition)", "Mengelompokkan aktivitas berdasarkan entitas atau peran yang bertanggung jawab.",
             '<rect x="10" y="11" width="60" height="52" fill="#FFFFFF" stroke="#334155" stroke-width="1.6"/><rect x="10" y="11" width="60" height="17" fill="#EBF2F8" stroke="#334155" stroke-width="1.6"/><text x="40" y="23" font-family="\'Segoe UI\', Arial" font-size="8pt" font-weight="bold" fill="#000000" text-anchor="middle">Swimlane</text>'),
            ("Activity Final Node", "Menandakan penghentian total dari seluruh aliran alur kerja di dalam diagram.",
             '<circle cx="40" cy="37" r="13" fill="none" stroke="#000000" stroke-width="2.0"/><circle cx="40" cy="37" r="7.5" fill="#000000"/>')
        ]
        title = "Simbol-Simbol Standar Activity Diagram (Enterprise Architect)"

    elif diagram_type == "flowchart":
        items = [
            ("Terminator", "Titik awal (Start) atau akhir (End/Stop) dari suatu alur logika flowchart sistem.",
             '<rect x="8" y="21" width="64" height="32" rx="16" fill="#F1F6FC" stroke="#1E3A5F" stroke-width="1.8"/><text x="40" y="41" font-family="\'Segoe UI\', Arial" font-size="8.5pt" font-weight="bold" fill="#000000" text-anchor="middle">Start/End</text>'),
            ("Process", "Operasi pemrosesan aritmatika, manipulasi data, atau eksekusi fungsi sistem.",
             '<rect x="8" y="21" width="64" height="32" fill="#F1F6FC" stroke="#1E3A5F" stroke-width="1.8"/><text x="40" y="41" font-family="\'Segoe UI\', Arial" font-size="9pt" font-weight="700" fill="#000000" text-anchor="middle">Proses</text>'),
            ("Decision", "Operasi logika atau penentuan keputusan bercabang berdasarkan kondisi True / False.",
             '<polygon points="40,15 75,37 40,59 5,37" fill="#FFFBEB" stroke="#92400E" stroke-width="1.8"/><text x="40" y="41" font-family="\'Segoe UI\', Arial" font-size="8pt" font-weight="bold" fill="#78350F" text-anchor="middle">Kondisi</text>'),
            ("Input / Output (I/O)", "Operasi pemasukan data dari pengguna atau penayangan hasil keluaran oleh program.",
             '<polygon points="8,53 19,21 72,21 61,53" fill="#E4EEF9" stroke="#1E3A5F" stroke-width="1.8"/><text x="40" y="41" font-family="\'Segoe UI\', Arial" font-size="8.5pt" font-weight="700" fill="#000000" text-anchor="middle">Data I/O</text>'),
            ("Flowline / Arrow", "Menunjukkan arah jalannya urutan instruksi proses secara sekuensial.",
             '<line x1="8" y1="37" x2="64" y2="37" stroke="#1E3A5F" stroke-width="2.0"/><polygon points="58 32, 70 37, 58 42" fill="#1E3A5F"/>'),
            ("Connector", "Penyambung aliran proses ke bagian lain pada bagan yang sama untuk merapikan alur.",
             '<circle cx="40" cy="37" r="13" fill="#FFFBEB" stroke="#1E3A5F" stroke-width="1.8"/><text x="40" y="42" font-family="\'Segoe UI\', Arial" font-size="9.5pt" font-weight="bold" fill="#78350F" text-anchor="middle">A</text>')
        ]
        title = "Simbol-Simbol Standar Flowchart Sistem"

    elif diagram_type == "sequence":
        items = [
            ("Actor", "Pengguna atau pihak eksternal yang menginisiasi interaksi skenario.",
             '<circle cx="35" cy="18" r="9" fill="#FFFBEB" stroke="#1E3A5F" stroke-width="1.8"/><line x1="35" y1="27" x2="35" y2="43" stroke="#1E3A5F" stroke-width="1.8"/><line x1="22" y1="33" x2="48" y2="33" stroke="#1E3A5F" stroke-width="1.8"/><line x1="35" y1="43" x2="25" y2="58" stroke="#1E3A5F" stroke-width="1.8"/><line x1="35" y1="43" x2="45" y2="58" stroke="#1E3A5F" stroke-width="1.8"/>'),
            ("Lifeline (Garis Hidup)", "Menyatakan eksistensi objek atau komponen selama kurun waktu interaksi.",
             '<rect x="12" y="10" width="56" height="22" fill="#F1F6FC" stroke="#1E3A5F" stroke-width="1.8"/><text x="40" y="25" font-family="\'Segoe UI\', Arial" font-size="8.5pt" font-weight="bold" fill="#000000" text-anchor="middle">:Objek</text><line x1="40" y1="32" x2="40" y2="64" stroke="#64748B" stroke-width="1.2" stroke-dasharray="5,4"/>'),
            ("Execution Occurrence\n(Activation Bar)", "Rentang waktu aktif suatu objek saat sedang mengeksekusi aksi atau menunggu respon.",
             '<rect x="35" y="15" width="10" height="44" fill="#EBF2F8" stroke="#1E3A5F" stroke-width="1.4"/>'),
            ("Synchronous Message", "Panggilan pesan sinkron (pengirim menunggu balasan pemrosesan sebelum melanjutkan alur).",
             '<line x1="8" y1="37" x2="64" y2="37" stroke="#1E3A5F" stroke-width="1.8"/><polygon points="58 32, 70 37, 58 42" fill="#1E3A5F"/>'),
            ("Self-Call / Recursive\n(Panggilan Mandiri)", "Pemanggilan fungsi internal di dalam objek itu sendiri (seperti kompresi berkas atau validasi).",
             '<path d="M 22 25 L 48 25 L 48 48 L 22 48" fill="none" stroke="#1E3A5F" stroke-width="1.6"/><polygon points="28 43, 20 48, 28 53" fill="#1E3A5F"/><text x="54" y="39" font-family="\'Segoe UI\', Arial" font-size="7pt" font-weight="bold" fill="#0F172A">self()</text>'),
            ("Reply / Return Message", "Pesan kembalian dari pemanggilan pesan sebelumnya (membawa data atau status HTTP).",
             '<line x1="8" y1="37" x2="66" y2="37" stroke="#334155" stroke-width="1.8" stroke-dasharray="5,4"/><path d="M 57 32 L 68 37 L 57 42" fill="none" stroke="#334155" stroke-width="1.8"/>')
        ]
        title = "Simbol-Simbol Standar Sequence Diagram (Enterprise Architect)"

    elif diagram_type == "erd":
        items = [
            ("Entitas\n(Entity)", "Objek data atau tabel utama dalam domain bisnis yang datanya disimpan ke basis data.",
             '<rect x="8" y="18" width="64" height="36" fill="#F1F6FC" stroke="#1E3A5F" stroke-width="1.8" rx="3"/><text x="40" y="40" font-family="\'Segoe UI\', Arial" font-size="8.5pt" font-weight="bold" fill="#000000" text-anchor="middle">ENTITAS</text>'),
            ("Relasi Semantik\n(Relationship)", "Hubungan asosiasi kata kerja antara dua atau lebih entitas data pada Notasi Chen.",
             '<polygon points="40,13 72,36 40,59 8,36" fill="#FFFBEB" stroke="#92400E" stroke-width="1.8"/><text x="40" y="40" font-family="\'Segoe UI\', Arial" font-size="8pt" font-weight="bold" fill="#78350F" text-anchor="middle">RELASI</text>'),
            ("Atribut\n(Attribute)", "Field atau karakteristik data yang menjelaskan spesifikasi suatu entitas.",
             '<ellipse cx="40" cy="36" rx="32" ry="17" fill="#F8FAFC" stroke="#475569" stroke-width="1.4"/><text x="40" y="40" font-family="\'Segoe UI\', Arial" font-size="8.5pt" font-weight="600" fill="#0F172A" text-anchor="middle">atribut</text>'),
            ("Atribut Primary Key\n(Kunci Utama)", "Atribut kunci unik pengenal baris data (ditandai dengan warna merah & teks garis bawah).",
             '<ellipse cx="40" cy="36" rx="32" ry="17" fill="#FEF2F2" stroke="#991B1B" stroke-width="1.4"/><text x="40" y="40" font-family="\'Segoe UI\', Arial" font-size="8.5pt" font-weight="bold" text-decoration="underline" fill="#7F1D1D" text-anchor="middle">id_pk</text>'),
            ("Kardinalitas 1 : N\n(Chen Notation)", "Satu baris data entitas induk berelasi dengan banyak (N) baris data entitas anak.",
             '<line x1="6" y1="36" x2="74" y2="36" stroke="#1E3A5F" stroke-width="2.0"/><rect x="10" y="25" width="18" height="22" fill="#ffffff" stroke="#1E3A5F" stroke-width="1.5" rx="2"/><text x="19" y="41" font-family="\'Segoe UI\', Arial" font-size="9pt" font-weight="bold" fill="#000000" text-anchor="middle">1</text><rect x="52" y="25" width="18" height="22" fill="#ffffff" stroke="#1E3A5F" stroke-width="1.5" rx="2"/><text x="61" y="41" font-family="\'Segoe UI\', Arial" font-size="9pt" font-weight="bold" fill="#000000" text-anchor="middle">N</text>'),
            ("Crow's Foot (1 : N)\n(Physical Model)", "Garis relasi fisik MySQL dengan penanda One (dua garis tegak) dan Many (kaki gagak 3 cabang).",
             '<line x1="6" y1="36" x2="74" y2="36" stroke="#1E3A5F" stroke-width="1.8"/><line x1="16" y1="30" x2="16" y2="42" stroke="#1E3A5F" stroke-width="1.8"/><line x1="22" y1="30" x2="22" y2="42" stroke="#1E3A5F" stroke-width="1.8"/><path d="M 74 30 L 62 36 L 74 42" fill="none" stroke="#1E3A5F" stroke-width="1.8"/>'),
            ("Badge [PK] & [FK]\n(Kolom Tabel)", "Badge identifikasi penanda kolom Primary Key (kuning) dan Foreign Key (biru) pada skema tabel relasional.",
             '<rect x="12" y="28" width="26" height="16" fill="#FEF08A" stroke="#CA8A04" stroke-width="0.9" rx="2"/><text x="25" y="40" font-family="\'Segoe UI\', Arial" font-size="7.5pt" font-weight="bold" fill="#854D0E" text-anchor="middle">PK</text><rect x="42" y="28" width="26" height="16" fill="#DBEAFE" stroke="#3B82F6" stroke-width="0.9" rx="2"/><text x="55" y="40" font-family="\'Segoe UI\', Arial" font-size="7.5pt" font-weight="bold" fill="#1D4ED8" text-anchor="middle">FK</text>')
        ]
        title = "Simbol-Simbol Standar Data Model (ERD Chen & Physical Relational Model)"

    row_height = 74
    table_top = 46
    header_h = 32
    table_left = 25
    table_width = 910
    col_no_w = 55
    col_sym_w = 150
    col_name_w = 215
    c1 = table_left                       # 25
    c2 = c1 + col_no_w                    # 80
    c3 = c2 + col_sym_w                   # 230
    c4 = c3 + col_name_w                  # 445
    c5 = table_left + table_width         # 935

    total_table_height = header_h + len(items) * row_height
    svg_height = table_top + total_table_height + 22
    w = 960

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {svg_height}" width="{w}" height="{svg_height}">
  {get_defs()}
  <rect width="{w}" height="{svg_height}" fill="#ffffff"/>
  {make_ea_frame(w, svg_height, "pkg", "Standar Notasi", title)}

  <!-- Table Header -->
  <rect x="{table_left}" y="{table_top}" width="{table_width}" height="{header_h}" fill="#E4EEF9" stroke="#334155" stroke-width="1.6"/>
  <line x1="{c2}" y1="{table_top}" x2="{c2}" y2="{table_top + header_h}" stroke="#475569" stroke-width="1.2"/>
  <line x1="{c3}" y1="{table_top}" x2="{c3}" y2="{table_top + header_h}" stroke="#475569" stroke-width="1.2"/>
  <line x1="{c4}" y1="{table_top}" x2="{c4}" y2="{table_top + header_h}" stroke="#475569" stroke-width="1.2"/>
  <text x="{(c1 + c2)/2}" y="{table_top + 21}" font-family="'Segoe UI', Arial, sans-serif" font-size="9.5pt" font-weight="bold" fill="#000000" text-anchor="middle">No</text>
  <text x="{(c2 + c3)/2}" y="{table_top + 21}" font-family="'Segoe UI', Arial, sans-serif" font-size="9.5pt" font-weight="bold" fill="#000000" text-anchor="middle">Bentuk Simbol</text>
  <text x="{c3 + 12}" y="{table_top + 21}" font-family="'Segoe UI', Arial, sans-serif" font-size="9.5pt" font-weight="bold" fill="#000000">Nama Simbol</text>
  <text x="{c4 + 15}" y="{table_top + 21}" font-family="'Segoe UI', Arial, sans-serif" font-size="9.5pt" font-weight="bold" fill="#000000">Fungsi / Keterangan</text>
'''
    y = table_top + header_h
    for i, (name, desc, sym_svg) in enumerate(items):
        bg = "#ffffff" if i % 2 == 0 else "#F8FAFC"
        name_parts = name.split('\n')
        if len(name_parts) > 1:
            name_svg = f'<text x="{c3 + 12}" y="{y + 33}" font-family="\'Segoe UI\', Arial, sans-serif" font-size="9.5pt" font-weight="bold" fill="#000000">{name_parts[0]}</text>'
            name_svg += f'<text x="{c3 + 12}" y="{y + 50}" font-family="\'Segoe UI\', Arial, sans-serif" font-size="8.5pt" font-weight="600" fill="#1E293B">{name_parts[1]}</text>'
        else:
            name_svg = f'<text x="{c3 + 12}" y="{y + 42}" font-family="\'Segoe UI\', Arial, sans-serif" font-size="9.5pt" font-weight="bold" fill="#000000">{name_parts[0]}</text>'

        svg += f'''
  <rect x="{table_left}" y="{y}" width="{table_width}" height="{row_height}" fill="{bg}" stroke="#64748B" stroke-width="1.1"/>
  <line x1="{c2}" y1="{y}" x2="{c2}" y2="{y + row_height}" stroke="#94A3B8" stroke-width="1.0"/>
  <line x1="{c3}" y1="{y}" x2="{c3}" y2="{y + row_height}" stroke="#94A3B8" stroke-width="1.0"/>
  <line x1="{c4}" y1="{y}" x2="{c4}" y2="{y + row_height}" stroke="#94A3B8" stroke-width="1.0"/>
  <text x="{(c1 + c2)/2}" y="{y + 43}" font-family="'Segoe UI', Arial, sans-serif" font-size="9.5pt" font-weight="bold" fill="#0F172A" text-anchor="middle">{i+1}</text>
  <g transform="translate({c2 + 35}, {y})">
    {sym_svg}
  </g>
  {name_svg}
  <foreignObject x="{c4 + 15}" y="{y + 13}" width="465" height="54">
    <div xmlns="http://www.w3.org/1999/xhtml" style="font-family: 'Segoe UI', Arial, sans-serif; font-size: 13px; font-weight: 500; color: #0F172A; line-height: 1.4;">
      {desc}
    </div>
  </foreignObject>
'''
        y += row_height

    svg += '</svg>'
    return svg
