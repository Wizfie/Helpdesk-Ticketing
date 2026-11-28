"""
Generates standard Enterprise Architect XMI 2.1 (UML 2.1) Model Backup
Compatible with Sparx Systems Enterprise Architect Import:
  Publish -> Model Exchange -> Import XMI (or Package Control -> Import Package from XMI)

Contains Clean Modern Architecture Models (Helpdesk Ticketing & SLA):
1. 01. Use Case Model (17 Use Cases, 3 Actors, Associations)
2. 02. Activity Model (Alur Sistem Berjalan, Sistem Usulan, & 9 Skenario Fungsional Terkini)
3. 03. Sequence Model (9 Sequence Diagrams Fungsional Terkini)
4. 04. Class Model (Software Architecture: 3-Tier MVC Controllers, Services, Entities)
5. 05. Data Model (15 Database Relational Tables, Column Types, PK & FK Associations)
6. 06. Software Flowchart (Logika Prosedural Algoritma Sistem Usulan)
"""

import os
import uuid
import html

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
docs_dir = os.path.join(base_dir, "docs")
ea_dir = os.path.join(docs_dir, "enterprise-architect")
os.makedirs(ea_dir, exist_ok=True)

def esc(text):
    if text is None:
        return ""
    return html.escape(str(text), quote=True)

def uid(prefix="EAID"):
    return f"{prefix}_{uuid.uuid4().hex.upper()}"

