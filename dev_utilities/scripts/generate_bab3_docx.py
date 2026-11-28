"""
Script to Generate Complete BAB 3 Document for Kerja Praktek (KP) Report
Format: Microsoft Word (.docx) complying with Universitas Pamulang academic standards.
"""

import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
docs_dir = os.path.join(base_dir, "docs")
figma_dir = os.path.join(base_dir, "frontend", "public", "figma-reference")
dokumen_dir = os.path.join(docs_dir, "dokumen")
os.makedirs(dokumen_dir, exist_ok=True)
docx_output = os.path.join(dokumen_dir, "BAB_3_Laporan_KP_Helpdesk_Ticketing_GTT.docx")

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>'))

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('w:top', top), ('w:bottom', bottom), ('w:left', left), ('w:right', right)]:
        node = OxmlElement(m)
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def set_table_borders(table, color="D1D5DB", sz="4", val="single"):
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'  <w:top w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'  <w:bottom w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'  <w:left w:val="none"/>'
        f'  <w:right w:val="none"/>'
        f'  <w:insideH w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'  <w:insideV w:val="none"/>'
        f'</w:tblBorders>'
    )
    tblPr.append(borders)

def build_bab3_document():
    doc = docx.Document()

    # Margin: Kiri 4 cm (1.57 in), Atas 3 cm (1.18 in), Kanan 3 cm (1.18 in), Bawah 3 cm (1.18 in) - Standar Skripsi/KP Unpam
    for section in doc.sections:
        section.page_width = Inches(8.27)
        section.page_height = Inches(11.69)
        section.top_margin = Inches(1.18)
        section.bottom_margin = Inches(1.18)
        section.left_margin = Inches(1.57)
        section.right_margin = Inches(1.18)

    # Styles
    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Times New Roman'
    normal_style.font.size = Pt(12)
    normal_style.font.color.rgb = RGBColor(15, 23, 42) # Slate 900
    normal_style.paragraph_format.line_spacing = 1.5
    normal_style.paragraph_format.space_after = Pt(4)
    normal_style.paragraph_format.space_before = Pt(0)

    def add_chapter_title(title_text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(18)
        p.paragraph_format.line_spacing = 1.5
        run = p.add_run("BAB III\n" + title_text)
        run.bold = True
        run.font.size = Pt(14)
        run.font.name = 'Times New Roman'

    def add_h2(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.line_spacing = 1.5
        run = p.add_run(text)
        run.bold = True
        run.font.size = Pt(12.5)
        run.font.name = 'Times New Roman'
        return p

    def add_h3(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(10)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.line_spacing = 1.5
        run = p.add_run(text)
        run.bold = True
        run.font.size = Pt(12)
        run.font.name = 'Times New Roman'
        return p

    def add_h4(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.line_spacing = 1.5
        run = p.add_run(text)
        run.bold = True
        run.italic = True
        run.font.size = Pt(12)
        run.font.name = 'Times New Roman'
        return p

    def add_para(text, indent=True):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.line_spacing = 1.5
        p.paragraph_format.space_after = Pt(6)
        if indent:
            p.paragraph_format.first_line_indent = Inches(0.4)
        run = p.add_run(text)
        run.font.name = 'Times New Roman'
        run.font.size = Pt(12)
        return p

    def add_formula(lines, left_indent=0.5):
        if isinstance(lines, str):
            lines = [l.strip() for l in lines.split('\n') if l.strip()]
        for line in lines:
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.left_indent = Inches(left_indent)
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.line_spacing = 1.15
            run = p.add_run(line)
            run.font.name = 'Consolas'
            run.font.size = Pt(10.5)
            run.bold = True
            run.font.color.rgb = RGBColor(30, 41, 59)

    def add_bullet(text, bold_prefix=""):
        p = doc.add_paragraph(style='List Bullet')
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.line_spacing = 1.5
        p.paragraph_format.space_after = Pt(4)
        if bold_prefix:
            r_bold = p.add_run(bold_prefix)
            r_bold.bold = True
            r_bold.font.name = 'Times New Roman'
            r_bold.font.size = Pt(12)
        r_text = p.add_run(text)
        r_text.font.name = 'Times New Roman'
        r_text.font.size = Pt(12)
        return p

    def add_img(img_rel_path, caption_text, width_inches=5.8):
        full_path = os.path.join(base_dir, img_rel_path) if not os.path.isabs(img_rel_path) else img_rel_path
        if not os.path.exists(full_path):
            # Try searching in categorized folders
            fname = os.path.basename(img_rel_path)
            for sub in [
                "diagrams/simbol",
                "diagrams/01_use_case",
                "diagrams/02_activity",
                "diagrams/03_sequence",
                "diagrams/04_class",
                "diagrams/05_database",
                "diagrams/06_flowchart",
                "referensi",
                "dokumen",
                "WEB VIEW"
            ]:
                cand = os.path.join(docs_dir, sub, fname)
                if os.path.exists(cand):
                    full_path = cand
                    break
        if os.path.exists(full_path):
            p_img = doc.add_paragraph()
            p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_img.paragraph_format.space_before = Pt(8)
            p_img.paragraph_format.space_after = Pt(4)
            p_img.add_run().add_picture(full_path, width=Inches(width_inches))

            p_cap = doc.add_paragraph()
            p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_cap.paragraph_format.space_before = Pt(2)
            p_cap.paragraph_format.space_after = Pt(10)
            r = p_cap.add_run(caption_text)
            r.font.name = 'Times New Roman'
            r.font.size = Pt(10.5)
            r.italic = True
        else:
            print(f"Warning: Image file not found: {full_path}")

    # ================= HEADER BAB III =================
    add_chapter_title("ANALISA DAN PERANCANGAN SISTEM")

    # ================= 3.1 TINJAUAN PUSTAKA =================
    add_h2("3.1 Tinjauan Pustaka")
    add_para(
        "Tinjauan pustaka merupakan kajian terhadap hasil-hasil penelitian terdahulu yang relevan dengan topik penelitian yang diangkat, yaitu sistem informasi helpdesk ticketing berbasis web, Service Level Agreement (SLA), incident tracking, serta penanganan gangguan infrastruktur teknologi informasi. Untuk menjamin kebaruan (state of the art) dan orisinalitas dari perancangan sistem ini, telaah literatur dibatasi maksimal tiga tahun ke belakang (rentang tahun 2023 hingga 2026). Kajian ini berfokus pada analisis perbandingan metodologi, fitur, keunggulan, serta keterbatasan penelitian sebelumnya sebagai landasan penyempurnaan sistem yang diimplementasikan pada PT Global Transformasi Teknologi."
    )

    add_para(
        "Berikut adalah ulasan mendalam mengenai 6 (enam) penelitian rujukan terkait sistem helpdesk ticketing:"
    )

    add_bullet(
        "Fadli & Junianto (2023) dalam penelitiannya berjudul \"Analisa dan Perancangan Sistem Informasi IT-Helpdesk Berbasis Web Framework Laravel: Studi Kasus Lion Air Group\" (diterbitkan pada LOGIC: Jurnal Ilmu Komputer dan Pendidikan). Penelitian ini merancang sistem IT-Helpdesk berbasis framework PHP Laravel untuk menangani pencatatan tiket gangguan operasional internal maskapai. Metode pengembangan yang digunakan adalah Waterfall. Hasil penelitian menunjukkan sistem mampu memangkas waktu pelaporan kendala perangkat keras dan jaringan. Namun, sistem belum dilengkapi fitur kalkulasi SLA secara real-time dan mekanisme hold duration saat terjadi kendala suku cadang.",
        "1. Fadli & Junianto (2023) - "
    )

    add_bullet(
        "Christina & Ziveria (2024) dalam penelitian berjudul \"Perancangan Sistem Aplikasi Support Ticketing Berbasis Web pada PT ABCD\" (diterbitkan pada KALBISIANA: Jurnal Sains, Bisnis dan Teknologi). Penelitian ini membangun web support ticketing untuk mengelola keluhan pelanggan korporat B2B. Metode yang digunakan adalah Rapid Application Development (RAD) dengan pengujian Black Box Testing. Sistem berhasil mendokumentasikan log percakapan antara klien dan teknisi, namun belum menyediakan integrasi tiket bertingkat ke vendor prinsipal (OEM) dan belum mendukung tokenisasi pelacakan publik tanpa login.",
        "2. Christina & Ziveria (2024) - "
    )

    add_bullet(
        "Desfrian, et al. (2024) dalam risetnya yang berjudul \"Analisis dan Perancangan Sistem Informasi Helpdesk Berbasis Web Menggunakan Framework CodeIgniter pada PT Harapan Inti Persada Indah (HIPI)\" (Journal of Scientech Research and Development). Fokus riset adalah menggantikan formulir keluhan manual berbasis kertas menjadi web terpadu. Meskipun mempermudah rekapitulasi gangguan mingguan, arsitektur database masih belum mengadopsi normalisasi penuh hingga 3NF dan belum memiliki modul ITIL Knowledge Base sebagai referensi penyelesaian insiden berulang.",
        "3. Desfrian, et al. (2024) - "
    )

    add_bullet(
        "Muslim, et al. (2024) dalam penelitian bertajuk \"Sistem Informasi Helpdesk Ticketing untuk IT Support Berbasis Web (Studi Kasus: Perum BULOG Kanwil Riau dan Kepri)\" (Jurnal Mahasiswa Aplikasi Teknologi Informasi dan Sains). Penelitian ini menerapkan penugasan tiket terpusat kepada teknisi IT support internal logistik. Hasil pengujian menunjukkan peningkatan kepuasan staf operasional sebesar 78%. Keterbatasan sistem ini adalah tidak adanya penghentian sementara (freeze) durasi SLA saat proses penanganan menunggu konfirmasi pengguna atau pengiriman barang pihak ketiga.",
        "4. Muslim, et al. (2024) - "
    )

    add_bullet(
        "Cahyadi & Ramayanti (2025) dalam publikasinya yang berjudul \"Transformasi Digital Layanan Internal Melalui Aplikasi Helpdesk Ticketing Berbasis Web di PT Centrepark Citra Corpora\" (Riau Jurnal Teknik Informatika). Penelitian ini meneliti otomatisasi alur tiket operasional lapangan menggunakan metode Agile Scrum. Sistem menyediakan dashboard visualisasi tiket per lokasi, tetapi belum mengimplementasikan Role-Based Access Control (RBAC) yang fleksibel untuk memisahkan hak pantau tim Sales terhadap kuota kontrak pelanggan.",
        "5. Cahyadi & Ramayanti (2025) - "
    )

    add_bullet(
        "Fachrudin, et al. (2025) dengan riset berjudul \"Pengembangan Aplikasi Website Helpdesk IT dengan Implementasi Algoritma Distribusi Tiket Studi Kasus: Corporate IT Lintasarta\" (Nusantara Journal of Multidisciplinary Science). Penelitian ini menguji algoritma penyeimbangan beban tiket kepada staf teknis. Kelebihannya adalah pembagian beban kerja yang merata. Namun demikian, sistem belum mengintegrasikan pencatatan riwayat eskalasi ke vendor OEM internasional (seperti HPE TAC, Cisco TAC) dan mekanisme verifikasi status audit keamanan anti-IDOR.",
        "6. Fachrudin, et al. (2025) - "
    )

    add_para(
        "Untuk mempertegas posisi penelitian dan kebaruan sistem yang dikembangkan pada Kerja Praktek ini, disusun matriks komparasi penelitian terdahulu dengan sistem usulan pada Tabel 3.1 berikut:"
    )

    # Tabel 3.1 Matriks Komparasi Tinjauan Pustaka
    p_t1 = doc.add_paragraph()
    p_t1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_t1 = p_t1.add_run("Tabel 3.1 Matriks Komparasi Penelitian Terdahulu dan Sistem Usulan GTT")
    r_t1.bold = True
    r_t1.font.name = 'Times New Roman'
    r_t1.font.size = Pt(11)

    t1 = doc.add_table(rows=7, cols=5)
    t1.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t1)

    headers = ["No", "Peneliti & Tahun", "Metode", "Hasil & Fitur Unggulan", "Diferensiasi / Kebaruan Sistem GTT"]
    for j, h in enumerate(headers):
        cell = t1.cell(0, j)
        cell.text = h
        set_cell_background(cell, "1E293B")
        set_cell_margins(cell, 120, 120, 150, 150)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for run in p.runs:
            run.font.name = 'Times New Roman'
            run.font.size = Pt(10)
            run.font.color.rgb = RGBColor(255, 255, 255)
            run.bold = True

    t1_data = [
        ("1", "Fadli & Junianto (2023)", "Waterfall, Laravel", "Pencatatan gangguan internal maskapai penerbangan.", "Sistem GTT dilengkapi Countdown SLA Real-Time per detik & SLA Freeze Timer saat part indent."),
        ("2", "Christina & Ziveria (2024)", "RAD, Black Box", "Pencatatan log pesan keluhan customer B2B.", "Sistem GTT mengintegrasikan Eskalasi Multi-Tier ke Vendor OEM (HPE, Cisco) dengan Case ID TAC."),
        ("3", "Desfrian, et al. (2024)", "SDLC, CodeIgniter", "Digitalisasi form keluhan internal PT HIPI.", "Sistem GTT mengadopsi normalisasi 3NF, audit log keamanan, dan repositori ITIL Runbook Knowledge Base."),
        ("4", "Muslim, et al. (2024)", "Waterfall, PHP MySQL", "Pengelolaan tiket IT Support Perum BULOG.", "Sistem GTT menyediakan Tokenized Anti-IDOR URL untuk pemantauan live oleh klien tanpa harus login."),
        ("5", "Cahyadi & Ramayanti (2025)", "Agile Scrum", "Monitoring tiket operasional internal gedung/lapangan.", "Sistem GTT menambahkan peran khusus Sales/Account Manager untuk memonitor kontrak SLA & kuota tiket."),
        ("6", "Fachrudin, et al. (2025)", "Round Robin, Web", "Algoritma penyeimbangan distribusi tiket teknisi.", "Sistem GTT memadukan quick presets, milestone attachment, dan export reporting SLA komprehensif.")
    ]

    for i, row in enumerate(t1_data):
        for j, val in enumerate(row):
            cell = t1.cell(i+1, j)
            cell.text = val
            set_cell_background(cell, "FFFFFF" if i % 2 == 0 else "F8FAFC")
            set_cell_margins(cell, 80, 80, 120, 120)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if j == 0 else WD_ALIGN_PARAGRAPH.LEFT
            for run in p.runs:
                run.font.name = 'Times New Roman'
                run.font.size = Pt(9.5)

    # ================= 3.2 PROSEDUR KERJA PRAKTEK =================
    add_h2("3.2 Prosedur Kerja Praktek")
    add_para(
        "Prosedur Kerja Praktek memuat rangkaian metodologi sistematis yang dilakukan dalam merancang dan mengembangkan sistem Helpdesk Ticketing pada PT Global Transformasi Teknologi. Prosedur ini terbagi menjadi dua bagian utama: (a) Perancangan Sistem menggunakan Unified Modeling Language (UML) dan Entity Relationship Model, serta (b) Perancangan Perangkat Lunak menggunakan Flowchart sistem. Seluruh artefak diagram dimodelkan secara terstruktur menggunakan Enterprise Architect dan diekspor dalam format pertukaran data XMI 2.1 untuk menjamin integritas rekayasa perangkat lunak."
    )

    add_h3("3.2.1 Penjelasan Simbol-Simbol Diagram")
    add_para(
        "Dalam mendeskripsikan spesifikasi arsitektur fungsional, relasi data, dan alur kontrol perangkat lunak, digunakan notasi standar internasional UML (Unified Modeling Language), ERD (Entity Relationship Diagram), dan Flowchart ANSI/ISO. Pemahaman terhadap simbol-simbol diagram sangat penting agar implementasi sistem selaras dengan dokumentasi teknis."
    )

    add_h4("1. Simbol Use Case Diagram")
    add_para(
        "Use Case Diagram digunakan untuk memvisualisasikan interaksi antara aktor (pengguna atau sistem eksternal) dengan fungsionalitas utama yang disediakan oleh perangkat lunak. Simbol-simbol yang digunakan disajikan pada Gambar 3.1 berikut:"
    )
    add_img("docs/simbol_use_case.png", "Gambar 3.1 Simbol-Simbol Standar Use Case Diagram", 5.8)

    add_h4("2. Simbol Activity Diagram")
    add_para(
        "Activity Diagram memodelkan aliran aktivitas bisnis, urutan proses kerja operasional, percabangan keputusan, dan sinkronisasi paralel di dalam swimlane penanggung jawab proses. Simbol-simbol Activity Diagram ditampilkan pada Gambar 3.2:"
    )
    add_img("docs/simbol_activity_diagram.png", "Gambar 3.2 Simbol-Simbol Standar Activity Diagram", 5.8)

    add_h4("3. Simbol Flowchart Perangkat Lunak")
    add_para(
        "Flowchart menyajikan representasi grafis mengenai urutan logika algoritma dan instruksi eksekusi kode program dari titik awal (start) hingga akhir (end). Simbol-simbol standar Flowchart ditunjukkan pada Gambar 3.3:"
    )
    add_img("docs/simbol_flowchart.png", "Gambar 3.3 Simbol-Simbol Standar Flowchart Perangkat Lunak", 5.8)

    add_h4("4. Simbol Sequence Diagram")
    add_para(
        "Sequence Diagram memperlihatkan interaksi dinamis antar objek atau komponen sistem berdasarkan urutan waktu (sekuensial). Simbol-simbol Sequence Diagram disajikan pada Gambar 3.4:"
    )
    add_img("docs/simbol_sequence_diagram.png", "Gambar 3.4 Simbol-Simbol Standar Sequence Diagram", 5.8)

    add_h4("5. Simbol Entity Relationship Diagram (ERD)")
    add_para(
        "Entity Relationship Diagram (ERD) mendefinisikan struktur data konseptual, entitas bisnis, atribut, primary key, serta relasi kardinalitas antar entitas basis data. Simbol-simbol ERD disajikan pada Gambar 3.5:"
    )
    add_img("docs/simbol_erd.png", "Gambar 3.5 Simbol-Simbol Standar Entity Relationship Diagram", 5.8)

    # 3.2.2 Perancangan Sistem
    add_h3("3.2.2 Perancangan Sistem")
    add_para(
        "Perancangan sistem ditujukan untuk mengonversi kebutuhan bisnis layanan IT Helpdesk pada PT Global Transformasi Teknologi menjadi rancangan arsitektur berbasis objek yang komprehensif."
    )

    add_h4("a. Activity Diagram Sistem Berjalan (Existing)")
    add_para(
        "Berdasarkan hasil observasi operasional di PT Global Transformasi Teknologi, alur kerja helpdesk yang saat ini berjalan masih bersifat manual dan tersebar di berbagai saluran komunikasi tidak terpusat (WhatsApp, email, telepon). Koordinasi eskalasi ke vendor pihak ketiga dicatat secara parsial, dan dokumentasi penutupan tiket dimasukkan secara manual ke dalam lembar kerja spreadsheet (Microsoft Excel)."
    )
    add_img("docs/activity_diagram_sistem_berjalan.png", "Gambar 3.6 Activity Diagram Alur Sistem Berjalan (Existing Helpdesk Glotra)", 6.0)

    add_para(
        "Berdasarkan Gambar 3.6, analisis terhadap kelemahan dan kendala sistem berjalan meliputi:"
    )
    add_bullet("Tidak adanya monitoring Service Level Agreement (SLA) otomatis, sehingga potensi keterlambatan first response maupun resolusi tiket sering terjadi tanpa ada peringatan dini (early warning).", "1. Ketiadaan SLA Timer: ")
    add_bullet("Pencatatan kasus selesai ke dalam file Excel rawan terjadi human-error, duplikasi data, risiko tertimpa (overwrite), serta keterbatasan akses simultan oleh banyak anggota tim.", "2. Dokumentasi Spreadsheet Manual: ")
    add_bullet("Riwayat eskalasi ke vendor principal (OEM) seperti nomor tiket TAC HPE, Cisco, atau VMware tidak tersinkronisasi, menyulitkan pelacakan histori pemeliharaan aset klien.", "3. Pelacakan Eskalasi Terisolasi: ")
    add_bullet("Klien tidak memiliki sarana mandiri (self-service) untuk memantau status pengerjaan tiket mereka secara transparan, sehingga staf helpdesk dibebani pertanyaan berulang melalui chat WhatsApp.", "4. Kurangnya Transparansi Klien: ")

    add_h4("b. Activity Diagram Sistem Usulan")
    add_para(
        "Untuk menuntaskan kendala pada sistem berjalan, dirancang Sistem Usulan Helpdesk Ticketing Web berbasis otomasi penuh. Sistem usulan membagi tanggung jawab ke dalam lima swimlane: Customer PIC / Klien (Pelapor), Admin / Helpdesk Lead (Service Delivery Lead), Sistem Web Helpdesk (Automated Engine & DB), IT Support Engineer (Technical Specialist), dan Vendor Principal OEM (TAC Support & Part Indent)."
    )
    add_img("docs/activity_diagram_sistem_usulan.png", "Gambar 3.7 Activity Diagram Sistem Usulan (Web Helpdesk GTT)", 6.0)

    add_para(
        "Keunggulan dan tahapan terotomatisasi pada sistem usulan antara lain:"
    )
    add_bullet("Laporan insiden yang masuk diverifikasi oleh Admin/Lead, kemudian sistem secara otomatis membangkitkan nomor tiket unik TICK-YYYYMMDD-XXXX, menetapkan batas waktu SLA (Response & Resolution Deadline), mengenkripsi token tautan tracking anti-IDOR, serta mengirim notifikasi email otomatis via Universal SMTP Gateway.", "1. Otomasi Penomoran, SLA & Email: ")
    add_bullet("Saat tiket ditugaskan, engineer menerima notifikasi dan mengubah status ke 'IN_PROGRESS', yang secara otomatis menghentikan timer SLA First Touch Response dan membuka panduan SOP runbook Knowledge Base.", "2. Tracking Respon Teknisi & SOP: ")
    add_bullet("Disediakan fitur 'SLA Pause / Freeze'. Jika penanganan terkendala pengadaan suku cadang inden (Part Indent), kendala vendor, atau persetujuan klien, durasi SLA dibekukan sementara sehingga teknisi tidak terkena penalti breach yang tidak adil.", "3. Mekanisme SLA Freeze Terintegrasi: ")
    add_bullet("Pencatatan milestone pengerjaan (0-100%) dilengkapi fitur kompresi foto otomatis berbasis HTML5 Canvas (< 400KB Full HD) sehingga upload bukti pekerjaan cepat dan menghemat ruang penyimpanan server.", "4. Kompresi Bukti Foto Otomatis: ")
    add_bullet("Klien memverifikasi hasil perbaikan secara mandiri melalui tautan Magic Link ber-token aman dan memberikan konfirmasi penyelesaian (confirm resolved), yang dilanjutkan verifikasi akhir penutupan tiket (CLOSED) oleh Admin serta opsi pengarsipan solusi ke Knowledge Base.", "5. Verifikasi Klien & Penutupan Tiket: ")

    add_h4("c. Use Case Diagram dan Skenario Use Case")
    add_para(
        "Use Case Diagram menggambarkan interelasi fungsional sistem dengan aktor-aktor yang terlibat. Sistem Helpdesk GTT memiliki 2 (dua) aktor utama berbasis Role-Based Access Control (RBAC), yaitu: (1) Admin / CPIG (Service Delivery Lead) yang bertanggung jawab atas pengelolaan master data, konfigurasi SLA policy, pembuatan tiket, dispatch penugasan, monitoring SLA, tracking kuota, serta export reporting, dan (2) IT Support Engineer (Technical Specialist) yang bertugas mengeksekusi penanganan teknis tiket, mencatat milestone pengerjaan, mengajukan pembekuan timer SLA Hold, eskalasi vendor OEM, hingga penyelesaian resolusi dan pengelolaan runbook ITIL knowledge base. Seluruh fungsionalitas operasional sistem disyaratkan melalui gerbang autentikasi terpusat (Login & Autentikasi RBAC), di mana hak akses masing-masing aktor didistribusikan melalui relasi «include» sesuai matriks otorisasi peran."
    )
    add_img("docs/use_case_diagram.png", "Gambar 3.8 Use Case Diagram Sistem Helpdesk Ticketing GTT", 6.0)

    add_para(
        "Rincian deskripsi skenario (use case specification) untuk setiap use case disajikan pada tabel berikut:"
    )

    # Skenario Use Case Table (12 Use Case Terpadu - 2 Aktor Utama)
    uc_scenarios = [
        ("UC01", "Login & Autentikasi RBAC", "Admin / CPIG, IT Support Engineer", "Pengguna belum login dan mengakses halaman web helpdesk ticketing.", "Kredensial email & password diverifikasi, token sesi dibuat, otorisasi menu dimuat sesuai role.", "Pengguna input email & password -> Sistem verifikasi hash argon2/bcrypt -> Validasi role (ADMIN / ENGINEER) -> Redirect ke Dashboard."),
        ("UC02", "Kelola Master Data & SLA Policy", "Admin / CPIG", "Admin telah terautentikasi ke sistem dengan hak akses administratif.", "Data Master Customer, PIC, Kategori Insiden, Vendor OEM, dan SLA Policy tersimpan di basis data.", "Admin membuka menu Master Data -> Pilih entitas -> Input parameter konfigurasi SLA (target response & resolution hours) -> Sistem validasi dan persistensi ke database."),
        ("UC03", "Pembuatan Tiket Baru & Auto Penomoran Format GTT", "Admin / CPIG", "Admin menerima laporan gangguan dari klien dan mengakses form registrasi tiket.", "Tiket gangguan tersimpan dengan status 'OPEN', nomor unik TICK-YYYYMMDD-XXXX diterbitkan, timer SLA diinisialisasi.", "Admin input data tiket (pilih customer, PIC, kategori, severity, quick preset, judul, deskripsi) -> Sistem menghitung batas waktu SLA -> Simpan tiket & blast notifikasi."),
        ("UC04", "Dispatch & Penugasan Tiket ke Engineer", "Admin / CPIG", "Tiket gangguan berada pada antrean dengan status 'OPEN'.", "Tiket memiliki assignedToId, status diperbarui menjadi 'ASSIGNED', teknisi menerima penugasan.", "Admin meninjau tiket masuk -> Memilih IT Support Engineer berdasarkan spesialisasi & beban kerja -> Submit dispatch penugasan -> Sistem update status tiket."),
        ("UC05", "Monitoring SLA Realtime & Countdown Indikator", "Admin / CPIG", "Tiket dalam status operasional aktif (OPEN / ASSIGNED / IN_PROGRESS).", "Sistem menampilkan indikator sisa waktu SLA per detik secara realtime dengan visual badge dinamis.", "Sistem menghitung selisih deadline SLA terhadap waktu server terkini (memperhitungkan paused duration) -> Render progress bar & color-coded warning/breach."),
        ("UC06", "Tracking Status Tiket & Kuota Pelanggan", "Admin / CPIG", "Admin membuka modul monitoring portofolio layanan helpdesk.", "Riwayat tiket, lifecycle status, dan konsumsi kuota kontrak maintenance klien tertampil terperinci.", "Admin memfilter tiket per perusahaan klien -> Sistem mengagregasi total tiket aktif, SLA compliance rate, dan rekap utilisasi kontrak pelanggan."),
        ("UC07", "Export Laporan SLA PDF/XLS & Audit Log Keamanan", "Admin / CPIG", "Admin memerlukan laporan evaluasi berkala SLA dan rekaman audit trail sistem.", "File rekapitulasi performa terunduh (format PDF/Excel) dan seluruh aktivitas audit log tercatat.", "Pilih rentang periode waktu -> Tentukan filter status & kategori -> Klik 'Export PDF' / 'Export Excel' -> Sistem kompilasi ringkasan MTTR & unduh dokumen."),
        ("UC08", "Log Milestone Pengerjaan & Upload Bukti File", "IT Support Engineer", "Tiket telah di-assign dan teknisi memulai aktivitas troubleshooting.", "Riwayat progres penanganan tersimpan pada timeline beserta berkas bukti (log/foto konfigurasi).", "Engineer membuka detail tiket -> Klik 'Tambah Milestone' -> Input aktivitas, analisa teknis, catatan -> Unggah attachment file pendukung -> Simpan riwayat."),
        ("UC09", "Freeze Timer SLA Hold (Part Indent / Klien)", "IT Support Engineer", "Terjadi hambatan di luar kendali teknis (menunggu suku cadang vendor atau persetujuan klien).", "Timer resolusi tiket dibekukan (isPaused = true), durasi jeda tercatat di tabel sla_hold_logs.", "Engineer klik 'Request SLA Hold' -> Pilih kategori hold (PART_INDENT / CLIENT_PENDING) -> Input alasan & estimasi -> Sistem bekukan timer -> Klik 'Resume SLA' saat kendala selesai."),
        ("UC10", "Eskalasi Tier Vendor OEM & Registrasi Case ID TAC", "IT Support Engineer", "Insiden kritis memerlukan keterlibatan TAC prinsipal perangkat (HPE, Cisco, VMware).", "Tiket ditandai eskalasi tier vendor, nomor Case ID eksternal dan nama TAC support tercatat resmi.", "Engineer memilih menu 'Eskalasi Vendor' -> Pilih Principal OEM -> Input nomor Case ID TAC & contact engineer -> Simpan log komunikasi eskalasi vendor."),
        ("UC11", "Resolusi & Closing Tiket (Root Cause & Tindakan)", "IT Support Engineer", "Gangguan infrastruktur telah berhasil diperbaiki dan diverifikasi normal.", "Tiket berstatus 'RESOLVED' / 'CLOSED', durasi actual MTTR dikunci permanen.", "Engineer mengisi formulir penyelesaian (Root Cause Analysis, Action Taken, Preventive Action) -> Submit resolusi -> Status menjadi RESOLVED -> Verifikasi akhir & closing."),
        ("UC12", "Kelola ITIL Knowledge Base & Runbook Prosedur", "IT Support Engineer", "Insiden telah tuntas diselesaikan dengan solusi teknis teruji.", "Solusi troubleshooting terdokumentasi dalam repositori Runbook ITIL untuk referensi insiden mendatang.", "Centang opsi 'Ajukan ke Knowledge Base' pada form penyelesaian -> Input symptom gejala, CLI commands, verification steps -> Artikel tersimpan ke katalog knowledge base.")
    ]

    p_t2 = doc.add_paragraph()
    p_t2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_t2 = p_t2.add_run("Tabel 3.2 Matriks Skenario Use Case Helpdesk Ticketing GTT")
    r_t2.bold = True
    r_t2.font.name = 'Times New Roman'
    r_t2.font.size = Pt(11)

    t2 = doc.add_table(rows=len(uc_scenarios)+1, cols=4)
    t2.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t2)

    headers2 = ["Kode & Nama Use Case", "Aktor", "Kondisi Awal (Pre-Condition)", "Alur Utama & Kondisi Akhir (Post-Condition)"]
    for j, h in enumerate(headers2):
        cell = t2.cell(0, j)
        cell.text = h
        set_cell_background(cell, "1E293B")
        set_cell_margins(cell, 120, 120, 150, 150)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for run in p.runs:
            run.font.name = 'Times New Roman'
            run.font.size = Pt(10)
            run.font.color.rgb = RGBColor(255, 255, 255)
            run.bold = True

    for i, item in enumerate(uc_scenarios):
        uc_code, uc_name, actors_str, pre_cond, post_cond, flow_str = item
        row_cells = [
            f"{uc_code}\n{uc_name}",
            actors_str,
            pre_cond,
            f"Alur: {flow_str}\n\nPost: {post_cond}"
        ]
        for j, val in enumerate(row_cells):
            cell = t2.cell(i+1, j)
            cell.text = val
            set_cell_background(cell, "FFFFFF" if i % 2 == 0 else "F8FAFC")
            set_cell_margins(cell, 80, 80, 120, 120)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            for run in p.runs:
                run.font.name = 'Times New Roman'
                run.font.size = Pt(9)

    add_h4("d. Normalisasi Basis Data")
    add_para(
        "Normalisasi basis data adalah proses penyusunan tabel-tabel data untuk mencegah redundansi (kemubaziran data), menghilangkan risiko anomali data (anomali penyisipan, pengubahan, dan penghapusan), serta menjamin integritas referensial. Proses normalisasi dilakukan secara berjenjang dari Bentuk Tidak Normal (UNF), Bentuk Normal Pertama (1NF), Bentuk Normal Kedua (2NF), hingga Bentuk Normal Ketiga (3NF)."
    )
    add_img("docs/diagram_normalisasi.png", "Gambar 3.9 Tahapan Normalisasi Basis Data Helpdesk GTT", 6.0)

    add_para("Tahapan normalisasi dijelaskan secara terperinci sebagai berikut:")
    add_bullet(
        "Bentuk Tidak Normal (UNF) merupakan representasi rekaman mentah tiket yang dihimpun dari dokumen formulir keluhan dan file spreadsheet lama. Pada bentuk ini, satu baris rekaman tiket memuat atribut bernilai ganda (multivalued) dan perulangan kelompok data (repeating groups) seperti pencatatan histori milestone perbaikan yang berulang-ulang, daftar log SLA hold, serta multi-file attachment. Struktur atribut pada bentuk UNF didefinisikan sebagai berikut:",
        "1. Unnormalized Form (UNF): "
    )
    add_formula([
        "UNF = {ticketNumber, customerName, customerCode, industry, contractTier, contractSla, picName, picDept, picPhone, picEmail, categoryCode, categoryName, severity, channel, title, description, status, trackingToken, createdByName, roleTitle, assignedToName, shift, responseDeadline, resolDeadline, principalVendor, principalCaseId, rootCause, actionTaken, resolutionNotes, recommendation, [stepName, milestoneStatus, actorName, notes, proofFile, timestamp], [holdReasonType, holdDetail, pausedAt, resumedAt, durationSec], [attachmentName, filePath, size]}"
    ], left_indent=0.4)
    add_bullet(
        "Syarat 1NF adalah setiap atribut harus bernilai tunggal (atomik), tidak boleh terdapat repeating group, dan telah ditentukan Primary Key (PK). Untuk mengatasi repeating group pada milestone dan SLA hold, baris didekomposisi dengan membentuk Primary Key komposit sementara: (ticketNumber, milestoneId, holdId). Meskipun telah atomik, pada 1NF timbul masalah redundansi parah: data profil pelanggan dan teknisi harus diulang berkali-kali pada setiap baris riwayat aktivitas teknisi.",
        "2. First Normal Form (1NF): "
    )
    add_bullet(
        "Syarat 2NF adalah tabel telah berada dalam bentuk 1NF dan tidak memiliki ketergantungan sebagian (Partial Functional Dependency). Artinya, seluruh atribut bukan kunci utama harus bergantung penuh pada Primary Key utuh, bukan hanya pada sebagian kunci komposit. Dilakukan dekomposisi tabel menjadi tabel Header Tiket dan tabel Detail: (a) Tabel TICKETS, (b) Tabel TICKET_MILESTONES, (c) Tabel SLA_HOLD_LOGS, dan (d) Tabel ATTACHMENTS. Ketergantungan parsial teratasi, namun masih menyisakan ketergantungan transitif (atribut bukan kunci bergantung pada atribut bukan kunci lainnya).",
        "3. Second Normal Form (2NF): "
    )
    add_bullet(
        "Syarat 3NF adalah tabel telah memenuhi syarat 2NF dan tidak mengandung ketergantungan transitif (Transitive Dependency). Pada tabel TICKETS, atribut customerName, picDept, dan roleTitle bergantung pada customerId dan userId, bukan langsung bergantung pada ticketId. Dilakukan dekomposisi tabel master independen: Master ROLES, Master USERS, Master CUSTOMERS, Master CUSTOMER_PICS, Master CATEGORIES, Master PRINCIPALS, Master SLA_POLICIES, Master QUICK_PRESETS, dan Master SLA_HOLD_REASONS. Hasil akhir dekomposisi 3NF menghasilkan 15 entitas tabel bersih dengan foreign key constraints yang utuh sebagaimana terimplementasi pada Prisma ORM & MySQL.",
        "4. Third Normal Form (3NF): "
    )

    add_h4("e. Entity Relationship Diagram (ERD)")
    add_para(
        "Entity Relationship Diagram (ERD) menyajikan model data konseptual yang menggambarkan entitas-entitas bisnis, atribut data, primary key, serta relasi kardinalitas (One-to-Many / 1:N) antar entitas pada sistem Helpdesk Ticketing GTT."
    )
    add_img("docs/erd_diagram.png", "Gambar 3.10 Entity Relationship Diagram (ERD) Sistem Helpdesk GTT", 6.0)

    add_para(
        "Hubungan kardinalitas utama dalam ERD adalah:"
    )
    add_bullet("Satu Role dapat dimiliki oleh banyak User (1:N).", "Roles ke Users: ")
    add_bullet("Satu Perusahaan Pelanggan memiliki satu atau banyak Person In Charge (1:N).", "Customers ke CustomerPics: ")
    add_bullet("Satu Customer dapat memiliki banyak laporan Tiket (1:N).", "Customers ke Tickets: ")
    add_bullet("Satu Kategori dapat diterapkan pada banyak Tiket gangguan (1:N).", "Categories ke Tickets: ")
    add_bullet("Satu User Admin/Dispatcher dapat membuat banyak Tiket (1:N).", "Users ke Tickets (CreatedBy): ")
    add_bullet("Satu User Engineer dapat ditugaskan untuk menangani banyak Tiket (1:N).", "Users ke Tickets (AssignedTo): ")
    add_bullet("Satu Tiket dapat memiliki banyak riwayat Milestone penanganan (1:N).", "Tickets ke TicketMilestones: ")
    add_bullet("Satu Tiket dapat mengalami banyak kali pembekuan timer SLA (1:N).", "Tickets ke SlaHoldLogs: ")
    add_bullet("Satu Tiket dapat memiliki banyak berkas bukti lampiran (1:N).", "Tickets ke Attachments: ")

    add_h4("f. Relasi Antar Tabel (Physical Data Model / PDM)")
    add_para(
        "Physical Data Model (PDM) atau Skema Relasi Antar Tabel menguraikan spesifikasi teknis implementasi tabel basis data MySQL, tipe data kolom, panjang karakter, batasan Primary Key [PK], Foreign Key [FK], serta indeks keunikan (Unique Constraint)."
    )
    add_img("docs/relasi_tabel_diagram.png", "Gambar 3.11 Relasi Antar Tabel (Physical Data Model / PDM MySQL)", 6.0)

    add_h4("g. Sequence Diagram")
    add_para(
        "Sequence Diagram memodelkan interaksi pertukaran pesan (message passing) antara aktor antarmuka pengguna (UI Web Client), Controller Backend (API Node.js/Express), Service Logika Bisnis (SlaService, TicketService, CustomerService), dan Database layer (Prisma ORM MySQL) untuk proses operasional utama sistem:"
    )

    add_para("1. Sequence Diagram: Registrasi Pelanggan & Konfigurasi SLA")
    add_img("docs/sequence_diagram_customer_sla.png", "Gambar 3.12 Sequence Diagram Registrasi Pelanggan & Konfigurasi SLA", 5.8)
    add_para(
        "Gambar 3.12 memperlihatkan alur registrasi pelanggan dan pengikatan kebijakan SLA: Admin menginput formulir data perusahaan, memilih paket SLA Policy yang telah terdaftar, dan menambahkan kontak PIC -> WebClient mengirimkan request POST /api/customers -> CustomerController memanggil CustomerService untuk validasi data -> Menyimpan record pelanggan dan PIC ke basis data -> Mengembalikan data profil pelanggan dan binding SLA yang berhasil dikonfigurasi."
    )

    add_para("2. Sequence Diagram: Siklus Penanganan Tiket, Milestone, & SLA Pause/Resume")
    add_img("docs/sequence_diagram_penanganan_tiket.png", "Gambar 3.13 Sequence Diagram Penanganan Tiket, Milestone, & SLA Pause/Resume", 5.8)
    add_para(
        "Gambar 3.13 menguraikan alur penanganan tiket oleh IT Engineer: Engineer membuka halaman detail tiket -> Sistem memuat data tiket dan riwayat milestone -> Engineer menekan 'Mulai Penanganan' (status berubah menjadi IN_PROGRESS dan respondedAt dicatat) -> Engineer memperbarui milestone berkala disertai unggah bukti -> Apabila terjadi kendala pihak ketiga atau penantian konfirmasi pelanggan, Engineer menekan 'Pause SLA' untuk membekukan timer SLA -> Saat kendala teratasi, Engineer menekan 'Resume SLA' -> Terakhir, Engineer mengisi formulir RCA dan solusi permanen (status RESOLVED, SLA Achieved, serta trigger notifikasi email otomatis ke pelanggan)."
    )

    add_para("3. Sequence Diagram: Monitoring Tiket via Token Magic Link Anti-IDOR")
    add_img("docs/sequence_diagram_monitoring_customer.png", "Gambar 3.14 Sequence Diagram Monitoring Tiket via Token Magic Link Anti-IDOR", 5.8)
    add_para(
        "Gambar 3.14 menggambarkan mekanisme pelacakan mandiri (Self-Service Customer Tracking): Narahubung klien mengakses tautan unik berbasis token acak kriptografis 128-bit anti-IDOR (/track/:token) -> PublicApiController memverifikasi token dan mengambil data riwayat milestone -> Sistem mengembalikan payload data publik yang disanitasi -> Antarmuka menampilkan linimasa tahapan diagnostik dan penghitung waktu mundur SLA secara real-time tanpa memerlukan kredensial login."
    )

    add_h4("h. Class Diagram Arsitektur Perangkat Lunak")
    add_para(
        "Class Diagram memodelkan struktur logika berorientasi objek dalam sistem Helpdesk Ticketing, yang disusun berdasarkan pola arsitektur berlapis (3-Tier Layered Architecture): Controller Layer (AuthController, CustomerController, TicketController, PublicTrackController, KnowledgeBaseController, MailController), Service Layer (AuthService, CustomerService, TicketService, SlaService, KnowledgeBaseService, MailService), dan Entity Layer (User, Customer, CustomerPic, Ticket, TicketMilestone, SlaPolicy, KnowledgeBase, AuditLog)."
    )
    add_img("docs/class_diagram.png", "Gambar 3.15 Class Diagram Arsitektur Perangkat Lunak 3-Tier Helpdesk GTT", 6.0)

    # 3.2.3 Perancangan Perangkat Lunak: Flowchart
    add_h3("3.2.3 Perancangan Perangkat Lunak: Flowchart Sistem Usulan")
    add_para(
        "Perancangan perangkat lunak direpresentasikan menggunakan Flowchart sistem untuk menggambarkan kontrol percabangan logika autentikasi RBAC, penanganan tiket, perhitungan SLA, dan siklus resolusi program secara prosedural."
    )
    add_img("docs/flowchart_sistem_usulan.png", "Gambar 3.17 Flowchart Perancangan Perangkat Lunak Helpdesk GTT", 6.0)

    add_para(
        "Penjelasan aliran logika pada Flowchart Gambar 3.17 meliputi:"
    )
    add_bullet("Sistem memverifikasi email dan password yang dimasukkan. Jika tidak valid, pengguna dikembalikan ke halaman login. Jika valid, sistem memeriksa peran (Role: ADMIN atau ENGINEER) dan mengarahkan pengguna ke layout dashboard yang diizinkan.", "1. Logika Autentikasi & RBAC: ")
    add_bullet("Pada pembuatan tiket, SLA Engine secara otomatis mencari parameter tier kontrak (Platinum 24x7, Gold 8x5, Silver, Gov) dan severity (P1 Critical, P2 Major, P3 Medium, P4 Low) untuk menghitung deadline respon dan resolusi.", "2. Otomasi SLA Engine: ")
    add_bullet("Jika teknisi mengaktifkan SLA Hold (Part Indent, Vendor Dependency, Pending Customer), sistem menghentikan penghitungan waktu berjalan. Saat kondisi kembali normal, timer di-resume dan selisih durasi freeze ditambahkan ke batas toleransi resolusi.", "3. Logika SLA Freeze & Resume: ")
    add_bullet("Setelah teknisi mengisi form penyelesaian (Root Cause & Action Taken), sistem mengubah status menjadi RESOLVED, mencatat resolvedAt, dan mengirimkan notifikasi rating kepuasan kepada customer.", "4. Logika Resolusi & Closing: ")

    # ================= 3.3 ANALISA & PEMBAHASAN =================
    add_h2("3.3 Analisa & Pembahasan")
    add_para(
        "Bagian ini membahas implementasi teknis algoritma inti yang dibangun, rancangan tata letak antarmuka (wireframe mockup), implementasi nyata antarmuka sistem berbasis web React.js/Tailwind CSS, panduan operasional penggunaan program (manual program) untuk berbagai peran, serta hasil uji coba perangkat lunak menggunakan metode Black Box Testing."
    )

    add_h3("3.3.1 Pembahasan Algoritma")
    add_para(
        "Sistem Helpdesk Ticketing PT Global Transformasi Teknologi memiliki 4 (empat) algoritma matematis dan logika utama:"
    )

    add_bullet(
        "Deadline SLA dihitung sejak tiket dibuat (createdAt) ditambah alokasi jam kerja sesuai severity matriks dan operating hours pelanggan. Untuk pemantauan real-time setiap detik pada browser, algoritma menghitung sisa waktu secara dinamis dengan formula matematis berikut:",
        "1. Algoritma Kalkulasi SLA Countdown Real-Time: "
    )
    add_formula([
        "RemainingTime = Deadline - CurrentTime - TotalPausedDurationSec"
    ], left_indent=0.5)
    add_para(
        "Jika CurrentTime > (Deadline + TotalPausedDurationSec), maka kondisi isSlaBreached = TRUE. Sistem menampilkan indikator visual dinamis berdasarkan persentase sisa waktu: Hijau (> 50% sisa waktu), Amber/Kuning (< 25% sisa waktu - Near Breach Alert), dan Merah (Breached).",
        indent=False
    )

    add_bullet(
        "Ketika terjadi kendala di luar kendali teknisi (suku cadang indent, menunggu tanggapan customer, atau ketergantungan pihak ketiga), sistem menerapkan mekanisme pembekuan waktu (freeze offset). Saat status 'PAUSED' diaktifkan oleh engineer, sistem mencatat waktu mulai pembekuan:",
        "2. Algoritma SLA Hold / Freeze Offset: "
    )
    add_formula([
        "pausedAt = NOW()"
    ], left_indent=0.5)
    add_para(
        "Selanjutnya, ketika kendala telah selesai dan tombol 'Resume' ditekan, sistem mengakumulasi total durasi jeda pembekuan:",
        indent=False
    )
    add_formula([
        "CurrentHoldDuration = NOW() - pausedAt",
        "TotalPausedDurationSec = TotalPausedDurationSec + CurrentHoldDuration"
    ], left_indent=0.5)
    add_para(
        "Nilai total durasi pembekuan ini secara adil menggeser batas toleransi penyelesaian teknisi tanpa melanggar komitmen bisnis maupun merugikan penilaian performa teknisi.",
        indent=False
    )

    add_bullet(
        "Format nomor tiket diatur secara standar untuk memudahkan pengarsipan dan audit: 'TICK-YYYYMMDD-XXXX'. Algoritma memeriksa nilai urutan terbesar pada tanggal berjalan di tabel basis data (misal: TICK-20261010-0042). Sistem mengambil nomor urut terakhir (42), melakukan operasi increment (+1), dan memformatnya dengan padding 4 digit menjadi 'TICK-20261010-0043' dalam satu transaksi terisolasi (atomic database transaction).",
        "3. Algoritma Auto-generate Nomor Tiket: "
    )

    add_bullet(
        "Untuk mencegah celah keamanan Insecure Direct Object References (IDOR) pada tautan pelacakan tiket publik tanpa login bagi pelanggan, sistem tidak mengekspos ID numerik database (seperti ?id=145). Sistem membangkitkan UUID v4 kriptografis 128-bit yang disimpan pada kolom trackingToken (contoh: '7f9b8c2d-1a4e-4f3b-8e2a-9c7d1e3f5a8b'). Akses publik hanya diizinkan melalui verifikasi token acak ini.",
        "4. Algoritma Tokenized Security Anti-IDOR: "
    )

    add_h3("3.3.2 Rancangan Layar")
    add_para(
        "Rancangan layar antarmuka sistem GTT Helpdesk v1.0 dikembangkan mengacu pada prinsip User-Centered Design (UCD) dan standar ergonomi antarmuka web modern enterprise. Tata letak (layout) mengadopsi pola Left-Sidebar Navigation yang terisolasi secara dinamis berdasarkan peran pengguna (Role-Based Access Control / RBAC), dipadukan dengan Top Header Bar dan Fluid Responsive Content Area. Struktur antarmuka ini dirancang untuk meminimalkan beban kognitif staf helpdesk dalam merespons gangguan berkecepatan tinggi di bawah target Service Level Agreement (SLA)."
    )
    add_para(
        "Rancangan elemen visual utama sistem terbagi ke dalam beberapa zona fungsional:",
        indent=False
    )
    add_bullet(
        "Menyediakan navigasi menu kontekstual sesuai hak akses pengguna. Untuk peran Admin / CPIG, sidebar memuat akses menyeluruh: Dashboard Operasional, Antrean Tiket Global, Registrasi Tiket, Knowledge Base SOP, Audit Trail, Laporan Eksekutif, Manajemen Pengguna, Manajemen Pelanggan, dan Konfigurasi SLA. Sementara untuk peran IT Support Engineer, sistem membatasi sidebar hanya pada menu operasional tugasnya (Tiket Saya, Pustaka SOP, dan Profil Akun) guna menjamin fokus penanganan.",
        "1. Dynamic Left-Sidebar Navigation: "
    )
    add_bullet(
        "Menampilkan ringkasan metrik waktu nyata (Key Performance Indicators) dalam bentuk Information Cards, status konektivitas node operasional (Node JKT-01A Operational), notifikasi darurat, serta informasi profil staf aktif.",
        "2. Header & Utility Bar: "
    )
    add_bullet(
        "Area kerja utama yang dirancang modular menggunakan Data Table dengan multi-filter terpadu, modal dialog berbasis formulir reaktif, integrasi rekomendasi Knowledge Base otomatis, visualisasi grafik analitik, serta panel countdown SLA per detik.",
        "3. Modular Content & Action Workspace: "
    )
    add_bullet(
        "Antarmuka khusus eksternal berbasis web responsif yang dapat diakses oleh narahubung mitra (PIC) tanpa login akun, dilindungi token verifikasi acak 128-bit anti-IDOR untuk memantau linimasa progres penanganan secara mandiri dan transparan.",
        "4. Customer Self-Service Tracking Portal: "
    )

    add_h3("3.3.3 Implementasi dan Penjelasan Rancangan Layar")
    add_para(
        "Implementasi antarmuka sistem Helpdesk Ticketing PT Global Transformasi Teknologi dibangun menggunakan Single Page Application (SPA) berbasis Vue.js 3 dan Tailwind CSS yang telah terhubung penuh dengan backend RESTful API serta basis data MySQL. Pada lingkungan pengembangan (development mode), sistem juga menyediakan panel utilitas pengujian cepat peran. Berikut merupakan dokumentasi visual dari implementasi 13 antarmuka operasional nyata sistem:"
    )

    # 13 Screenshots antarmuka nyata dari docs/WEB VIEW
    ui_screens = [
        ("docs/WEB VIEW/Login.png", 
         "Gambar 3.17 Implementasi Antarmuka Halaman Login Pengguna & Portal RBAC", 
         "Halaman login merupakan gerbang autentikasi utama sistem GTT Helpdesk v1.0. Layar ini menyediakan formulir login aman dengan validasi input email dinas staf dan kata sandi, indikator status operasional server (Node JKT-01A Operational), tautan bantuan reset sandi, serta panel 'Akses Demo Cepat (1-Click Login)' berbasis Role-Based Access Control (RBAC). Fitur demo cepat ini memfasilitasi pengujian pembatasan peran langsung antara akun Administrator / CPIG (Rina Anggraini) dan personel IT Support Engineer (Budi Santoso, Dwi Prasetyo, Rizky Pratama, Andi Wijaya)."),
        
        ("docs/WEB VIEW/Dashboard Admin.png", 
         "Gambar 3.18 Implementasi Antarmuka Dashboard Operasional Admin & SLA Monitor", 
         "Dashboard operasional eksekutif yang diakses oleh peran Admin / CPIG (Rina Anggraini). Halaman ini menyajikan 6 kartu metrik bulanan utama (total 277 tiket, 13 tiket baru, 13 dalam penanganan, 5 ditangguhkan/hold, 246 tiket selesai, dan kepatuhan SLA 99%), grafik garis tren volume insiden mingguan, diagram donat proporsi keparahan insiden (P1: 42, P2: 44, P3: 88, P4: 103), panel 'SLA Watch' untuk mendeteksi tiket yang mendekati batas breach, serta indikator gauge pencapaian SLA 99% Within SLA."),
        
        ("docs/WEB VIEW/Pages Ticket Admin.png", 
         "Gambar 3.19 Implementasi Antarmuka Manajemen Antrean Tiket Global (Admin View)", 
         "Layar pusat pengelolaan seluruh tiket gangguan operasional bagi Admin/CPIG. Dilengkapi tab navigasi filter status terpadu (Semua Tiket: 277, Assigned: 11, In Progress: 13, Pending: 1, Near Breach: 3, Resolved: 246), kartu beban antrean aktif (Active Queue Load 115, Menunggu Vendor 96, Rata-rata MTTR 3 jam 25 menit), filter cepat multi-parameter (perusahaan klien, keparahan, teknisi, dan sumber saluran WhatsApp/Email), serta tabel data komprehensif untuk delegasi penugasan tiket (dispatch) ke teknisi yang bertugas."),
        
        ("docs/WEB VIEW/Pages Create ticket.png", 
         "Gambar 3.20 Implementasi Antarmuka Pembuatan Tiket Baru (Create Ticket Form)", 
         "Formulir registrasi insiden baru yang digunakan staf Admin/CPIG saat menerima laporan keluhan dari klien. Formulir mencakup pemilihan entitas mitra korporat (contoh: PT Astra dengan PKS Gold 8x5), kontak PIC (Bpk. Bambang Sutrisno), saluran pelaporan (WhatsApp Hotline), kategori infrastruktur (Server & Infra), identifikasi kluster server terdampak (PROD-CL01), target SLA terhitung otomatis (1 jam First Touch, 8 jam Resolusi), serta integrasi rekomendasi artikel Knowledge Base relevan secara cerdas (tingkat kemiripan 92% dan 78%)."),
        
        ("docs/WEB VIEW/Sub pages - detail ticket.png", 
         "Gambar 3.21 Implementasi Antarmuka Detail Penanganan Tiket & Timeline Diagnostik", 
         "Layar kerja teknis penanganan insiden TICK-20261001-0002 ('Koneksi Jaringan Lambat / High Packet Loss'). Menampilkan badge status penanganan, penghitung waktu mundur resolusi SLA secara real-time (tersisa 00:38:58 HRS dengan peringatan Near Breach 76% waktu terpakai), riwayat pencatatan langkah diagnostik perbaikan (Diagnostic & Troubleshooting Timeline), tombol penambahan tahapan teknis (+ Add Diagnostic Step), kontrol pembekuan waktu (Pause SLA), serta opsi eskalasi vendor OEM principal (Cisco TAC)."),
        
        ("docs/WEB VIEW/Pages Ticket Engginer.png", 
         "Gambar 3.22 Implementasi Antarmuka Antrean Tugas Teknisi (Engineer View)", 
         "Antarmuka operasional khusus bagi peran IT Support Engineer (akun Budi Santoso). Berdasarkan pembatasan RBAC, sidebar navigasi hanya menampilkan menu yang relevan (Tiket Saya, Knowledge Base SOP, dan Profil Pengguna). Halaman ini mengisolasi daftar antrean sehingga teknisi hanya dapat melihat 46 tiket yang didelegasikan kepadanya, dilengkapi status pengerjaan, indikator countdown SLA, tingkat keparahan insiden, serta riwayat interaksi penanganan."),
        
        ("docs/WEB VIEW/Tracking ticket pelanggan.png", 
         "Gambar 3.23 Implementasi Antarmuka Portal Pelacakan Tiket Mandiri Pelanggan (Customer Self-Service Tracking)", 
         "Halaman publik mandiri ramah pengguna yang dapat diakses oleh mitra korporat (seperti Bpk. Bambang Sutrisno dari PT Astra) tanpa memerlukan proses login akun, dilindungi oleh token keamanan anti-IDOR dan enkripsi 256-bit. Menyajikan alur pelacakan langsung (Live Tracking) dari tahapan laporan masuk via WhatsApp, penugasan triage, inspeksi fisik OTDR, eskalasi Cisco TAC, rincian analisis akar masalah (root cause BGP flapping), estimasi waktu pemulihan SLA, serta kontak darurat helpdesk 24x7."),
        
        ("docs/WEB VIEW/Pages Konfigurasi SLA.png", 
         "Gambar 3.24 Implementasi Antarmuka Konfigurasi Master Kebijakan SLA Policy", 
         "Panel konfigurasi master kebijakan SLA yang dikelola oleh Administrator. Menampilkan 4 matriks kebijakan aktif: Platinum 24x7 Mission Critical, Enterprise 8x5 Gold Standard, Government 8x5 Tier-1 Dedicated, dan Standard Silver Managed Care. Admin dapat mengatur batas durasi First Touch dan Target Resolusi untuk tiap tingkat keparahan (P1 Critical, P2 Major, P3 Minor, P4 Low) serta toleransi jam operasional kerja secara fleksibel."),
        
        ("docs/WEB VIEW/Pages Management Customer.png", 
         "Gambar 3.25 Implementasi Antarmuka Manajemen Pelanggan Korporat & Kuota PKS", 
         "Direktori akun korporat enterprise (Enterprise Accounts Directory) yang mencatat 16 mitra bisnis (15 kontrak aktif dengan rata-rata kepatuhan SLA 99.3%). Menampilkan kuota tiket terpakai (870 dari 2.780 tiket), detail kontak PIC, tier SLA, dan peringatan dini otomatis ketika kuota tiket hampir habis (seperti peringatan kuota sisa 5 dari 50 tiket / 10% pada mitra PT PJB)."),
        
        ("docs/WEB VIEW/Pages management teknisi & staff.png", 
         "Gambar 3.26 Implementasi Antarmuka Manajemen Pengguna & Hak Akses Staf (RBAC)", 
         "Layar tata kelola akun personel helpdesk berbasis Role-Based Access Control (RBAC). Menampilkan daftar 9 staf terdaftar yang terbagi atas 3 akun Admin/CPIG (Ahmad Fauzi, Rina Anggraini, Ir. Hendra Gunawan) dan 6 akun IT Support Engineer (Budi Santoso, Dwi Prasetyo, Rizky Pratama, Hendra Kusuma, Siti Nurhaliza, Andi Wijaya), dilengkapi status keaktifan akun, spesialisasi teknis, dan manajemen kredensial."),
        
        ("docs/WEB VIEW/Pages Knowledge base.png", 
         "Gambar 3.27 Implementasi Antarmuka ITIL Knowledge Base & Runbook Repositori", 
         "Repositori artikel pemecahan masalah dan Standard Operating Procedure (SOP) dengan tingkat guna ulang insiden (reusability rate) mencapai 99%. Menyediakan pencarian cepat solusi berdasarkan kategori teknologi (VMware, SAN/Storage, Network, Backup, Database) serta memuat dokumen runbook teknis seperti failover HPE 3PAR dan penanganan flapping port Brocade FC."),
        
        ("docs/WEB VIEW/Pages Laporan.png", 
         "Gambar 3.28 Implementasi Antarmuka Laporan Eksekutif & Analitik SLA Helpdesk", 
         "Modul pelaporan eksekutif (Executive SLA Intelligence & Reporting) bernomor dokumen resmi REPORT-SLA-2026-10. Menyajikan metrik Mean Time to Resolve (MTTR 3 jam 31 menit), SLA Compliance Rate (99.3%), grafik perbandingan resolusi bulanan, matriks kepatuhan SLA per mitra klien, breakdown insiden P1-P4, serta roster analisis beban kerja teknisi dengan dukungan ekspor dokumen berkala."),
        
        ("docs/WEB VIEW/Pages Profile Pengguna.png", 
         "Gambar 3.29 Implementasi Antarmuka Profil Pengguna & Preferensi Keamanan Akun", 
         "Halaman pengaturan profil staf operasional (akun Rina Anggraini, peran ADMIN / CPIG, ID: USER-002). Memungkinkan staf memperbarui biodata, nomor kontak WhatsApp darurat untuk integrasi eskalasi insiden, serta fitur pembaharuan kata sandi mandiri guna menjaga standar keamanan akun.")
    ]

    for img_path, cap, desc in ui_screens:
        add_h4(cap.split(":")[0] if ":" in cap else cap)
        add_img(img_path, cap, 5.8)
        add_para(desc)

    add_h3("3.3.4 Penggunaan Program (Manual Program)")
    add_para(
        "Manual program memberikan panduan operasional langkah demi langkah bagi masing-masing kelompok pengguna sistem Helpdesk Ticketing PT Global Transformasi Teknologi:"
    )

    add_h4("A. Panduan Administrator / CPIG (Service Delivery Lead)")
    add_bullet("Membuka portal login, memasukkan email dinas staf dan kata sandi admin (atau menggunakan fitur Quick RBAC Demo Login akun Rina Anggraini pada mode pengujian), lalu menekan tombol 'Masuk ke Sistem Helpdesk'.", "1. Autentikasi Pengguna: ")
    add_bullet("Meninjau ringkasan metrik tiket aktif, memantau grafik tren insiden mingguan, dan mengawasi panel 'SLA Watch' untuk tiket yang berpotensi breach pada Dashboard.", "2. Monitoring Dashboard Operasional: ")
    add_bullet("Mengelola parameter sistem pada menu konfigurasi: mengatur batas Response/Resolution Time pada Master Kebijakan SLA, memperbarui profil mitra dan kuota kontrak pada Manajemen Customer, serta mengelola akun staf teknisi pada Manajemen Pengguna.", "3. Tata Kelola Master Data: ")
    add_bullet("Ketika menerima laporan keluhan klien (misal dari Bpk. Bambang Sutrisno / PT Astra via WhatsApp Hotline), Admin membuka menu '+ Buat Tiket', memilih entitas customer, kategori gangguan (Server & Infra), kluster (PROD-CL01), dan memanfaatkan saran solusi Knowledge Base jika tersedia.", "4. Registrasi Tiket Baru: ")
    add_bullet("Membuka menu Antrean Tiket Global, memfilter tiket berstatus OPEN, lalu mendelegasikan penugasan tiket kepada IT Support Engineer yang sedang tersedia (Assignee Dispatch).", "5. Distribusi Penugasan Tiket: ")
    add_bullet("Membuka menu Laporan & Analitik SLA untuk mengevaluasi Mean Time to Resolve (MTTR), tingkat kepatuhan SLA per mitra bisnis, dan mencetak dokumen laporan resmi (REPORT-SLA-2026-10).", "6. Evaluasi Laporan & Kepatuhan SLA: ")

    add_h4("B. Panduan IT Support Engineer (Technical Specialist)")
    add_bullet("Login ke dalam sistem menggunakan kredensial akun teknisi (misal akun Budi Santoso). Sistem secara otomatis mengisolasi antarmuka kerja teknisi sesuai aturan RBAC.", "1. Autentikasi & Isolasi Peran: ")
    add_bullet("Membuka menu 'Tiket Saya' untuk melihat daftar tugas yang didelegasikan kepadanya (46 tiket aktif), menyortir berdasarkan tingkat keparahan (P1-P4) dan sisa waktu SLA.", "2. Penerimaan Antrean Tugas: ")
    add_bullet("Membuka detail tiket penanganan (misal TICK-20261001-0002), membaca deskripsi insiden, lalu mencatat tahapan investigasi secara kronologis menggunakan tombol '+ Add Diagnostic Step'.", "3. Eksekusi Diagnostik & Troubleshooting: ")
    add_bullet("Membuka menu 'Knowledge Base (SOP)' untuk mencari panduan pemecahan masalah berdasarkan kategori teknologi (misal runbook HPE 3PAR atau Brocade FC).", "4. Pemanfaatan Knowledge Base: ")
    add_bullet("Jika penanganan terkendala suku cadang inden atau konfirmasi pihak ketiga, teknisi mengaktifkan tombol 'Pause SLA' untuk membekukan perhitungan waktu. Jika diperlukan bantuan principal, teknisi menginput nomor eskalasi vendor (misal Cisco TAC #CSCO-99214).", "5. Pembekuan SLA Hold & Eskalasi Vendor: ")
    add_bullet("Setelah gangguan berhasil dinormalisasi dan terverifikasi, teknisi mengisi formulir analisis akar masalah (Root Cause), tindakan perbaikan, lalu menekan tombol resolusi tiket.", "6. Penyelesaian Insiden & Closing: ")

    add_h4("C. Panduan Mitra Pelanggan Korporat (Customer Self-Service Tracking)")
    add_bullet("Narahubung mitra membuka tautan URL pelacakan yang dikirimkan secara otomatis oleh helpdesk (format: /track/:token). Tautan diamankan menggunakan token acak 128-bit anti-IDOR sehingga dapat diakses tanpa login akun.", "1. Akses Tautan Mandiri: ")
    add_bullet("Pelanggan dapat melihat linimasa penanganan insiden secara langsung (Live Update) dari mulai tahap laporan diterima, alokasi teknisi, inspeksi lapangan, hingga eskalasi principal.", "2. Pemantauan Real-Time (Live Tracking): ")
    add_bullet("Pelanggan dapat melihat rincian target waktu pemulihan SLA, akar masalah teknis yang ditemukan, serta menghubungi saluran darurat helpdesk 24x7 jika membutuhkan informasi tambahan.", "3. Transparansi Layanan: ")

    add_h3("3.3.5 Uji Coba Program dengan Contoh Data")
    add_para(
        "Uji coba sistem Helpdesk Ticketing PT Global Transformasi Teknologi dilakukan menggunakan metode Black Box Testing. Pengujian ini berfokus pada validasi fungsionalitas antarmuka, ketepatan logika komputasi SLA, keandalan mekanisme isolasi hak akses (RBAC), serta integritas alur operasional tanpa menganalisis struktur internal kode program. Skenario uji coba menggunakan contoh data nyata yang tertera pada implementasi sistem:"
    )

    # Black Box Testing Table
    test_cases = [
        ("TC-01", "Autentikasi Login Valid", "Input email staf terdaftar 'budi.eng@glotratech.com' dan sandi yang benar pada form login.", "Sistem berhasil memverifikasi kredensial dan mengarahkan teknisi ke halaman Tiket Saya.", "Valid / Berhasil"),
        ("TC-02", "Validasi Kredensial Salah", "Input email staf terdaftar dengan kata sandi yang salah.", "Sistem menolak otentikasi dan menampilkan notifikasi kesalahan 'Invalid credentials'.", "Valid / Berhasil"),
        ("TC-03", "Akses Cepat Demo RBAC", "Klik tombol profil demo (akun Rina Anggraini - ADMIN/CPIG) pada panel 1-Click Login.", "Sistem otomatis membuat sesi login Admin dan mengarahkan langsung ke Dashboard Operasional.", "Valid / Berhasil"),
        ("TC-04", "Registrasi Tiket Baru", "Admin menginput form tiket: Customer PT Astra, PIC Bpk. Bambang Sutrisno, Kategori Server & Infra, Kluster PROD-CL01.", "Tiket tersimpan di basis data dengan nomor TICK-20261001-XXXX, status OPEN, dan batas SLA 1 jam First Touch / 8 jam Resolusi terhitung otomatis.", "Valid / Berhasil"),
        ("TC-05", "Peringatan Kuota Tiket PKS", "Admin memilih pelanggan dengan sisa kuota kritis pada formulir tiket (contoh: PT PJB sisa 5 dari 50 tiket / 10%).", "Sistem menampilkan pesan peringatan visual bahwa kuota tiket kontrak hampir habis.", "Valid / Berhasil"),
        ("TC-06", "Isolasi Menu Berbasis RBAC", "Login menggunakan akun IT Support Engineer (Budi Santoso).", "Menu sidebar terisolasi hanya menampilkan 3 menu (Tiket Saya, Knowledge Base SOP, Profil Akun), menu konfigurasi admin tersembunyi.", "Valid / Berhasil"),
        ("TC-07", "Isolasi Antrean Tugas Teknisi", "Teknisi Budi Santoso membuka menu 'Tiket Saya'.", "Sistem hanya menampilkan 46 tiket yang didelegasikan kepada Budi Santoso, data tiket teknisi lain tidak dapat diakses.", "Valid / Berhasil"),
        ("TC-08", "Pencatatan Tahap Diagnostik", "Teknisi menekan tombol '+ Add Diagnostic Step' pada tiket TICK-20261001-0002 dan memasukkan catatan teknis.", "Langkah perbaikan tersimpan dan langsung tampil secara kronologis pada Diagnostic Timeline.", "Valid / Berhasil"),
        ("TC-09", "Pembekuan Waktu (Pause SLA)", "Teknisi menekan tombol 'Pause SLA' saat menunggu kedatangan kabel optik pengganti.", "Status tiket berubah menjadi PAUSED/HOLD, timer countdown resolusi berhenti (freeze), dan durasi jeda dicatat.", "Valid / Berhasil"),
        ("TC-10", "Pencatatan Eskalasi Principal", "Teknisi mencatat eskalasi vendor OEM dengan nomor Case ID Cisco TAC #CSCO-99214.", "Sistem menyimpan data eskalasi vendor dan menampilkan indikator eskalasi pada detail tiket.", "Valid / Berhasil"),
        ("TC-11", "Pelacakan Mandiri Anti-IDOR", "Mitra pelanggan mengakses URL /track/:token dengan token acak 128-bit yang valid.", "Halaman live tracking tiket menampilkan status penanganan dan estimasi pemulihan tanpa meminta login pengguna.", "Valid / Berhasil"),
        ("TC-12", "Validasi Token Tidak Valid", "Akses URL /track/token-acak-salah dengan parameter token yang tidak terdaftar.", "Sistem menolak akses dan menampilkan pesan bahwa data tiket tidak ditemukan atau token tidak sah.", "Valid / Berhasil"),
        ("TC-13", "Penyelesaian Insiden & SLA Stop", "Teknisi mengisi form analisis akar masalah (BGP flapping) dan menekan 'Resolve Ticket'.", "Status tiket berubah menjadi RESOLVED, perhitungan durasi SLA dihentikan, dan metrik MTTR diperbarui.", "Valid / Berhasil")
    ]

    p_t3 = doc.add_paragraph()
    p_t3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_t3 = p_t3.add_run("Tabel 3.3 Hasil Pengujian Sistem Menggunakan Black Box Testing")
    r_t3.bold = True
    r_t3.font.name = 'Times New Roman'
    r_t3.font.size = Pt(11)

    t3 = doc.add_table(rows=len(test_cases)+1, cols=5)
    t3.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t3)

    headers3 = ["Kode Uji", "Fitur yang Diuji", "Skenario Pengujian & Data Input", "Hasil yang Diharapkan", "Kesimpulan"]
    for j, h in enumerate(headers3):
        cell = t3.cell(0, j)
        cell.text = h
        set_cell_background(cell, "1E293B")
        set_cell_margins(cell, 120, 120, 150, 150)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for run in p.runs:
            run.font.name = 'Times New Roman'
            run.font.size = Pt(10)
            run.font.color.rgb = RGBColor(255, 255, 255)
            run.bold = True

    for i, item in enumerate(test_cases):
        code, feat, scen, exp, res = item
        row_cells = [code, feat, scen, exp, res]
        for j, val in enumerate(row_cells):
            cell = t3.cell(i+1, j)
            cell.text = val
            set_cell_background(cell, "FFFFFF" if i % 2 == 0 else "F8FAFC")
            set_cell_margins(cell, 80, 80, 120, 120)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if j in (0, 4) else WD_ALIGN_PARAGRAPH.LEFT
            for run in p.runs:
                run.font.name = 'Times New Roman'
                run.font.size = Pt(9)
                if j == 4:
                    run.font.color.rgb = RGBColor(22, 163, 74) # Emerald green
                    run.bold = True

    add_para(
        "Berdasarkan seluruh skenario pengujian pada Tabel 3.3 di atas, seluruh fungsi utama Sistem Helpdesk Ticketing berbasis web pada PT Global Transformasi Teknologi berjalan sesuai dengan rancangan spesifikasi dan memenuhi kriteria kelayakan operasional."
    )

    try:
        doc.save(docx_output)
        print(f"[OK] Successfully built {docx_output}")
    except PermissionError:
        alt_output = os.path.join(docs_dir, "dokumen", "BAB_3_Laporan_KP_Helpdesk_Ticketing_GTT_Updated.docx")
        doc.save(alt_output)
        print(f"[NOTE] File utama sedang dibuka di MS Word. Berhasil disimpan ke: {alt_output}")

if __name__ == "__main__":
    build_bab3_document()