def build_xmi_content():
    model_id = "EAID_MODEL_GTT_HELPDESK"
    pkg_root = "EAID_PKG_ROOT_HELPDESK"

    # =========================================================================
    # 1. USE CASE MODEL DATA
    # =========================================================================
    actors = [
        ("EAID_ACT_ADMIN", "Admin / CPIG Helpdesk (Service Delivery Lead)"),
        ("EAID_ACT_ENG", "IT Support Engineer (Technical Specialist)"),
        ("EAID_ACT_CUST", "Customer PIC / Pelapor (External Client)")
    ]

    use_cases = [
        ("EAID_UC_01", "UC-01: Login Pengguna & Autentikasi RBAC", ["EAID_ACT_ADMIN", "EAID_ACT_ENG"]),
        ("EAID_UC_02", "UC-02: Kelola Pengguna & Hak Akses (RBAC)", ["EAID_ACT_ADMIN"]),
        ("EAID_UC_03", "UC-03: Registrasi Customer & PKS Kontrak SLA", ["EAID_ACT_ADMIN"]),
        ("EAID_UC_04", "UC-04: Pembuatan Tiket Baru (Auto Penomoran GTT)", ["EAID_ACT_ADMIN"]),
        ("EAID_UC_05", "UC-05: Penanganan Tiket & Update Progres Milestone", ["EAID_ACT_ENG"]),
        ("EAID_UC_06", "UC-06: SLA Hold Freeze & Resume Timer", ["EAID_ACT_ENG"]),
        ("EAID_UC_07", "UC-07: Eskalasi Vendor Principal OEM (TAC Support)", ["EAID_ACT_ENG"]),
        ("EAID_UC_08", "UC-08: Penyelesaian Tiket (RCA & Action Taken)", ["EAID_ACT_ENG"]),
        ("EAID_UC_09", "UC-09: Monitoring Dashboard SLA & Countdown Timer", ["EAID_ACT_ADMIN", "EAID_ACT_ENG"]),
        ("EAID_UC_10", "UC-10: Konfigurasi Universal SMTP Email Gateway", ["EAID_ACT_ADMIN"]),
        ("EAID_UC_11", "UC-11: Export Laporan Eksekutif SLA & Audit Trail", ["EAID_ACT_ADMIN"]),
        ("EAID_UC_12", "UC-12: Pelacakan Publik Tiket Pelanggan (Magic Link)", ["EAID_ACT_CUST"]),
        ("EAID_UC_13", "UC-13: Verifikasi & Konfirmasi Penyelesaian Pelanggan", ["EAID_ACT_CUST"]),
        ("EAID_UC_14", "UC-14: Publikasi SOP & Upload Knowledge Base", ["EAID_ACT_ADMIN", "EAID_ACT_ENG"]),
        ("EAID_UC_15", "UC-15: Pencarian Pustaka Runbook Solusi Cepat", ["EAID_ACT_ADMIN", "EAID_ACT_ENG"]),
        ("EAID_UC_16", "UC-16: Audit Trail & Catatan Riwayat Sistem", ["EAID_ACT_ADMIN"]),
        ("EAID_UC_17", "UC-17: Profil Pengguna & Ganti Kata Sandi", ["EAID_ACT_ADMIN", "EAID_ACT_ENG"]),
    ]

    # =========================================================================
    # 2. ACTIVITY MODEL DATA
    # =========================================================================
    activities = [
        ("EAID_ACT_EXISTING", "Activity Diagram: Alur Sistem Berjalan (Existing Helpdesk Glotra)", [
            ("Start", "InitialNode"),
            ("Mengalami kendala operasional / permintaan bantuan IT", "OpaqueAction"),
            ("Menyampaikan laporan via WhatsApp / Email / Telepon", "OpaqueAction"),
            ("Helpdesk menerima laporan keluhan klien", "OpaqueAction"),
            ("Informasi keluhan lengkap?", "DecisionNode"),
            ("Meminta data teknis tambahan ke klien", "OpaqueAction"),
            ("Analisa kendala & penugasan teknisi", "OpaqueAction"),
            ("Perlu bantuan vendor OEM / pihak ketiga?", "DecisionNode"),
            ("Koordinasi manual via email/chat dengan vendor", "OpaqueAction"),
            ("Penanganan teknis kendala", "OpaqueAction"),
            ("Konfirmasi hasil perbaikan dengan pengguna", "OpaqueAction"),
            ("Kendala selesai?", "DecisionNode"),
            ("Mencatat tiket selesai ke file spreadsheet Excel manual", "OpaqueAction"),
            ("Arsip spreadsheet helpdesk", "OpaqueAction"),
            ("End", "ActivityFinalNode")
        ]),
        ("EAID_ACT_USULAN", "Activity Diagram: Alur Sistem Usulan (Web Helpdesk GTT - 5 Swimlanes)", [
            ("Start", "InitialNode"),
            ("Customer PIC Melaporkan Insiden via Web Portal / WA / Email", "OpaqueAction"),
            ("Admin Verifikasi Laporan, Tentukan Kategori, Severity & SLA Policy", "OpaqueAction"),
            ("Sistem Auto-Generate No Tiket TICK-YYYYMMDD-XXXX, Enkripsi Magic Link, & Blast Email", "OpaqueAction"),
            ("Admin Dispatch & Tugaskan Tiket ke IT Support Engineer", "OpaqueAction"),
            ("Engineer Buka Detail Tiket & Mulai Penanganan (Status = IN_PROGRESS, Stop SLA Respon)", "OpaqueAction"),
            ("Troubleshooting Teknis, Catat Milestone Berjenjang, & Upload Bukti Kompresi Foto", "OpaqueAction"),
            ("Perlu SLA Hold (Part Indent / Tunggu Customer / Vendor OEM)?", "DecisionNode"),
            ("Sistem Bekukan Timer Resolusi & Catat Timestamp di sla_hold_logs", "OpaqueAction"),
            ("Kendala Selesai, Resume SLA Timer & Akumulasi Durasi Pembekuan", "OpaqueAction"),
            ("Perlu Eskalasi Vendor OEM TAC (HPE / Cisco / VMware)?", "DecisionNode"),
            ("Buka Case ID Principal TAC, Catat Vendor RMA & Koordinasi Teknis", "OpaqueAction"),
            ("Input Formulir Resolusi (Root Cause, Action Taken, & Preventive Strategy)", "OpaqueAction"),
            ("Sistem Kunci Durasi Resolusi SLA, Status = RESOLVED, & Kirim Email Notifikasi", "OpaqueAction"),
            ("Customer PIC Verifikasi Hasil via Public Magic Link & Klik Konfirmasi Selesai", "OpaqueAction"),
            ("Admin Verifikasi Akhir, Status = CLOSED, & Opsi Propose Runbook Knowledge Base", "OpaqueAction"),
            ("End", "ActivityFinalNode")
        ]),
        ("EAID_ACT_01_LOGIN", "Activity Diagram: Login Pengguna & Autentikasi RBAC", [
            ("Start", "InitialNode"),
            ("Buka Halaman Web Helpdesk & Input Kredensial Email & Password", "OpaqueAction"),
            ("Validasi Kelengkapan Format Input", "OpaqueAction"),
            ("Format Kredensial Valid?", "DecisionNode"),
            ("Query Database: SELECT * FROM users WHERE email = :email", "OpaqueAction"),
            ("Email Terdaftar & Akun Aktif?", "DecisionNode"),
            ("Verifikasi Hash Password (Bcrypt Salt 10)", "OpaqueAction"),
            ("Password Cocok?", "DecisionNode"),
            ("Generate Sesi JWT Berisi Payload User ID & Role (ADMIN/ENGINEER)", "OpaqueAction"),
            ("Simpan Token ke Local Storage & Pinia Auth Store", "OpaqueAction"),
            ("Redirect ke Halaman Dashboard Sesuai Matriks Otorisasi Hak Akses", "OpaqueAction"),
            ("End", "ActivityFinalNode")
        ]),
        ("EAID_ACT_02_USER", "Activity Diagram: Kelola Pengguna & Hak Akses (RBAC)", [
            ("Start", "InitialNode"),
            ("Buka Menu Kelola Pengguna & Klik Tambah Pengguna", "OpaqueAction"),
            ("Input Nama, Email, Password, No Telepon & Pilih Role (ADMIN / ENGINEER)", "OpaqueAction"),
            ("Validasi Format Email & Kelengkapan Form Input", "OpaqueAction"),
            ("Form Valid?", "DecisionNode"),
            ("Cek Duplikasi Email di Database (SELECT * FROM users WHERE email = :email)", "OpaqueAction"),
            ("Email Unik?", "DecisionNode"),
            ("Hash Password (Bcrypt Salt 10), INSERT INTO users & Set isActive = TRUE", "OpaqueAction"),
            ("Tampilkan Toast Sukses & Perbarui Tabel Data Pengguna", "OpaqueAction"),
            ("Akun Aktif & Siap Digunakan Sesuai Hak Akses Role", "OpaqueAction"),
            ("End", "ActivityFinalNode")
        ]),
        ("EAID_ACT_03_CUSTOMER", "Activity Diagram: Registrasi Customer & Binding SLA Tier", [
            ("Start", "InitialNode"),
            ("Buka Menu Pelanggan & Input Data Perusahaan Baru", "OpaqueAction"),
            ("Pilih SLA Tier Kontrak: 8x5 GOLD atau 24x7 PLATINUM", "OpaqueAction"),
            ("Input Daftar PIC Pelanggan (Nama, Telepon, Email Kontak)", "OpaqueAction"),
            ("Validasi Keunikan Nama Perusahaan & Format Kontak PIC", "OpaqueAction"),
            ("Simpan Customer & PIC di Tabel Relasional MySQL", "OpaqueAction"),
            ("Hubungkan Kontrak Pelanggan dengan Matrix Target SLA (P1, P2, P3 Respon & Resolusi)", "OpaqueAction"),
            ("Tampilkan Notifikasi Sukses: Profil Customer & SLA Aktif", "OpaqueAction"),
            ("Customer Siap Menerima Layanan Helpdesk SLA 24x7", "OpaqueAction"),
            ("End", "ActivityFinalNode")
        ]),
        ("EAID_ACT_04_TICKET", "Activity Diagram: Penanganan Tiket, Milestone, & SLA Pause/Resume", [
            ("Start", "InitialNode"),
            ("Buka Halaman Detail Tiket & Review Keluhan Gangguan", "OpaqueAction"),
            ("Klik Tombol Mulai Penanganan (Status = IN_PROGRESS, RespondedAt = NOW())", "OpaqueAction"),
            ("Sistem Hentikan Timer Respon & Mulai Penghitungan SLA Resolusi", "OpaqueAction"),
            ("Troubleshooting Lapangan & Input Milestone Pengerjaan", "OpaqueAction"),
            ("Kompresi Berkas Foto Bukti Lapangan (< 400KB Full HD via HTML5 Canvas)", "OpaqueAction"),
            ("Simpan Progres Milestone & Bukti ke Basis Data", "OpaqueAction"),
            ("Terjadi Kendala di Luar Kuasa Teknisi (Part Indent / Vendor OEM)?", "DecisionNode"),
            ("Klik Tombol Pause SLA, Pilih Alasan Hold & Input Catatan", "OpaqueAction"),
            ("Sistem Bekukan Timer Resolusi & Catat Log di sla_hold_logs", "OpaqueAction"),
            ("Kendala Selesai, Klik Tombol Resume SLA & Akumulasi Durasi Terjeda", "OpaqueAction"),
            ("Insiden Teratasi, Input Formulir RCA, Action Taken, & Preventive Measure", "OpaqueAction"),
            ("Klik Selesaikan Tiket, Status = RESOLVED, Hentikan Timer SLA Resolusi", "OpaqueAction"),
            ("Kirim Email Notifikasi Resolusi ke PIC Customer Berisi Tautan Konfirmasi", "OpaqueAction"),
            ("End", "ActivityFinalNode")
        ]),
        ("EAID_ACT_05_DASHBOARD", "Activity Diagram: Monitoring Dashboard SLA & Real-time Countdown", [
            ("Start", "InitialNode"),
            ("Buka Dashboard Utama Monitoring SLA 24x7", "OpaqueAction"),
            ("Request Metrik Agregasi SLA: GET /api/dashboard/sla-metrics", "OpaqueAction"),
            ("Ambil Tiket Aktif & Hitung Sisa Target SLA Respon & Resolusi Berdasarkan Tier (8x5 / 24x7)", "OpaqueAction"),
            ("Kalkulasi Metrik Kepatuhan % Durasi Terpause & Deteksi Tiket Status BREACHED", "OpaqueAction"),
            ("Render Kartu Metrik, Donut Chart Kepatuhan SLA, & Tabel Countdown Timer", "OpaqueAction"),
            ("Jalankan Background Interval Hitung Mundur Waktu (Tiap Detik)", "OpaqueAction"),
            ("Sisa Waktu < 1 Jam?", "DecisionNode"),
            ("Tampilkan Peringatan Visual Badge Kuning / Merah (Near Breach Alert)", "OpaqueAction"),
            ("Tampilkan Badge Normal Hijau Terkendali", "OpaqueAction"),
            ("Admin Pantau SLA Real-Time", "OpaqueAction"),
            ("End", "ActivityFinalNode")
        ]),
        ("EAID_ACT_06_SMTP", "Activity Diagram: Konfigurasi Universal SMTP Email Gateway", [
            ("Start", "InitialNode"),
            ("Buka Menu Konfigurasi SMTP Email Gateway", "OpaqueAction"),
            ("Input Parameter: SMTP Host, Port (587/465), User, Password, TLS/SSL Flag", "OpaqueAction"),
            ("Klik Tombol Uji Koneksi SMTP", "OpaqueAction"),
            ("Kirim Test Handshake TLS & Validasi Auth ke Mail Server", "OpaqueAction"),
            ("Handshake Sukses?", "DecisionNode"),
            ("Tampilkan Notifikasi Error Koneksi & Kode Status SMTP", "OpaqueAction"),
            ("Simpan Parameter Konfigurasi ke Basis Data & Inisialisasi Nodemailer Transporter", "OpaqueAction"),
            ("Tampilkan Toast Sukses: Gateway Email Aktif Siap Blast Notifikasi", "OpaqueAction"),
            ("End", "ActivityFinalNode")
        ]),
        ("EAID_ACT_07_REPORT", "Activity Diagram: Export Laporan Eksekutif SLA & Audit Trail", [
            ("Start", "InitialNode"),
            ("Buka Menu Laporan Eksekutif & Audit Trail Sistem", "OpaqueAction"),
            ("Pilih Rentang Tanggal, Pelanggan, Status SLA & Format Berkas (Excel XLSX atau CSV)", "OpaqueAction"),
            ("Klik Tombol Export Laporan Request Unduh Dokumen", "OpaqueAction"),
            ("Kirim Permintaan Download: GET /api/reports/tickets/export", "OpaqueAction"),
            ("Query Database Relasional: SELECT Tiket, Durasi SLA, Milestones, & Log Perubahan", "OpaqueAction"),
            ("Bangun Spreadsheet (Excel Buffer): Header, Format Kolom, Rekap Metrik, & Catat Log di audit_logs", "OpaqueAction"),
            ("Stream File Binary dengan Header Content-Disposition: attachment", "OpaqueAction"),
            ("File Laporan Terunduh Otomatis, Siap Dipakai Evaluasi Manajemen", "OpaqueAction"),
            ("End", "ActivityFinalNode")
        ]),
        ("EAID_ACT_08_TRACKING", "Activity Diagram: Monitoring Tiket Customer via Magic Link", [
            ("Start", "InitialNode"),
            ("Customer PIC Membuka Tautan Magic Link Publik (anti-IDOR 128-bit Token)", "OpaqueAction"),
            ("Kirim Request: GET /api/tickets/track/:trackingToken", "OpaqueAction"),
            ("Query Database: Cari Tiket Berdasarkan Kolom trackingToken Unik", "OpaqueAction"),
            ("Token Ditemukan & Valid?", "DecisionNode"),
            ("Tampilkan Pesan Error: Tiket Tidak Ditemukan / Tautan Kadaluarsa", "OpaqueAction"),
            ("Render Portal Pelacakan Mandiri: Status Tiket, Linimasa Milestone, & Bukti Pekerjaan", "OpaqueAction"),
            ("Tiket Berstatus RESOLVED?", "DecisionNode"),
            ("Customer Meninjau Hasil & Menekan Tombol Konfirmasi Solusi Selesai", "OpaqueAction"),
            ("Update Status Tiket Menjadi CLOSED & Catat Log Konfirmasi Klien", "OpaqueAction"),
            ("Tampilkan Badge Tiket Selesai Terverifikasi", "OpaqueAction"),
            ("End", "ActivityFinalNode")
        ]),
        ("EAID_ACT_09_KB", "Activity Diagram: Pustaka Knowledge Base & Publikasi SOP", [
            ("Start", "InitialNode"),
            ("Buka Menu Knowledge Base & Klik Tombol Buat Solusi Baru", "OpaqueAction"),
            ("Input Judul SOP, Kategori Teknologi, Gejala Kerusakan, Root Cause, & Solusi Teknis", "OpaqueAction"),
            ("Upload Berkas Referensi Panduan Teknis (PDF / Gambar)", "OpaqueAction"),
            ("Validasi Format & Ukuran Dokumen (< 10MB)", "OpaqueAction"),
            ("Simpan Record Solusi di Tabel knowledge_base & Simpan Berkas di Storage Server", "OpaqueAction"),
            ("Perbarui Indeks Pencarian Pustaka SOP & Auto-Suggest Form Tiket", "OpaqueAction"),
            ("Tampilkan Toast Sukses: SOP Solusi Siap Jadi Referensi Runbook Tim", "OpaqueAction"),
            ("End", "ActivityFinalNode")
        ]),
    ]

    # =========================================================================
    # 3. SEQUENCE MODEL DATA (9 Sequences)
    # =========================================================================
    sequences = [
        # Modern 9 Sequences
        ("EAID_SEQ_01_LOGIN", "Sequence Diagram: Login Pengguna & Validasi Kredensial JWT", [
            ("User", "Actor"),
            (":LoginView", "Boundary"),
            (":AuthController", "Control"),
            (":AuthService", "Control"),
            (":Database (MySQL)", "Entity")
        ], [
            ("1: Input Email & Password", "User", ":LoginView"),
            ("2: POST /api/auth/login", ":LoginView", ":AuthController"),
            ("3: authenticate(email, pass)", ":AuthController", ":AuthService"),
            ("4: SELECT * FROM users WHERE email=:email", ":AuthService", ":Database (MySQL)"),
            ("5: User Record & Bcrypt Hash", ":Database (MySQL)", ":AuthService"),
            ("6: compareHash(pass, hash) & generateToken()", ":AuthService", ":AuthService"),
            ("7: HTTP 200 OK { token, role }", ":AuthController", ":LoginView"),
            ("8: Simpan Token di Pinia & Redirect", ":LoginView", "User")
        ]),

        ("EAID_SEQ_02_USER", "Sequence Diagram: Kelola Pengguna & Hash Bcrypt Salt 10", [
            ("Admin", "Actor"),
            (":UsersManagementView", "Boundary"),
            (":AuthController", "Control"),
            (":AuthService", "Control"),
            (":Database (MySQL)", "Entity")
        ], [
            ("1: Input Data User Baru (Name, Email, Role, Phone)", "Admin", ":UsersManagementView"),
            ("2: POST /api/auth/register { name, email, role, password }", ":UsersManagementView", ":AuthController"),
            ("3: registerUser(userData)", ":AuthController", ":AuthService"),
            ("4: SELECT id FROM users WHERE email=:email", ":AuthService", ":Database (MySQL)"),
            ("5: Result (Null / Email Unik)", ":Database (MySQL)", ":AuthService"),
            ("6: hashPassword(password, salt=10)", ":AuthService", ":AuthService"),
            ("7: INSERT INTO users (name, email, passwordHash, role, isActive)", ":AuthService", ":Database (MySQL)"),
            ("8: HTTP 201 Created", ":AuthController", ":UsersManagementView"),
            ("9: Tampilkan Toast Sukses & Refresh Data", ":UsersManagementView", "Admin")
        ]),

        ("EAID_SEQ_03_CUSTOMER", "Sequence Diagram: Registrasi Customer & Binding SLA Tier Contract", [
            ("Admin", "Actor"),
            (":CustomersManagementView", "Boundary"),
            (":CustomerController", "Control"),
            (":CustomerService", "Control"),
            (":Database (MySQL)", "Entity")
        ], [
            ("1: Input Data Customer & SLA Tier (8x5 GOLD / 24x7 PLATINUM)", "Admin", ":CustomersManagementView"),
            ("2: POST /api/customers { name, tier, address, pics }", ":CustomersManagementView", ":CustomerController"),
            ("3: createCustomer(data)", ":CustomerController", ":CustomerService"),
            ("4: INSERT INTO customers (name, slaTier, address, isActive)", ":CustomerService", ":Database (MySQL)"),
            ("5: INSERT INTO customer_pics (customerId, name, phone, email)", ":CustomerService", ":Database (MySQL)"),
            ("6: HTTP 201 Created { customerId, contractStatus }", ":CustomerController", ":CustomersManagementView"),
            ("7: Render Profil Customer & Matriks Target SLA", ":CustomersManagementView", "Admin")
        ]),

        ("EAID_SEQ_04_TICKET", "Sequence Diagram: Penanganan Tiket, Milestone, & SLA Pause/Resume", [
            ("IT Engineer", "Actor"),
            (":TicketDetailView (Vue)", "Boundary"),
            (":TicketController", "Control"),
            (":SlaService", "Control"),
            (":MailService", "Control"),
            (":Database (MySQL)", "Entity")
        ], [
            ("1: Buka Halaman Detail Tiket", "IT Engineer", ":TicketDetailView (Vue)"),
            ("2: GET /api/tickets/:id", ":TicketDetailView (Vue)", ":TicketController"),
            ("3: SELECT * FROM tickets WHERE id = :id", ":TicketController", ":Database (MySQL)"),
            ("4: Data Tiket, Relasi Klien, & Riwayat Milestone", ":Database (MySQL)", ":TicketController"),
            ("5: HTTP 200 OK (Render Detail Tiket & Countdown SLA)", ":TicketController", ":TicketDetailView (Vue)"),
            ("6: Klik 'Mulai Penanganan'", "IT Engineer", ":TicketDetailView (Vue)"),
            ("7: PUT /api/tickets/:id/status { status: 'IN_PROGRESS' }", ":TicketDetailView (Vue)", ":TicketController"),
            ("8: UPDATE tickets SET status='IN_PROGRESS', respondedAt=NOW()", ":TicketController", ":Database (MySQL)"),
            ("9: Input Milestone & Upload Foto Bukti", "IT Engineer", ":TicketDetailView (Vue)"),
            ("10: compressImageFile(file) < 400KB Full HD", ":TicketDetailView (Vue)", ":TicketDetailView (Vue)"),
            ("11: POST /api/tickets/:id/milestones (FormData)", ":TicketDetailView (Vue)", ":TicketController"),
            ("12: INSERT INTO ticket_milestones (progressPercent, notes, proofFile)", ":TicketController", ":Database (MySQL)"),
            ("13: Klik 'Pause SLA' (Pilih Alasan Hold: Part Indent)", "IT Engineer", ":TicketDetailView (Vue)"),
            ("14: POST /api/tickets/:id/pause-sla { pauseReason }", ":TicketDetailView (Vue)", ":TicketController"),
            ("15: executePauseSla(ticketId, reason)", ":TicketController", ":SlaService"),
            ("16: UPDATE tickets SET isPaused = TRUE, pausedAt = NOW()", ":SlaService", ":Database (MySQL)"),
            ("17: Klik 'Resume SLA' (Kendala Selesai)", "IT Engineer", ":TicketDetailView (Vue)"),
            ("18: POST /api/tickets/:id/resume-sla", ":TicketDetailView (Vue)", ":TicketController"),
            ("19: UPDATE tickets SET isPaused = FALSE, totalPausedDurationSec += diff", ":TicketController", ":Database (MySQL)"),
            ("20: Submit RCA & Resolusi Permanen", "IT Engineer", ":TicketDetailView (Vue)"),
            ("21: PUT /api/tickets/:id/resolve { rootCause, resolutionStrategy }", ":TicketDetailView (Vue)", ":TicketController"),
            ("22: sendTicketResolvedNotification(customerEmail, trackingLink)", ":TicketController", ":MailService"),
            ("23: HTTP 200 OK (Tiket Teratasi)", ":TicketController", ":TicketDetailView (Vue)"),
            ("24: Tampilkan Status RESOLVED & SLA Achieved", ":TicketDetailView (Vue)", "IT Engineer")
        ]),

        ("EAID_SEQ_05_DASHBOARD", "Sequence Diagram: Monitoring Dashboard SLA & Hitung Real-time Countdown", [
            ("Admin", "Actor"),
            (":DashboardView (SPA)", "Boundary"),
            (":TicketController", "Control"),
            (":SlaService", "Control"),
            (":Database (MySQL)", "Entity")
        ], [
            ("1: Akses Dashboard Monitoring SLA", "Admin", ":DashboardView (SPA)"),
            ("2: GET /api/dashboard/sla-metrics", ":DashboardView (SPA)", ":TicketController"),
            ("3: getAggregatedMetrics()", ":TicketController", ":SlaService"),
            ("4: SELECT * FROM tickets WHERE status != 'CLOSED'", ":SlaService", ":Database (MySQL)"),
            ("5: Active Tickets & Contract SLA Tiers", ":Database (MySQL)", ":SlaService"),
            ("6: calculateTimeRemaining() & detectNearBreach()", ":SlaService", ":SlaService"),
            ("7: HTTP 200 OK { metrics, donutData, ticketCounters }", ":TicketController", ":DashboardView (SPA)"),
            ("8: Inisialisasi setInterval() Update Countdown Tiap Detik", ":DashboardView (SPA)", ":DashboardView (SPA)"),
            ("9: Tampilkan Visual Alarm Badge Kuning/Merah Bila < 1 Jam", ":DashboardView (SPA)", "Admin")
        ]),

        ("EAID_SEQ_06_SMTP", "Sequence Diagram: Konfigurasi Universal SMTP Email Gateway & Handshake TLS", [
            ("Admin", "Actor"),
            (":EmailGatewayView", "Boundary"),
            (":MailController", "Control"),
            (":MailService", "Control"),
            (":Database (MySQL)", "Entity")
        ], [
            ("1: Input Konfigurasi SMTP (Host, Port, User, TLS)", "Admin", ":EmailGatewayView"),
            ("2: POST /api/mail/test-connection { smtpConfig }", ":EmailGatewayView", ":MailController"),
            ("3: testSmtpHandshake(config)", ":MailController", ":MailService"),
            ("4: TLS Handshake & Auth Command ke Mail Server", ":MailService", ":MailService"),
            ("5: Connection Verified (250 SMTP OK)", ":MailService", ":MailController"),
            ("6: PUT /api/mail/config { configData }", ":EmailGatewayView", ":MailController"),
            ("7: UPDATE system_configs SET value = :encryptedConfig", ":MailController", ":Database (MySQL)"),
            ("8: HTTP 200 OK (SMTP Aktif)", ":MailController", ":EmailGatewayView"),
            ("9: Tampilkan Status Node Operasional Hijau", ":EmailGatewayView", "Admin")
        ]),

        ("EAID_SEQ_07_REPORT", "Sequence Diagram: Export Laporan Eksekutif SLA & Audit Trail ke XLSX", [
            ("Admin", "Actor"),
            (":ReportsView", "Boundary"),
            (":ReportController", "Control"),
            (":ReportingEngine", "Control"),
            (":Database (MySQL)", "Entity")
        ], [
            ("1: Pilih Filter Tanggal, Pelanggan, & Format (XLSX)", "Admin", ":ReportsView"),
            ("2: GET /api/reports/tickets/export?params", ":ReportsView", ":ReportController"),
            ("3: generateExcelReport(filters)", ":ReportController", ":ReportingEngine"),
            ("4: SELECT tickets, milestones, sla_hold_logs, users", ":ReportingEngine", ":Database (MySQL)"),
            ("5: Normalized Ticket Dataset", ":Database (MySQL)", ":ReportingEngine"),
            ("6: buildExcelBuffer() & INSERT INTO audit_logs", ":ReportingEngine", ":Database (MySQL)"),
            ("7: HTTP 200 OK (Binary Stream Content-Disposition: attachment)", ":ReportController", ":ReportsView"),
            ("8: Unduh Berkas Otomatis ke Komputer Klien", ":ReportsView", "Admin")
        ]),

        ("EAID_SEQ_08_TRACKING", "Sequence Diagram: Monitoring Tiket Customer via Public Magic Link Token", [
            ("Customer PIC", "Actor"),
            (":CustomerTrackingView", "Boundary"),
            (":PublicTrackController", "Control"),
            (":TicketService", "Control"),
            (":Database (MySQL)", "Entity")
        ], [
            ("1: Klik Magic Link Publik (?token=uuid-128bit)", "Customer PIC", ":CustomerTrackingView"),
            ("2: GET /api/public/tickets/:trackingToken", ":CustomerTrackingView", ":PublicTrackController"),
            ("3: verifyTrackingToken(token)", ":PublicTrackController", ":TicketService"),
            ("4: SELECT * FROM tickets WHERE trackingToken = :token", ":TicketService", ":Database (MySQL)"),
            ("5: Ticket Record, Milestone History, & SLA Status", ":Database (MySQL)", ":PublicTrackController"),
            ("6: HTTP 200 OK { ticketData, isResolved }", ":PublicTrackController", ":CustomerTrackingView"),
            ("7: Render Progres Bar, Log Pengerjaan & Tombol Konfirmasi", ":CustomerTrackingView", "Customer PIC"),
            ("8: Klik 'Konfirmasi Tiket Selesai'", "Customer PIC", ":CustomerTrackingView"),
            ("9: POST /api/public/tickets/:token/confirm-resolved", ":CustomerTrackingView", ":PublicTrackController"),
            ("10: UPDATE tickets SET status = 'CLOSED', closedAt = NOW()", ":PublicTrackController", ":Database (MySQL)"),
            ("11: HTTP 200 OK (Tiket Resmi Ditutup)", ":PublicTrackController", ":CustomerTrackingView")
        ]),

        ("EAID_SEQ_09_KB", "Sequence Diagram: Publikasi SOP Runbook & Upload Dokumen Knowledge Base", [
            ("IT Engineer", "Actor"),
            (":KnowledgeBaseView", "Boundary"),
            (":KnowledgeBaseController", "Control"),
            (":KnowledgeBaseService", "Control"),
            (":Database (MySQL)", "Entity")
        ], [
            ("1: Input Dokumen SOP (Title, Symptom, Root Cause, Solution)", "IT Engineer", ":KnowledgeBaseView"),
            ("2: Upload Lampiran PDF Runbook / Diagram", "IT Engineer", ":KnowledgeBaseView"),
            ("3: POST /api/kb/articles (FormData)", ":KnowledgeBaseView", ":KnowledgeBaseController"),
            ("4: createArticle(articleData, uploadedFile)", ":KnowledgeBaseController", ":KnowledgeBaseService"),
            ("5: Simpan File PDF ke Server /uploads/kb/", ":KnowledgeBaseService", ":KnowledgeBaseService"),
            ("6: INSERT INTO knowledge_base (kbCode, title, rootCause, pdfUrl)", ":KnowledgeBaseService", ":Database (MySQL)"),
            ("7: HTTP 201 Created { kbCode: 'KB-2026-004' }", ":KnowledgeBaseController", ":KnowledgeBaseView"),
            ("8: Tampilkan Toast Sukses & Perbarui Indeks Pustaka SOP", ":KnowledgeBaseView", "IT Engineer")
        ])
    ]

    # =========================================================================
    # 4. CLASS MODEL (ARCHITECTURE)
    # =========================================================================
    classes_arch = [
        # Controllers
        ("AuthController", [("authService", "AuthService")], [("login(req, res)", "Promise"), ("me(req, res)", "Promise"), ("register(req, res)", "Promise")]),
        ("TicketController", [("ticketService", "TicketService"), ("slaService", "SlaService")], [("createTicket(req, res)", "Promise"), ("getTickets(req, res)", "Promise"), ("addMilestone(req, res)", "Promise"), ("pauseSla(req, res)", "Promise"), ("resumeSla(req, res)", "Promise"), ("resolve(req, res)", "Promise")]),
        ("CustomerController", [("customerService", "CustomerService")], [("getCustomers(req, res)", "Promise"), ("createCustomer(req, res)", "Promise"), ("addPic(req, res)", "Promise")]),
        ("KnowledgeBaseController", [("kbService", "KnowledgeBaseService")], [("getArticles(req, res)", "Promise"), ("createArticle(req, res)", "Promise"), ("downloadDocument(req, res)", "Promise")]),
        ("MailController", [("mailService", "MailService")], [("getSmtpConfig(req, res)", "Promise"), ("updateSmtpConfig(req, res)", "Promise"), ("testSmtpConnection(req, res)", "Promise")]),
        ("PublicTrackController", [("ticketService", "TicketService")], [("trackByToken(req, res)", "Promise"), ("confirmResolved(req, res)", "Promise")]),
        ("ReportController", [("reportingEngine", "ReportingEngine")], [("getExport(req, res)", "Promise"), ("getAuditLogs(req, res)", "Promise")]),

        # Services
        ("AuthService", [("jwtSecret", "String"), ("saltRounds", "Integer")], [("authenticate(email, pass)", "Object"), ("generateToken(user)", "String"), ("verifyToken(token)", "Object")]),
        ("TicketService", [("slaService", "SlaService"), ("mailService", "MailService")], [("createTicket(data)", "Ticket"), ("updateStatus(id, st)", "Ticket"), ("addMilestone(id, data)", "Milestone"), ("resolve(id, rca)", "Ticket")]),
        ("SlaService", [], [("calculateDeadlines(tier, sev)", "Object"), ("pauseTimer(ticketId, reason)", "Object"), ("resumeTimer(ticketId)", "Object"), ("checkBreach()", "void")]),
        ("MailService", [("transporter", "NodemailerTransporter"), ("allowedKeys", "Array")], [("sendTicketCreatedMail()", "Promise"), ("sendAssignedMail()", "Promise"), ("sendResolvedMail()", "Promise"), ("testConnection()", "Promise")]),
        ("KnowledgeBaseService", [("storagePath", "String")], [("list(query)", "Array"), ("createArticle(data)", "KnowledgeBase"), ("incrementViews(id)", "void")]),
        ("ReportingEngine", [("bufferCache", "Object")], [("buildExcelReport(params)", "Buffer"), ("logAuditAction(action)", "void")]),

        # Entities
        ("User", [("id", "Integer"), ("email", "String"), ("role", "String"), ("password", "String"), ("phone", "String"), ("isActive", "Boolean")], [("validatePassword(pass)", "Boolean"), ("isAdmin()", "Boolean")]),
        ("Customer", [("id", "Integer"), ("name", "String"), ("industry", "String"), ("slaTier", "String"), ("address", "Text"), ("isActive", "Boolean")], [("isPlatinumSla()", "Boolean"), ("getActivePics()", "Array")]),
        ("CustomerPic", [("id", "Integer"), ("customerId", "Integer"), ("name", "String"), ("phone", "String"), ("email", "String")], [("getContactInfo()", "String")]),
        ("Ticket", [("id", "Integer"), ("ticketNumber", "String"), ("customerId", "Integer"), ("severity", "String"), ("status", "String"), ("trackingToken", "String"), ("assignedToId", "Integer"), ("responseDeadline", "DateTime"), ("resolutionDeadline", "DateTime"), ("isPaused", "Boolean"), ("totalPausedDurationSec", "Integer"), ("rootCause", "Text"), ("resolutionStrategy", "Text")], [("isBreached()", "Boolean"), ("isResolved()", "Boolean")]),
        ("TicketMilestone", [("id", "Integer"), ("ticketId", "Integer"), ("stepName", "String"), ("status", "String"), ("progressPercent", "Integer"), ("proofFile", "String"), ("timestampUtc", "DateTime")], [("getProofUrl()", "String")]),
        ("SlaPolicy", [("id", "Integer"), ("tierName", "String"), ("operatingHours", "String"), ("p1ResponseHours", "Float"), ("p1ResolutionHours", "Float"), ("isActive", "Boolean")], [("getResponseTime(sev)", "Float"), ("getResolutionTime(sev)", "Float")]),
        ("KnowledgeBase", [("id", "Integer"), ("kbCode", "String"), ("title", "String"), ("category", "String"), ("author", "String"), ("pdfAttachmentUrl", "String"), ("viewsCount", "Integer")], [("hasAttachment()", "Boolean")]),
        ("AuditLog", [("id", "Integer"), ("userName", "String"), ("role", "String"), ("action", "String"), ("entityType", "String"), ("entityId", "String"), ("description", "Text"), ("timestampUtc", "DateTime")], [("formatLog()", "String")]),
        ("IndustrySector", [("id", "Integer"), ("name", "String"), ("createdAt", "DateTime")], []),
        ("KbOption", [("id", "Integer"), ("type", "String"), ("name", "String")], [])
    ]

    # =========================================================================
    # 5. DATA MODEL (15 DATABASE TABLES MYSQL)
    # =========================================================================
    tables = [
        ("roles", [("id", "Integer", "PK"), ("code", "String", ""), ("name", "String", ""), ("createdAt", "DateTime", "")]),
        ("users", [("id", "Integer", "PK"), ("roleId", "Integer", "FK"), ("name", "String", ""), ("email", "String", "UQ"), ("password", "String", ""), ("phone", "String", ""), ("roleTitle", "String", ""), ("isActive", "Boolean", "")]),
        ("customers", [("id", "Integer", "PK"), ("name", "String", ""), ("industry", "String", ""), ("slaTier", "String", ""), ("address", "Text", ""), ("ticketQuota", "String", ""), ("isActive", "Boolean", "")]),
        ("customer_pics", [("id", "Integer", "PK"), ("customerId", "Integer", "FK"), ("name", "String", ""), ("phone", "String", ""), ("email", "String", "")]),
        ("industry_sectors", [("id", "Integer", "PK"), ("name", "String", "UQ"), ("createdAt", "DateTime", "")]),
        ("sla_policies", [("id", "Integer", "PK"), ("tierName", "String", "UQ"), ("operatingHours", "String", ""), ("p1ResponseHours", "Float", ""), ("p1ResolutionHours", "Float", ""), ("p2ResponseHours", "Float", ""), ("p2ResolutionHours", "Float", ""), ("isActive", "Boolean", "")]),
        ("tickets", [("id", "Integer", "PK"), ("ticketNumber", "String", "UQ"), ("customerId", "Integer", "FK"), ("customerPicId", "Integer", "FK"), ("categoryId", "Integer", "FK"), ("severity", "String", ""), ("title", "String", ""), ("description", "Text", ""), ("status", "String", ""), ("trackingToken", "String", "UQ"), ("createdById", "Integer", "FK"), ("assignedToId", "Integer", "FK"), ("responseDeadline", "DateTime", ""), ("resolutionDeadline", "DateTime", ""), ("isPaused", "Boolean", ""), ("pausedAt", "DateTime", ""), ("totalPausedDurationSec", "Integer", ""), ("rootCause", "Text", ""), ("resolutionStrategy", "Text", "")]),
        ("ticket_milestones", [("id", "Integer", "PK"), ("ticketId", "Integer", "FK"), ("stepName", "String", ""), ("status", "String", ""), ("progressPercent", "Integer", ""), ("notes", "Text", ""), ("proofFile", "String", ""), ("timestampUtc", "DateTime", "")]),
        ("sla_hold_logs", [("id", "Integer", "PK"), ("ticketId", "Integer", "FK"), ("reasonType", "String", ""), ("pausedAt", "DateTime", ""), ("durationSec", "Integer", "")]),
        ("kb_options", [("id", "Integer", "PK"), ("type", "String", ""), ("name", "String", "")]),
        ("knowledge_base", [("id", "Integer", "PK"), ("kbCode", "String", "UQ"), ("title", "String", ""), ("category", "String", ""), ("author", "String", ""), ("pdfAttachmentUrl", "String", ""), ("viewsCount", "Integer", "")]),
        ("audit_logs", [("id", "Integer", "PK"), ("userName", "String", ""), ("role", "String", ""), ("action", "String", ""), ("entityType", "String", ""), ("entityId", "String", ""), ("description", "Text", ""), ("timestampUtc", "DateTime", "")]),
        ("principals", [("id", "Integer", "PK"), ("name", "String", ""), ("code", "String", ""), ("supportEmail", "String", ""), ("portalUrl", "String", ""), ("isActive", "Boolean", "")]),
        ("quick_presets", [("id", "Integer", "PK"), ("title", "String", ""), ("categoryId", "Integer", "FK"), ("severity", "String", ""), ("description", "Text", ""), ("isActive", "Boolean", "")]),
        ("sla_hold_reasons", [("id", "Integer", "PK"), ("code", "String", ""), ("name", "String", ""), ("description", "Text", ""), ("requiresCaseId", "Boolean", "")])
    ]

    table_relations = [
        ("roles", "users", "1:N"),
        ("customers", "customer_pics", "1:N"),
        ("customers", "tickets", "1:N"),
        ("customer_pics", "tickets", "1:N"),
        ("kb_options", "tickets", "1:N"),
        ("users", "tickets", "1:N (created/assigned)"),
        ("tickets", "ticket_milestones", "1:N"),
        ("tickets", "sla_hold_logs", "1:N"),
    ]

    # =========================================================================
    # BUILD COMPLETE XML / XMI 2.1 STRING
    # =========================================================================
    xml = []
    xml.append('<?xml version="1.0" encoding="windows-1252"?>')
    xml.append('<xmi:XMI xmi:version="2.1" xmlns:uml="http://schema.omg.org/spec/UML/2.1" xmlns:xmi="http://schema.omg.org/spec/XMI/2.1">')
    xml.append('  <xmi:Documentation exporter="Enterprise Architect" exporterVersion="6.5"/>')
    xml.append(f'  <uml:Model xmi:type="uml:Model" xmi:id="{model_id}" name="Helpdesk_Ticketing_PT_Glotra" visibility="public">')
    xml.append(f'    <packagedElement xmi:type="uml:Package" xmi:id="{pkg_root}" name="Helpdesk Ticketing System PT Global Transformasi Teknologi" visibility="public">')

    # -------------------------------------------------------------------------
    # 01. USE CASE MODEL
    # -------------------------------------------------------------------------
    xml.append('      <!-- ================= 01. USE CASE MODEL ================= -->')
    xml.append(f'      <packagedElement xmi:type="uml:Package" xmi:id="EAID_PKG_01_USECASE" name="01. Use Case Model" visibility="public">')
    for act_id, act_name in actors:
        xml.append(f'        <packagedElement xmi:type="uml:Actor" xmi:id="{act_id}" name="{esc(act_name)}" visibility="public"/>')

    for uc_id, uc_name, act_refs in use_cases:
        xml.append(f'        <packagedElement xmi:type="uml:UseCase" xmi:id="{uc_id}" name="{esc(uc_name)}" visibility="public"/>')
        for act_ref in act_refs:
            asc_id = uid("EAID_ASC")
            xml.append(f'        <packagedElement xmi:type="uml:Association" xmi:id="{asc_id}" name="rel_{act_ref}_{uc_id}" visibility="public">')
            xml.append(f'          <memberEnd xmi:idref="{act_ref}"/>')
            xml.append(f'          <memberEnd xmi:idref="{uc_id}"/>')
            xml.append('        </packagedElement>')
    xml.append('      </packagedElement>')

    # -------------------------------------------------------------------------
    # 02. ACTIVITY MODEL
    # -------------------------------------------------------------------------
    xml.append('      <!-- ================= 02. ACTIVITY MODEL ================= -->')
    xml.append(f'      <packagedElement xmi:type="uml:Package" xmi:id="EAID_PKG_02_ACTIVITY" name="02. Activity Model" visibility="public">')
    for act_elem_id, act_title, nodes in activities:
        xml.append(f'        <packagedElement xmi:type="uml:Activity" xmi:id="{act_elem_id}" name="{esc(act_title)}" visibility="public">')
        for node_idx, (node_name, node_type) in enumerate(nodes):
            nid = f"{act_elem_id}_N{node_idx+1}"
            xml.append(f'          <node xmi:type="uml:{node_type}" xmi:id="{nid}" name="{esc(node_name)}"/>')
        xml.append('        </packagedElement>')
    xml.append('      </packagedElement>')

    # -------------------------------------------------------------------------
    # 03. SEQUENCE MODEL (INTERACTIONS)
    # -------------------------------------------------------------------------
    xml.append('      <!-- ================= 03. SEQUENCE MODEL ================= -->')
    xml.append(f'      <packagedElement xmi:type="uml:Package" xmi:id="EAID_PKG_03_SEQUENCE" name="03. Sequence Model" visibility="public">')
    for seq_id, seq_title, lifelines, messages in sequences:
        xml.append(f'        <packagedElement xmi:type="uml:Interaction" xmi:id="{seq_id}" name="{esc(seq_title)}" visibility="public">')
        life_map = {}
        for l_idx, (life_name, life_type) in enumerate(lifelines):
            lid = f"{seq_id}_L{l_idx+1}"
            life_map[life_name] = lid
            xml.append(f'          <lifeline xmi:type="uml:Lifeline" xmi:id="{lid}" name="{esc(life_name)}"/>')

        for m_idx, (m_label, m_from, m_to) in enumerate(messages):
            mid = f"{seq_id}_M{m_idx+1}"
            from_id = life_map.get(m_from, "")
            to_id = life_map.get(m_to, "")
            xml.append(f'          <message xmi:type="uml:Message" xmi:id="{mid}" name="{esc(m_label)}" sendEvent="{from_id}" receiveEvent="{to_id}"/>')

        xml.append('        </packagedElement>')
    xml.append('      </packagedElement>')

    # -------------------------------------------------------------------------
    # 04. CLASS MODEL (ARCHITECTURE)
    # -------------------------------------------------------------------------
    xml.append('      <!-- ================= 04. CLASS MODEL ================= -->')
    xml.append(f'      <packagedElement xmi:type="uml:Package" xmi:id="EAID_PKG_04_CLASS" name="04. Class Model (Software Architecture)" visibility="public">')
    for cls_name, attrs, methods in classes_arch:
        cid = f"EAID_ARCH_{cls_name.upper()}"
        xml.append(f'        <packagedElement xmi:type="uml:Class" xmi:id="{cid}" name="{esc(cls_name)}" visibility="public">')
        for aname, atype in attrs:
            aid = uid("EAID_ATTR")
            xml.append(f'          <ownedAttribute xmi:type="uml:Property" xmi:id="{aid}" name="{esc(aname)}" visibility="public">')
            xml.append(f'            <type xmi:type="uml:PrimitiveType" href="http://schema.omg.org/spec/UML/2.1/uml.xml#{atype}"/>')
            xml.append('          </ownedAttribute>')
        for mname, mret in methods:
            mid = uid("EAID_OPER")
            xml.append(f'          <ownedOperation xmi:type="uml:Operation" xmi:id="{mid}" name="{esc(mname)}" visibility="public">')
            xml.append(f'            <ownedParameter xmi:type="uml:Parameter" xmi:id="{uid()}" direction="return">')
            xml.append(f'              <type xmi:type="uml:PrimitiveType" href="http://schema.omg.org/spec/UML/2.1/uml.xml#{mret}"/>')
            xml.append('            </ownedParameter>')
            xml.append('          </ownedOperation>')
        xml.append('        </packagedElement>')
    xml.append('      </packagedElement>')

    # -------------------------------------------------------------------------
    # 05. DATA MODEL (DATABASE TABLES & RELATIONS)
    # -------------------------------------------------------------------------
    xml.append('      <!-- ================= 05. DATA MODEL ================= -->')
    xml.append(f'      <packagedElement xmi:type="uml:Package" xmi:id="EAID_PKG_05_DATABASE" name="05. Data Model (Database Schema &amp; PDM)" visibility="public">')
    for tbl_name, cols in tables:
        tid = f"EAID_TBL_{tbl_name.upper()}"
        xml.append(f'        <packagedElement xmi:type="uml:Class" xmi:id="{tid}" name="{esc(tbl_name)}" visibility="public">')
        for cname, ctype, ckey in cols:
            cid = uid("EAID_COL")
            disp_name = f"{cname} [{ckey}]" if ckey else cname
            xml.append(f'          <ownedAttribute xmi:type="uml:Property" xmi:id="{cid}" name="{esc(disp_name)}" visibility="public">')
            xml.append(f'            <type xmi:type="uml:PrimitiveType" href="http://schema.omg.org/spec/UML/2.1/uml.xml#{ctype}"/>')
            xml.append('          </ownedAttribute>')
        xml.append('        </packagedElement>')

    for src, dst, rtype in table_relations:
        rel_id = uid("EAID_TREL")
        xml.append(f'        <packagedElement xmi:type="uml:Association" xmi:id="{rel_id}" name="{src}_{dst}_{rtype}" visibility="public">')
        xml.append(f'          <memberEnd xmi:idref="EAID_TBL_{src.upper()}"/>')
        xml.append(f'          <memberEnd xmi:idref="EAID_TBL_{dst.upper()}"/>')
        xml.append('        </packagedElement>')
    xml.append('      </packagedElement>')

    # -------------------------------------------------------------------------
    # 06. SOFTWARE FLOWCHART
    # -------------------------------------------------------------------------
    xml.append('      <!-- ================= 06. SOFTWARE FLOWCHART ================= -->')
    xml.append(f'      <packagedElement xmi:type="uml:Package" xmi:id="EAID_PKG_06_FLOWCHART" name="06. Software Flowchart &amp; Procedural Logic" visibility="public">')
    xml.append('        <packagedElement xmi:type="uml:Activity" xmi:id="EAID_FC_MAIN" name="Flowchart Logika Perangkat Lunak Helpdesk GTT" visibility="public">')
    fc_nodes = [
        ("Start", "InitialNode"),
        ("Input Email & Password Pengguna", "OpaqueAction"),
        ("Kredensial Sesuai Hash Bcrypt Database?", "DecisionNode"),
        ("Otorisasi Peran RBAC (ADMIN atau ENGINEER)", "OpaqueAction"),
        ("Pilih Menu Transaksi Helpdesk", "DecisionNode"),
        ("Input Data Tiket Baru & Hitung SLA Sesuai Matrix PKS", "OpaqueAction"),
        ("Auto-Penomoran TICK-YYYYMMDD-XXXX & Notifikasi Email", "OpaqueAction"),
        ("Teknisi Buka Halaman Tiket & Ubah Status IN_PROGRESS", "OpaqueAction"),
        ("Troubleshooting & Pencatatan Milestone Berjenjang", "OpaqueAction"),
        ("Ada Kendala Suku Cadang Inden / Ketergantungan Eksternal?", "DecisionNode"),
        ("Freeze SLA Timer & Catat Timestamp Log Pembekuan", "OpaqueAction"),
        ("Resume Timer & Akumulasi Durasi Terjeda", "OpaqueAction"),
        ("Input Formulir Resolusi (Root Cause, Solusi Permanen)", "OpaqueAction"),
        ("Ubah Status RESOLVED, Kunci Durasi, & Kirim Link Konfirmasi", "OpaqueAction"),
        ("Customer Verifikasi Solusi via Magic Link & Status CLOSED", "OpaqueAction"),
        ("End", "ActivityFinalNode")
    ]
    for fn_idx, (fn_name, fn_type) in enumerate(fc_nodes):
        xml.append(f'          <node xmi:type="uml:{fn_type}" xmi:id="EAID_FCNODE_{fn_idx+1}" name="{esc(fn_name)}"/>')
    xml.append('        </packagedElement>')
    xml.append('      </packagedElement>')

    xml.append('    </packagedElement>')
    xml.append('  </uml:Model>')
    xml.append('</xmi:XMI>')

    return "\n".join(xml)

def generate_ea_xmi():
    xmi_content = build_xmi_content()
    xml_path = os.path.join(ea_dir, "Enterprise_Architect_Helpdesk_GTT.xml")
    xmi_path = os.path.join(ea_dir, "Enterprise_Architect_Helpdesk_GTT.xmi")

    with open(xml_path, "w", encoding="utf-8") as f:
        f.write(xmi_content)
    print(f"[OK] Generated: {xml_path} ({len(xmi_content)} bytes)")

    with open(xmi_path, "w", encoding="utf-8") as f:
        f.write(xmi_content)
    print(f"[OK] Generated: {xmi_path} ({len(xmi_content)} bytes)")

if __name__ == "__main__":
    generate_ea_xmi()
