"""
Script untuk memperbarui Enterprise_Architect_Helpdesk_GTT.xmi dan .xml
dengan Model UML Terkini:
1. 17 Use Cases (Persis Diagram EA 16)
2. 4 Aktor (Admin, Customer, IT Engineer, Universal SMTP Gateway)
3. 19 Activity Diagrams (2 Makro + 17 Mikro 1:1)
4. 17 Sequence Diagrams (1:1 dengan 17 Use Cases)
5. Class Diagram 3-Tier Arsitektur
6. 15 Relational Data Models (MySQL)
"""

import os
import uuid
import html
import shutil

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
docs_dir = os.path.join(base_dir, "docs")
ea_dir = os.path.join(docs_dir, "enterprise-architect")
brain_ea_dir = r"C:\Users\wizfi\.gemini\antigravity\brain\4754743c-bda6-4c0d-82ac-ea438e8b5fc6\enterprise-architect"

os.makedirs(ea_dir, exist_ok=True)
os.makedirs(brain_ea_dir, exist_ok=True)

def esc(text):
    if text is None:
        return ""
    return html.escape(str(text), quote=True)

def uid(prefix="EAID"):
    return f"{prefix}_{uuid.uuid4().hex.upper()}"

def build_complete_xmi():
    model_id = "EAID_MODEL_GTT_HELPDESK"
    pkg_root = "EAID_PKG_ROOT_HELPDESK"

    # 1. AKTOR (4 Aktor Resmi)
    actors = [
        ("EAID_ACT_ADMIN", "Admin / Helpdesk (Service Delivery Lead)"),
        ("EAID_ACT_CUST", "Customer / Klien (Tokenized Self-Service)"),
        ("EAID_ACT_ENG", "IT Support Engineer (Technical Specialist)"),
        ("EAID_ACT_SMTP", "Universal SMTP (Notification Gateway)")  # Secondary Actor
    ]

    # 2. 17 USE CASES (Identik dengan Gambar EA 16)
    use_cases = [
        ("EAID_UC_01", "UC-01: Login & Autentikasi RBAC", ["EAID_ACT_ADMIN", "EAID_ACT_ENG"]),
        ("EAID_UC_02", "UC-02: Kelola Pengguna & Hak Akses (Staff Engineer & Admin)", ["EAID_ACT_ADMIN"]),
        ("EAID_UC_03", "UC-03: Kelola Data Pelanggan & Kontak PIC Perusahaan", ["EAID_ACT_ADMIN"]),
        ("EAID_UC_04", "UC-04: Kelola Kebijakan & Matriks SLA (8x5 Gold / 24x7 Platinum)", ["EAID_ACT_ADMIN"]),
        ("EAID_UC_05", "UC-05: Pembuatan Tiket Insiden Baru & Auto Kalkulasi Tenggat SLA", ["EAID_ACT_ADMIN"]),
        ("EAID_UC_06", "UC-06: Penugasan Engineer Pelaksana & Eskalasi Multi-Tier Kasus", ["EAID_ACT_ADMIN"]),
        ("EAID_UC_07", "UC-07: Monitoring Dashboard SLA & Countdown Timer Real-time", ["EAID_ACT_ADMIN"]),
        ("EAID_UC_08", "UC-08: Verifikasi Hasil Perbaikan & Penutupan Tiket (Closing)", ["EAID_ACT_ADMIN"]),
        ("EAID_UC_09", "UC-09: Konfigurasi Universal SMTP Gateway & Kredensial Port", ["EAID_ACT_ADMIN"]),
        ("EAID_UC_10", "UC-10: Export Laporan Eksekutif SLA & Audit Trail Keamanan", ["EAID_ACT_ADMIN"]),
        ("EAID_UC_11", "UC-11: Monitoring Tiket Real-time via Secure Token Magic Link", ["EAID_ACT_CUST"]),
        ("EAID_UC_12", "UC-12: Verifikasi Hasil Perbaikan & Konfirmasi Selesai", ["EAID_ACT_CUST"]),
        ("EAID_UC_13", "UC-13: Update Milestone Penanganan dengan Progress % & Bukti Foto", ["EAID_ACT_ENG"]),
        ("EAID_UC_14", "UC-14: Manajemen Pause & Resume SLA Timer (Kendala Eksternal)", ["EAID_ACT_ENG"]),
        ("EAID_UC_15", "UC-15: Akses & Pengelolaan SOP Knowledge Base Runbook", ["EAID_ACT_ENG"]),
        ("EAID_UC_16", "UC-16: Penyelesaian Tiket (RCA & Solusi Permanen)", ["EAID_ACT_ENG"]),
        ("EAID_UC_17", "UC-17: Pengiriman Notifikasi Email Insiden & Peringatan SLA", ["EAID_ACT_SMTP"])
    ]

    # 3. 19 ACTIVITY DIAGRAMS (2 Makro + 17 Mikro 1:1)
    activities = [
        # Makro 1: Sistem Berjalan
        ("EAID_ACT_EXISTING", "Activity Diagram: Alur Sistem Berjalan (Existing Helpdesk Glotra)", [
            ("Start", "InitialNode"),
            ("Mengalami kendala operasional / permintaan bantuan IT", "OpaqueAction"),
            ("Menyampaikan keluhan via WhatsApp / Email / Telepon", "OpaqueAction"),
            ("Helpdesk menerima informasi keluhan dari user", "OpaqueAction"),
            ("Informasi Lengkap?", "DecisionNode"),
            ("Meminta informasi tambahan ke user", "OpaqueAction"),
            ("Melakukan analisa awal dan klasifikasi kendala", "OpaqueAction"),
            ("Bantuan Vendor OEM?", "DecisionNode"),
            ("Koordinasi dengan teknisi vendor third party external", "OpaqueAction"),
            ("Melakukan penanganan kendala teknis", "OpaqueAction"),
            ("Melakukan testing fungsi bersama user", "OpaqueAction"),
            ("Kendala Selesai?", "DecisionNode"),
            ("Memberikan informasi bahwa kendala sudah selesai", "OpaqueAction"),
            ("Mencatat case yang sudah selesai ke file Excel manual", "OpaqueAction"),
            ("Mengisi detail case (tanggal, user, kategori, solusi)", "OpaqueAction"),
            ("Menyimpan file Excel sebagai dokumentasi helpdesk", "OpaqueAction"),
            ("End", "ActivityFinalNode")
        ]),

        # Makro 2: Sistem Usulan (5 Swimlanes)
        ("EAID_ACT_USULAN", "Activity Diagram: Alur Operasional Sistem Usulan Terintegrasi (5 Swimlanes)", [
            ("Start", "InitialNode"),
            ("Customer PIC Melaporkan Insiden IT via Web Portal, Email, atau Hotline", "OpaqueAction"),
            ("Admin Verifikasi Profil Klien, Kontrak SLA & Kontak PIC", "OpaqueAction"),
            ("Input Tiket Baru & Opsi Kirim Email Notifikasi (Toggle)", "OpaqueAction"),
            ("Sistem Generate Nomor Tiket Unik, Hitung SLA & Tokenize Link", "OpaqueAction"),
            ("Dispatch Penugasan Tiket ke IT Support Engineer Bertugas", "OpaqueAction"),
            ("Mulai Penanganan (IN_PROGRESS), Stop SLA Respon & Buka SOP KB", "OpaqueAction"),
            ("Update Milestone Progres % & Upload Foto Bukti Pengerjaan", "OpaqueAction"),
            ("Pause SLA (Kendala Eksternal)?", "DecisionNode"),
            ("SLA Freeze: Bekukan Countdown Timer, Simpan Alasan di Tiket", "OpaqueAction"),
            ("Resume SLA Penanganan Kasus", "OpaqueAction"),
            ("Eskalasi Vendor OEM?", "DecisionNode"),
            ("Buka Case Dukungan Vendor, Proses RMA Penggantian Suku Cadang", "OpaqueAction"),
            ("Input Root Cause Analysis (RCA) & Solusi Permanen Perbaikan", "OpaqueAction"),
            ("Status Tiket = RESOLVED, Kunci Durasi SLA Resolusi", "OpaqueAction"),
            ("Buka Link Tracking Ber-token, Verifikasi Layanan & Konfirmasi Selesai", "OpaqueAction"),
            ("Admin Verifikasi Hasil Perbaikan & Penutupan Tiket (CLOSED)", "OpaqueAction"),
            ("End", "ActivityFinalNode")
        ]),

        # 17 Mikro Activity Diagrams
        ("EAID_ACT_01_LOGIN", "Activity Diagram: 01. Login & Autentikasi RBAC", [
            ("Start", "InitialNode"),
            ("Buka Halaman Web Helpdesk & Input Kredensial", "OpaqueAction"),
            ("Validasi Format Email & Kelengkapan Form", "OpaqueAction"),
            ("Form Valid?", "DecisionNode"),
            ("POST /api/auth/login", "OpaqueAction"),
            ("Cari User Aktif di DB & Bandingkan Hash Bcrypt", "OpaqueAction"),
            ("Autentik?", "DecisionNode"),
            ("Generate JWT Token & Return User Role", "OpaqueAction"),
            ("Simpan JWT di Pinia Store & Redirect Role", "OpaqueAction"),
            ("Menerima Tampilan Dashboard Sistem Sesuai Role", "OpaqueAction"),
            ("End", "ActivityFinalNode")
        ]),

        ("EAID_ACT_02_USER", "Activity Diagram: 02. Kelola Pengguna & Hak Akses (Staff Users)", [
            ("Start", "InitialNode"),
            ("Buka Menu Kelola Pengguna & Klik Tambah Pengguna", "OpaqueAction"),
            ("Input Nama, Email, Password, No Telp & Role (ADMIN/ENGINEER)", "OpaqueAction"),
            ("Validasi Format Email & Kelengkapan Form", "OpaqueAction"),
            ("Cek Duplikasi Email di Database", "OpaqueAction"),
            ("Email Unik?", "DecisionNode"),
            ("Hash Password (Bcrypt Salt 10) & INSERT INTO users", "OpaqueAction"),
            ("Tampilkan Toast Sukses & Perbarui Tabel Pengguna", "OpaqueAction"),
            ("Akun Aktif & Siap Digunakan Sesuai Hak Akses Role", "OpaqueAction"),
            ("End", "ActivityFinalNode")
        ]),

        ("EAID_ACT_03_CUSTOMER", "Activity Diagram: 03. Kelola Data Pelanggan & Kontak PIC Perusahaan", [
            ("Start", "InitialNode"),
            ("Buka Menu Master Pelanggan & Klik Registrasi Mitra Baru", "OpaqueAction"),
            ("Input Profil Perusahaan, Alamat, Kontrak & Multi Kontak PIC", "OpaqueAction"),
            ("Validasi Format Email PIC & Kelengkapan Atribut Wajib", "OpaqueAction"),
            ("POST /api/customers (Kirim Payload Registrasi)", "OpaqueAction"),
            ("Cek Keunikan Perusahaan & Simpan ke Tabel customers", "OpaqueAction"),
            ("Simpan Daftar PIC Narahubung ke Tabel customer_pics (1:N)", "OpaqueAction"),
            ("Tampilkan Modal Sukses & Render Direktori Pelanggan Aktif", "OpaqueAction"),
            ("End", "ActivityFinalNode")
        ]),

        ("EAID_ACT_04_SLA_POLICY", "Activity Diagram: 04. Kelola Kebijakan & Matriks SLA (8x5 Gold / 24x7 Platinum)", [
            ("Start", "InitialNode"),
            ("Buka Menu Pengaturan Matriks SLA & Pilih Paket (8x5 / 24x7)", "OpaqueAction"),
            ("Tentukan Target Waktu Respon & Resolusi per Severity (P1, P2, P3)", "OpaqueAction"),
            ("Validasi Aturan Jam Kerja Operasional & Hari Libur", "OpaqueAction"),
            ("PUT /api/sla-policies/:tierId (Kirim Pembaharuan Matriks)", "OpaqueAction"),
            ("Perbarui Data di sla_policies & Kalkulasi Ulang Baseline", "OpaqueAction"),
            ("Catat Perubahan Parameter di Tabel Audit Log Keamanan", "OpaqueAction"),
            ("Tampilkan Toast Matriks Diperbarui & Render Kebijakan SLA Aktif", "OpaqueAction"),
            ("End", "ActivityFinalNode")
        ]),

        ("EAID_ACT_05_CREATE_TICKET", "Activity Diagram: 05. Pembuatan Tiket Insiden Baru & Auto Kalkulasi Tenggat SLA", [
            ("Start", "InitialNode"),
            ("Pilih Pelanggan, Kontak PIC, Kategori Gangguan & Severity", "OpaqueAction"),
            ("Input Judul, Deskripsi Masalah, Lampiran & Toggle Notifikasi", "OpaqueAction"),
            ("Validasi Kelengkapan Data & Verifikasi Sisa Kuota Tiket", "OpaqueAction"),
            ("Sisa Kuota Tersedia?", "DecisionNode"),
            ("POST /api/tickets (Kirim Payload Registrasi Kasus)", "OpaqueAction"),
            ("Generate Nomor TICK-YYYYMMDD-XXXX & Enkripsi Magic Link Token", "OpaqueAction"),
            ("Hitung Batas SLA Respon/Resolusi (Berdasarkan Jam Kerja Kontrak)", "OpaqueAction"),
            ("INSERT INTO tickets & Potong Sisa Kuota Tiket Mitra (Balance - 1)", "OpaqueAction"),
            ("Redirect ke Halaman Detail Tiket & Timer SLA Berjalan Aktif", "OpaqueAction"),
            ("End", "ActivityFinalNode")
        ]),

        ("EAID_ACT_06_DISPATCH", "Activity Diagram: 06. Penugasan Engineer Pelaksana & Eskalasi Multi-Tier Kasus", [
            ("Start", "InitialNode"),
            ("Buka Antrean Tiket Terbuka & Tinjau Severity Insiden", "OpaqueAction"),
            ("Pilih IT Support Engineer Sesuai Spesialisasi & Beban Kerja", "OpaqueAction"),
            ("PUT /api/tickets/:id/assign (Kirim Permintaan Dispatch)", "OpaqueAction"),
            ("UPDATE tickets SET assignedToId, status = 'ASSIGNED'", "OpaqueAction"),
            ("INSERT INTO ticket_milestones (Catat Log Penugasan Engineer)", "OpaqueAction"),
            ("Tampilkan Toast Sukses & Update Badge Status ASSIGNED", "OpaqueAction"),
            ("Engineer Menerima Tugas Insiden di Daftar Pekerjaan", "OpaqueAction"),
            ("End", "ActivityFinalNode")
        ]),

        ("EAID_ACT_07_DASHBOARD", "Activity Diagram: 07. Monitoring Dashboard SLA & Countdown Timer Real-time", [
            ("Start", "InitialNode"),
            ("Akses Halaman Dashboard Utama Monitoring SLA 24x7", "OpaqueAction"),
            ("Request Metrik Agregasi SLA: GET /api/dashboard/sla-metrics", "OpaqueAction"),
            ("Query Tiket Aktif Berjalan (SELECT WHERE status != 'CLOSED')", "OpaqueAction"),
            ("Hitung Sisa Waktu SLA, Durasi Terjeda & Persentase Kepatuhan %", "OpaqueAction"),
            ("Render Metrik KPI, Donut Chart & Inisialisasi Countdown Timer", "OpaqueAction"),
            ("Background Interval Polling Tiap Detik (Deteksi Sisa &lt; 1 Jam)", "OpaqueAction"),
            ("Sisa Waktu &lt; 1 Jam?", "DecisionNode"),
            ("Tampilkan Visual Alarm: Badge Kuning / Merah", "OpaqueAction"),
            ("Tampilkan Visual Normal: Badge Hijau Terkendali", "OpaqueAction"),
            ("Admin Memantau Kesehatan SLA Secara Real-time Tanpa Reload", "OpaqueAction"),
            ("End", "ActivityFinalNode")
        ]),

        ("EAID_ACT_08_CLOSING", "Activity Diagram: 08. Verifikasi Hasil Perbaikan & Penutupan Tiket (Closing)", [
            ("Start", "InitialNode"),
            ("Buka Detail Tiket Status RESOLVED & Tinjau Bukti Foto / RCA", "OpaqueAction"),
            ("Verifikasi Pemulihan Layanan Klien & Cek Konfirmasi Narahubung", "OpaqueAction"),
            ("Hasil Verifikasi Sesuai?", "DecisionNode"),
            ("Klik Tombol Tutup Tiket: PUT /api/tickets/:id/close", "OpaqueAction"),
            ("UPDATE tickets SET status = 'CLOSED', closedAt = NOW()", "OpaqueAction"),
            ("INSERT INTO audit_logs (Rekam Closing Tiket oleh Admin)", "OpaqueAction"),
            ("Perbarui Badge Menjadi CLOSED & Nonaktifkan Kontrol Pengerjaan", "OpaqueAction"),
            ("Tiket Resmi Selesai Ditutup & Riwayat Terkunci Permanen", "OpaqueAction"),
            ("End", "ActivityFinalNode")
        ]),

        ("EAID_ACT_09_SMTP", "Activity Diagram: 09. Konfigurasi Universal SMTP Gateway & Kredensial Port", [
            ("Start", "InitialNode"),
            ("Buka Menu Pengaturan Email & Tab Universal SMTP Gateway", "OpaqueAction"),
            ("Input SMTP Host, Port (587/465 TLS), Username, Password & Sender", "OpaqueAction"),
            ("POST /api/settings/smtp/test (Kirim Uji Handshake)", "OpaqueAction"),
            ("Inisialisasi Nodemailer Transporter & Lakukan TCP Handshake TLS", "OpaqueAction"),
            ("Handshake Berhasil (250 OK)?", "DecisionNode"),
            ("Tampilkan Pesan Error: Kredensial / Port Ditolak", "OpaqueAction"),
            ("Tampilkan Indikator Verified Hijau & Aktifkan Tombol Simpan", "OpaqueAction"),
            ("Klik Simpan: Konfigurasi Terenkripsi Disimpan di Database", "OpaqueAction"),
            ("Gateway SMTP Aktif Siap Kirim Email Notifikasi Insiden", "OpaqueAction"),
            ("End", "ActivityFinalNode")
        ]),

        ("EAID_ACT_10_REPORT", "Activity Diagram: 10. Export Laporan Eksekutif SLA & Audit Trail Keamanan", [
            ("Start", "InitialNode"),
            ("Buka Menu Laporan Eksekutif & Tinjau Ringkasan Performa SLA", "OpaqueAction"),
            ("Pilih Periode Tanggal, Filter Pelanggan & Format Berkas (.XLSX)", "OpaqueAction"),
            ("GET /api/reports/tickets/export (Kirim Request Unduh Dokumen)", "OpaqueAction"),
            ("Query Tiket, Durasi Resolusi SLA, Milestone & Log Perubahan", "OpaqueAction"),
            ("Bangun Spreadsheet Buffer Excel: Header, Formula & Metrik KPI", "OpaqueAction"),
            ("Catat Aktivitas Ekspor Dokumen ke Tabel audit_logs Sistem", "OpaqueAction"),
            ("Terima Stream Binary & Trigger Download Otomatis Browser", "OpaqueAction"),
            ("File Laporan Terunduh di Komputer, Siap Dipakai Evaluasi Manajemen", "OpaqueAction"),
            ("End", "ActivityFinalNode")
        ]),

        ("EAID_ACT_11_TRACKING", "Activity Diagram: 11. Monitoring Tiket Real-time via Secure Token Magic Link", [
            ("Start", "InitialNode"),
            ("Buka Tautan Tracking Magic Link dari Email / Chat WA", "OpaqueAction"),
            ("Ekstrak Token Kriptografis 128-bit dari Parameter URL (/track/:token)", "OpaqueAction"),
            ("Validasi Token Anti-IDOR: SELECT * WHERE trackingToken = :tok", "OpaqueAction"),
            ("Token Valid & Ditemukan?", "DecisionNode"),
            ("Tampilkan Halaman Error: Tautan Kadaluarsa / Tidak Ditemukan", "OpaqueAction"),
            ("Sanitasi Payload Data Publik: Tiket, Target SLA & Milestones", "OpaqueAction"),
            ("Render Linimasa Progres, Foto Bukti & Live Countdown Timer SLA", "OpaqueAction"),
            ("Customer Memantau Status Insiden Mandiri Tanpa Perlu Login", "OpaqueAction"),
            ("End", "ActivityFinalNode")
        ]),

        ("EAID_ACT_12_CONFIRM", "Activity Diagram: 12. Verifikasi Hasil Perbaikan & Konfirmasi Selesai", [
            ("Start", "InitialNode"),
            ("Buka Portal Pelacakan Mandiri & Periksa Status Tiket = RESOLVED", "OpaqueAction"),
            ("Lakukan Pengujian Fungsi Layanan Bersama Tim Internal", "OpaqueAction"),
            ("Layanan Pulih Normal?", "DecisionNode"),
            ("Klik Tombol 'Konfirmasi Selesai': PUT /api/tickets/track/:token/confirm", "OpaqueAction"),
            ("UPDATE tickets SET customerConfirmed=1, confirmedAt = NOW()", "OpaqueAction"),
            ("Catat Konfirmasi Penyelesaian di Tabel ticket_milestones", "OpaqueAction"),
            ("Tampilkan Modal Apresiasi & Render Badge 'Layanan Terverifikasi'", "OpaqueAction"),
            ("Klien Menerima Konfirmasi Penyelesaian Insiden IT", "OpaqueAction"),
            ("End", "ActivityFinalNode")
        ]),

        ("EAID_ACT_13_MILESTONE", "Activity Diagram: 13. Update Milestone Penanganan dengan Progress % & Bukti Foto", [
            ("Start", "InitialNode"),
            ("Buka Halaman Detail Tiket & Pilih Tambah Milestone", "OpaqueAction"),
            ("Input Persentase Progres (0-100%), Catatan & Pilih Foto Bukti", "OpaqueAction"),
            ("Kompresi Foto Otomatis di Browser (&lt;400KB Canvas API)", "OpaqueAction"),
            ("POST /api/tickets/:id/milestones (Kirim Multipart FormData)", "OpaqueAction"),
            ("Simpan Berkas Gambar ke Disk Fisik Storage Server (Multer)", "OpaqueAction"),
            ("INSERT INTO ticket_milestones (progressPercent, notes, proofFile)", "OpaqueAction"),
            ("Update Bar Progres Milestone & Render Foto Bukti Baru di Linimasa", "OpaqueAction"),
            ("Milestone Tersimpan & Siap Ditinjau Admin dan Pelanggan", "OpaqueAction"),
            ("End", "ActivityFinalNode")
        ]),

        ("EAID_ACT_14_PAUSE_RESUME", "Activity Diagram: 14. Manajemen Pause & Resume SLA Timer (Kendala Eksternal)", [
            ("Start", "InitialNode"),
            ("Menemukan Kendala di Luar Kendali (Part Indent / Menunggu Klien)", "OpaqueAction"),
            ("Klik Tombol 'Pause SLA' & Pilih Alasan Hold yang Valid", "OpaqueAction"),
            ("POST /api/tickets/:id/pause-sla (Kirim Permintaan Pembekuan)", "OpaqueAction"),
            ("UPDATE tickets SET isPaused=1 & Catat Timestamp di sla_hold_logs", "OpaqueAction"),
            ("Render Badge 'SLA PAUSED' Kuning & Hentikan Countdown Timer", "OpaqueAction"),
            ("Tunggu Kendala Eksternal Teratasi & Part Selesai Tiba", "OpaqueAction"),
            ("Klik Tombol 'Resume SLA' untuk Melanjutkan Pengerjaan", "OpaqueAction"),
            ("POST /api/tickets/:id/resume-sla (Kirim Pemulihan Timer)", "OpaqueAction"),
            ("Hitung Durasi Terjeda & UPDATE totalPausedDurationSec, isPaused=0", "OpaqueAction"),
            ("Aktifkan Kembali Countdown Timer & Status IN_PROGRESS Normal", "OpaqueAction"),
            ("End", "ActivityFinalNode")
        ]),

        ("EAID_ACT_15_KB", "Activity Diagram: 15. Akses & Pengelolaan SOP Knowledge Base Runbook", [
            ("Start", "InitialNode"),
            ("Buka Menu Pustaka Knowledge Base & Masukkan Kata Kunci Gangguan", "OpaqueAction"),
            ("GET /api/knowledge-base?search=... (Request Pencarian Solusi)", "OpaqueAction"),
            ("Query Tabel knowledge_base (Fulltext Search Judul & Root Cause)", "OpaqueAction"),
            ("Artikel SOP Ditemukan?", "DecisionNode"),
            ("Terapkan Prosedur Runbook untuk Mempercepat Troubleshooting", "OpaqueAction"),
            ("Buka Form Publikasi SOP Baru: Input Judul, Gejala & Dokumen", "OpaqueAction"),
            ("Kirim Form: POST /api/knowledge-base (Simpan Record & Berkas)", "OpaqueAction"),
            ("SOP Baru Berhasil Dipublikasikan & Siap Jadi Referensi Tim", "OpaqueAction"),
            ("End", "ActivityFinalNode")
        ]),

        ("EAID_ACT_16_RESOLVE", "Activity Diagram: 16. Penyelesaian Tiket (RCA & Solusi Permanen)", [
            ("Start", "InitialNode"),
            ("Selesaikan Pekerjaan Lapangan & Buka Form Resolusi Insiden", "OpaqueAction"),
            ("Input Root Cause Analysis (RCA), Solusi Permanen & Preventif", "OpaqueAction"),
            ("PUT /api/tickets/:id/resolve (Validasi & Kirim Resolusi)", "OpaqueAction"),
            ("Kunci Durasi Waktu Resolusi SLA & Hitung Selisih Kepatuhan", "OpaqueAction"),
            ("UPDATE tickets SET status = 'RESOLVED', resolvedAt = NOW()", "OpaqueAction"),
            ("Trigger Event Notifikasi Tiket Selesai ke Email Klien Pelapor", "OpaqueAction"),
            ("Render Badge Status RESOLVED & Notifikasi SLA Achieved", "OpaqueAction"),
            ("Tiket Teratasi & Menunggu Verifikasi Akhir Closing Admin", "OpaqueAction"),
            ("End", "ActivityFinalNode")
        ]),

        ("EAID_ACT_17_EMAIL_NOTIF", "Activity Diagram: 17. Pengiriman Notifikasi Email Insiden & Peringatan SLA", [
            ("Start", "InitialNode"),
            ("Event Terpicu: Tiket Baru Terbit / SLA Near-Breach / Tiket Resolved", "OpaqueAction"),
            ("Evaluasi Konfigurasi Toggle Email (sendEmailNotification == true)", "OpaqueAction"),
            ("Toggle Email Aktif?", "DecisionNode"),
            ("Abaikan Pengiriman Email & Lanjutkan Siklus Sistem", "OpaqueAction"),
            ("Susun Template Email Responsif HTML & Tautkan Magic Link", "OpaqueAction"),
            ("Panggil Method transporter.sendMail via Port 587/465 TLS", "OpaqueAction"),
            ("Terima Payload SMTP & Eksekusi TCP Handshake TLS", "OpaqueAction"),
            ("Handshake SMTP Berhasil (250 OK)?", "DecisionNode"),
            ("Catat Kegagalan di Log Sistem Tanpa Membatalkan Tiket", "OpaqueAction"),
            ("Email Notifikasi Berhasil Masuk ke Inbox Pelanggan", "OpaqueAction"),
            ("End", "ActivityFinalNode")
        ]),
    ]

    # 4. 17 SEQUENCE DIAGRAMS (1:1 dengan 17 Use Cases)
    sequences = [
        ("EAID_SEQ_01_LOGIN", "Sequence Diagram: 01. Login & Autentikasi RBAC", [
            ("User (Admin / Eng)", "Actor"),
            (":LoginView (Vue 3)", "Boundary"),
            (":AuthController", "Control"),
            (":AuthService", "Control"),
            (":Database (MySQL)", "Entity")
        ], [
            ("1: Input email & password", "User (Admin / Eng)", ":LoginView (Vue 3)"),
            ("2: POST /api/auth/login", ":LoginView (Vue 3)", ":AuthController"),
            ("3: authenticateUser(email, pass)", ":AuthController", ":AuthService"),
            ("4: SELECT * FROM users WHERE email = :email", ":AuthService", ":Database (MySQL)"),
            ("5: Return userRecord (passwordHash, role)", ":Database (MySQL)", ":AuthService"),
            ("6: bcrypt.compare() & jwt.sign()", ":AuthService", ":AuthService"),
            ("7: HTTP 200 OK { token, role, user }", ":AuthController", ":LoginView (Vue 3)"),
            ("8: Render Dashboard Sesuai Role RBAC", ":LoginView (Vue 3)", "User (Admin / Eng)")
        ]),

        ("EAID_SEQ_02_USER", "Sequence Diagram: 02. Kelola Pengguna & Hak Akses (Staff Users)", [
            ("Admin Helpdesk", "Actor"),
            (":UsersManagementView", "Boundary"),
            (":UserController", "Control"),
            (":BcryptService", "Control"),
            (":Database (MySQL)", "Entity")
        ], [
            ("1: Isi form pengguna & tentukan Role", "Admin Helpdesk", ":UsersManagementView"),
            ("2: POST /api/users", ":UsersManagementView", ":UserController"),
            ("3: findUnique({ where: { email } })", ":UserController", ":Database (MySQL)"),
            ("4: Return null (Email Unik)", ":Database (MySQL)", ":UserController"),
            ("5: hashPassword(rawPassword, salt=10)", ":UserController", ":BcryptService"),
            ("6: Return hashedPassword ($2a$10$...)", ":BcryptService", ":UserController"),
            ("7: INSERT INTO users", ":UserController", ":Database (MySQL)"),
            ("8: HTTP 201 Created { success: true, user }", ":UserController", ":UsersManagementView"),
            ("9: Tampilkan Toast Sukses & Refresh Tabel", ":UsersManagementView", "Admin Helpdesk")
        ]),

        ("EAID_SEQ_03_CUSTOMER", "Sequence Diagram: 03. Kelola Data Pelanggan & Kontak PIC Perusahaan", [
            ("Admin Helpdesk", "Actor"),
            (":CustomersView", "Boundary"),
            (":CustomerController", "Control"),
            (":CustomerService", "Control"),
            (":Database (MySQL)", "Entity")
        ], [
            ("1: Isi profil perusahaan klien & kontak PIC", "Admin Helpdesk", ":CustomersView"),
            ("2: POST /api/customers { name, address, slaTier, pics }", ":CustomersView", ":CustomerController"),
            ("3: createCustomerWithPics(payload)", ":CustomerController", ":CustomerService"),
            ("4: INSERT INTO customers", ":CustomerService", ":Database (MySQL)"),
            ("5: INSERT INTO customer_pics (1:N)", ":CustomerService", ":Database (MySQL)"),
            ("6: Return full customer entity with PIC relations", ":CustomerService", ":CustomerController"),
            ("7: HTTP 201 Created { customer, pics }", ":CustomerController", ":CustomersView"),
            ("8: Tampilkan Toast Sukses & Render Profil Mitra", ":CustomersView", "Admin Helpdesk")
        ]),

        ("EAID_SEQ_04_SLA_POLICY", "Sequence Diagram: 04. Kelola Kebijakan & Matriks SLA (8x5 Gold / 24x7 Platinum)", [
            ("Admin Helpdesk", "Actor"),
            (":SlaPolicyView", "Boundary"),
            (":SlaController", "Control"),
            (":SlaService", "Control"),
            (":Database (MySQL)", "Entity")
        ], [
            ("1: Pilih SLA Tier & tentukan batas target respon/resolusi", "Admin Helpdesk", ":SlaPolicyView"),
            ("2: PUT /api/sla-policies/:tierId { limits }", ":SlaPolicyView", ":SlaController"),
            ("3: updatePolicyMatrix(tierId, limits)", ":SlaController", ":SlaService"),
            ("4: UPDATE sla_policies SET responseHours, resolutionHours", ":SlaService", ":Database (MySQL)"),
            ("5: INSERT INTO audit_logs ('SLA_POLICY_UPDATED')", ":SlaService", ":Database (MySQL)"),
            ("6: HTTP 200 OK { policy: updatedPolicyRecord }", ":SlaController", ":SlaPolicyView"),
            ("7: Render Matriks SLA Aktif & Toast Disimpan", ":SlaPolicyView", "Admin Helpdesk")
        ]),

        ("EAID_SEQ_05_CREATE_TICKET", "Sequence Diagram: 05. Pembuatan Tiket Insiden Baru & Auto Kalkulasi Tenggat SLA", [
            ("Admin Helpdesk", "Actor"),
            (":CreateTicketView", "Boundary"),
            (":TicketController", "Control"),
            (":SlaCalculator", "Control"),
            (":Database (MySQL)", "Entity")
        ], [
            ("1: Input insiden, pilih customer, severity & deskripsi", "Admin Helpdesk", ":CreateTicketView"),
            ("2: POST /api/tickets { customerId, severity, title }", ":CreateTicketView", ":TicketController"),
            ("3: SELECT quotaRemaining, slaTier FROM customers", ":TicketController", ":Database (MySQL)"),
            ("4: calculateSlaDeadlines(slaTier, severity)", ":TicketController", ":SlaCalculator"),
            ("5: Return { responseDeadline, resolutionDeadline }", ":SlaCalculator", ":TicketController"),
            ("6: INSERT INTO tickets & UPDATE customers SET quota -= 1", ":TicketController", ":Database (MySQL)"),
            ("7: HTTP 201 Created { ticketId, ticketNumber }", ":TicketController", ":CreateTicketView"),
            ("8: Redirect ke Detail Tiket & Toast 'Tiket Diterbitkan'", ":CreateTicketView", "Admin Helpdesk")
        ]),

        ("EAID_SEQ_06_DISPATCH", "Sequence Diagram: 06. Penugasan Engineer Pelaksana & Eskalasi Multi-Tier Kasus", [
            ("Admin Helpdesk", "Actor"),
            (":TicketDetailView", "Boundary"),
            (":TicketController", "Control"),
            (":TicketService", "Control"),
            (":Database (MySQL)", "Entity")
        ], [
            ("1: Pilih IT Support Engineer & klik 'Tugaskan'", "Admin Helpdesk", ":TicketDetailView"),
            ("2: PUT /api/tickets/:id/assign { engineerId }", ":TicketDetailView", ":TicketController"),
            ("3: assignEngineerToTicket(ticketId, engineerId)", ":TicketController", ":TicketService"),
            ("4: UPDATE tickets SET assignedToId, status='ASSIGNED'", ":TicketService", ":Database (MySQL)"),
            ("5: INSERT INTO ticket_milestones (log dispatch)", ":TicketService", ":Database (MySQL)"),
            ("6: HTTP 200 OK { success: true, ticket }", ":TicketController", ":TicketDetailView"),
            ("7: Render Badge ASSIGNED & Toast 'Teknisi Ditugaskan'", ":TicketDetailView", "Admin Helpdesk")
        ]),

        ("EAID_SEQ_07_DASHBOARD", "Sequence Diagram: 07. Monitoring Dashboard SLA & Countdown Timer Real-time", [
            ("Admin Helpdesk", "Actor"),
            (":DashboardView (SPA)", "Boundary"),
            (":DashboardController", "Control"),
            (":SlaService", "Control"),
            (":Database (MySQL)", "Entity")
        ], [
            ("1: Akses halaman dashboard utama Helpdesk SLA", "Admin Helpdesk", ":DashboardView (SPA)"),
            ("2: GET /api/dashboard/sla-metrics", ":DashboardView (SPA)", ":DashboardController"),
            ("3: getAggregatedMetricsAndActiveTickets()", ":DashboardController", ":SlaService"),
            ("4: SELECT * FROM tickets WHERE status != 'CLOSED'", ":SlaService", ":Database (MySQL)"),
            ("5: computeRemainingSlaAndComplianceRate()", ":SlaService", ":SlaService"),
            ("6: HTTP 200 OK (SLA Summary Metrics JSON)", ":DashboardController", ":DashboardView (SPA)"),
            ("7: Tampilkan Dashboard Visual (Badge Alarm &lt; 1 Jam)", ":DashboardView (SPA)", "Admin Helpdesk")
        ]),

        ("EAID_SEQ_08_CLOSING", "Sequence Diagram: 08. Verifikasi Hasil Perbaikan & Penutupan Tiket (Closing)", [
            ("Admin Helpdesk", "Actor"),
            (":TicketDetailView", "Boundary"),
            (":TicketController", "Control"),
            (":TicketService", "Control"),
            (":Database (MySQL)", "Entity")
        ], [
            ("1: Review bukti perbaikan & klik 'Tutup Tiket'", "Admin Helpdesk", ":TicketDetailView"),
            ("2: PUT /api/tickets/:id/close", ":TicketDetailView", ":TicketController"),
            ("3: executeTicketClosing(ticketId, adminId)", ":TicketController", ":TicketService"),
            ("4: UPDATE tickets SET status = 'CLOSED', closedAt = NOW()", ":TicketService", ":Database (MySQL)"),
            ("5: INSERT INTO audit_logs ('TICKET_CLOSED')", ":TicketService", ":Database (MySQL)"),
            ("6: HTTP 200 OK (Tiket Resmi Ditutup)", ":TicketController", ":TicketDetailView"),
            ("7: Kunci Form Tiket Permanen & Tampilkan Badge CLOSED", ":TicketDetailView", "Admin Helpdesk")
        ]),

        ("EAID_SEQ_09_SMTP", "Sequence Diagram: 09. Konfigurasi Universal SMTP Gateway & Kredensial Port", [
            ("Admin Helpdesk", "Actor"),
            (":SettingsView (Vue)", "Boundary"),
            (":MailController", "Control"),
            (":NodemailerService", "Control"),
            (":UniversalSmtpServer", "Entity")
        ], [
            ("1: Input Host, Port (587 TLS), User & klik 'Test'", "Admin Helpdesk", ":SettingsView (Vue)"),
            ("2: POST /api/settings/smtp/test", ":SettingsView (Vue)", ":MailController"),
            ("3: verifyConnection(smtpConfig)", ":MailController", ":NodemailerService"),
            ("4: TCP Handshake & AUTH LOGIN (Port 587 STARTTLS)", ":NodemailerService", ":UniversalSmtpServer"),
            ("5: 250 OK / 235 Authentication Successful", ":UniversalSmtpServer", ":NodemailerService"),
            ("6: HTTP 200 OK (Indikator Verified Hijau)", ":MailController", ":SettingsView (Vue)"),
            ("7: PUT /api/settings/smtp (Save Settings)", ":SettingsView (Vue)", ":MailController"),
            ("8: Tampilkan Toast 'Gateway SMTP Aktif Siap Blast Email'", ":SettingsView (Vue)", "Admin Helpdesk")
        ]),

        ("EAID_SEQ_10_REPORT", "Sequence Diagram: 10. Export Laporan Eksekutif SLA & Audit Trail Keamanan", [
            ("Admin Helpdesk", "Actor"),
            (":ReportsView (Vue)", "Boundary"),
            (":ReportController", "Control"),
            (":ReportingEngine", "Control"),
            (":Database (MySQL)", "Entity")
        ], [
            ("1: Pilih Rentang Tanggal, Filter Pelanggan & Format XLSX", "Admin Helpdesk", ":ReportsView (Vue)"),
            ("2: GET /api/reports/tickets/export?params", ":ReportsView (Vue)", ":ReportController"),
            ("3: generateExcelReport(filters)", ":ReportController", ":ReportingEngine"),
            ("4: SELECT tickets JOIN milestones JOIN customers", ":ReportingEngine", ":Database (MySQL)"),
            ("5: INSERT INTO audit_logs ('EXPORT_SLA_REPORT')", ":ReportingEngine", ":Database (MySQL)"),
            ("6: Stream binary (Content-Disposition: attachment)", ":ReportController", ":ReportsView (Vue)"),
            ("7: Berkas Laporan Eksekutif Terunduh Otomatis", ":ReportsView (Vue)", "Admin Helpdesk")
        ]),

        ("EAID_SEQ_11_TRACKING", "Sequence Diagram: 11. Monitoring Tiket Real-time via Secure Token Magic Link", [
            ("Customer PIC", "Actor"),
            (":PublicTrackView", "Boundary"),
            (":PublicTrackController", "Control"),
            (":TicketService", "Control"),
            (":Database (MySQL)", "Entity")
        ], [
            ("1: Klik tautan Magic Link publik (/track/:token)", "Customer PIC", ":PublicTrackView"),
            ("2: GET /api/tickets/track/:token", ":PublicTrackView", ":PublicTrackController"),
            ("3: getTicketByTrackingToken(token)", ":PublicTrackController", ":TicketService"),
            ("4: findUnique({ where: { trackingToken } })", ":TicketService", ":Database (MySQL)"),
            ("5: sanitizePublicPayload(ticketRecord)", ":TicketService", ":PublicTrackController"),
            ("6: HTTP 200 OK { ticket, milestones, slaCountdown }", ":PublicTrackController", ":PublicTrackView"),
            ("7: Tampilkan Linimasa Diagnostik & Live Countdown", ":PublicTrackView", "Customer PIC")
        ]),

        ("EAID_SEQ_12_CONFIRM", "Sequence Diagram: 12. Verifikasi Hasil Perbaikan & Konfirmasi Selesai", [
            ("Customer PIC", "Actor"),
            (":PublicTrackView", "Boundary"),
            (":PublicTrackController", "Control"),
            (":TicketService", "Control"),
            (":Database (MySQL)", "Entity")
        ], [
            ("1: Review status tiket RESOLVED & klik 'Konfirmasi'", "Customer PIC", ":PublicTrackView"),
            ("2: PUT /api/tickets/track/:token/confirm", ":PublicTrackView", ":PublicTrackController"),
            ("3: confirmCustomerResolution(token)", ":PublicTrackController", ":TicketService"),
            ("4: UPDATE tickets SET customerConfirmed=1, confirmedAt=NOW()", ":TicketService", ":Database (MySQL)"),
            ("5: INSERT INTO ticket_milestones (log konfirmasi)", ":TicketService", ":Database (MySQL)"),
            ("6: HTTP 200 OK (Konfirmasi Tercatat)", ":PublicTrackController", ":PublicTrackView"),
            ("7: Render Badge 'Layanan Terverifikasi Selesai oleh Klien'", ":PublicTrackView", "Customer PIC")
        ]),

        ("EAID_SEQ_13_MILESTONE", "Sequence Diagram: 13. Update Milestone Penanganan dengan Progress % & Bukti Foto", [
            ("IT Support Engineer", "Actor"),
            (":TicketDetailView", "Boundary"),
            (":TicketController", "Control"),
            (":MulterStorage", "Control"),
            (":Database (MySQL)", "Entity")
        ], [
            ("1: Input progres %, catatan & pilih berkas foto", "IT Support Engineer", ":TicketDetailView"),
            ("2: compressImageFile(file) &lt; 400KB Canvas API", ":TicketDetailView", ":TicketDetailView"),
            ("3: POST /api/tickets/:id/milestones (FormData)", ":TicketDetailView", ":TicketController"),
            ("4: upload.single('proofFile')", ":TicketController", ":MulterStorage"),
            ("5: INSERT INTO ticket_milestones", ":TicketController", ":Database (MySQL)"),
            ("6: HTTP 201 Created { milestone: newRecord }", ":TicketController", ":TicketDetailView"),
            ("7: Tampilkan Toast Sukses & Render Foto Bukti di Linimasa", ":TicketDetailView", "IT Support Engineer")
        ]),

        ("EAID_SEQ_14_PAUSE_RESUME", "Sequence Diagram: 14. Manajemen Pause & Resume SLA Timer (Kendala Eksternal)", [
            ("IT Support Engineer", "Actor"),
            (":TicketDetailView", "Boundary"),
            (":TicketController", "Control"),
            (":SlaService", "Control"),
            (":Database (MySQL)", "Entity")
        ], [
            ("1: Klik 'Pause SLA' & pilih alasan hold (Part Indent)", "IT Support Engineer", ":TicketDetailView"),
            ("2: POST /api/tickets/:id/pause-sla { pauseReason }", ":TicketDetailView", ":TicketController"),
            ("3: executePauseSla(ticketId, reason)", ":TicketController", ":SlaService"),
            ("4: UPDATE tickets SET isPaused=1 & INSERT sla_hold_logs", ":SlaService", ":Database (MySQL)"),
            ("5: HTTP 200 OK (Status PAUSED, Countdown Berhenti)", ":TicketController", ":TicketDetailView"),
            ("6: Kendala teratasi & klik 'Resume SLA'", "IT Support Engineer", ":TicketDetailView"),
            ("7: POST /api/tickets/:id/resume-sla", ":TicketDetailView", ":TicketController"),
            ("8: UPDATE tickets SET isPaused=0, totalPausedDurationSec += diff", ":TicketController", ":Database (MySQL)"),
            ("9: Hitung Mundur SLA Timer Berlanjut Normal", ":TicketDetailView", "IT Support Engineer")
        ]),

        ("EAID_SEQ_15_KB", "Sequence Diagram: 15. Akses & Pengelolaan SOP Knowledge Base Runbook", [
            ("IT Support Engineer", "Actor"),
            (":KnowledgeBaseView", "Boundary"),
            (":KbController", "Control"),
            (":MulterUploadService", "Control"),
            (":Database (MySQL)", "Entity")
        ], [
            ("1: Isi Judul SOP, Kategori & Pilih Berkas (PDF/Word)", "IT Support Engineer", ":KnowledgeBaseView"),
            ("2: POST /api/knowledge-base (Multipart FormData)", ":KnowledgeBaseView", ":KbController"),
            ("3: upload.single('document')", ":KbController", ":MulterUploadService"),
            ("4: generateKbCode() ('KB-1025')", ":KbController", ":KbController"),
            ("5: INSERT INTO knowledge_base", ":KbController", ":Database (MySQL)"),
            ("6: HTTP 201 Created { article: newKbArticleRecord }", ":KbController", ":KnowledgeBaseView"),
            ("7: Tampilkan Toast 'SOP Knowledge Base Berhasil Diterbitkan'", ":KnowledgeBaseView", "IT Support Engineer")
        ]),

        ("EAID_SEQ_16_RESOLVE", "Sequence Diagram: 16. Penyelesaian Tiket (RCA & Solusi Permanen)", [
            ("IT Support Engineer", "Actor"),
            (":TicketDetailView", "Boundary"),
            (":TicketController", "Control"),
            (":SlaService", "Control"),
            (":Database (MySQL)", "Entity")
        ], [
            ("1: Selesaikan perbaikan, isi RCA & tindakan pencegahan", "IT Support Engineer", ":TicketDetailView"),
            ("2: PUT /api/tickets/:id/resolve { rootCause, resolution }", ":TicketDetailView", ":TicketController"),
            ("3: resolveTicketAndLockSla(ticketId, payload)", ":TicketController", ":SlaService"),
            ("4: UPDATE tickets SET status='RESOLVED', resolvedAt=NOW()", ":SlaService", ":Database (MySQL)"),
            ("5: INSERT INTO ticket_milestones (progress=100%, RCA)", ":SlaService", ":Database (MySQL)"),
            ("6: HTTP 200 OK (Status RESOLVED, SLA Achieved)", ":TicketController", ":TicketDetailView"),
            ("7: Render Status RESOLVED & Kunci Countdown SLA", ":TicketDetailView", "IT Support Engineer")
        ]),

        ("EAID_SEQ_17_EMAIL_NOTIF", "Sequence Diagram: 17. Pengiriman Notifikasi Email Insiden & Peringatan SLA", [
            ("System Event", "Actor"),
            (":NotificationEngine", "Boundary"),
            (":MailController", "Control"),
            (":NodemailerService", "Control"),
            (":UniversalSmtpServer", "Entity")
        ], [
            ("1: Trigger Event (Tiket Baru / SLA Near-Breach / Resolved)", "System Event", ":NotificationEngine"),
            ("2: dispatchEmailNotification(ticketData, eventType)", ":NotificationEngine", ":MailController"),
            ("3: prepareHtmlTemplateAndSend(mailOptions)", ":MailController", ":NodemailerService"),
            ("4: SMTP DATA Command via Port 587 (TLS Encrypted Handshake)", ":NodemailerService", ":UniversalSmtpServer"),
            ("5: 250 OK Message Accepted for Delivery", ":UniversalSmtpServer", ":NodemailerService"),
            ("6: Log Notifikasi Sukses Tercatat", ":MailController", ":NotificationEngine"),
            ("7: Email Notifikasi Insiden Terkirim ke Inbox Klien", ":NotificationEngine", "System Event")
        ]),
    ]

    # BUILD COMPLETE XML
    xml = []
    xml.append('<?xml version="1.0" encoding="windows-1252"?>')
    xml.append('<xmi:XMI xmi:version="2.1" xmlns:uml="http://schema.omg.org/spec/UML/2.1" xmlns:xmi="http://schema.omg.org/spec/XMI/2.1">')
    xml.append('  <xmi:Documentation exporter="Enterprise Architect" exporterVersion="6.5"/>')
    xml.append(f'  <uml:Model xmi:type="uml:Model" xmi:id="{model_id}" name="Helpdesk_Ticketing_PT_Glotra" visibility="public">')
    xml.append(f'    <packagedElement xmi:type="uml:Package" xmi:id="{pkg_root}" name="Helpdesk Ticketing System PT Global Transformasi Teknologi" visibility="public">')

    # 01. USE CASE MODEL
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

    # 02. ACTIVITY MODEL (19 Activities)
    xml.append('      <!-- ================= 02. ACTIVITY MODEL ================= -->')
    xml.append(f'      <packagedElement xmi:type="uml:Package" xmi:id="EAID_PKG_02_ACTIVITY" name="02. Activity Model" visibility="public">')
    for act_id, act_name, nodes in activities:
        xml.append(f'        <packagedElement xmi:type="uml:Activity" xmi:id="{act_id}" name="{esc(act_name)}" visibility="public">')
        node_ids = []
        for n_name, n_type in nodes:
            nid = uid("EAID_NODE")
            node_ids.append(nid)
            xml.append(f'          <node xmi:type="uml:{n_type}" xmi:id="{nid}" name="{esc(n_name)}" visibility="public"/>')
        for i in range(len(node_ids) - 1):
            edge_id = uid("EAID_EDGE")
            xml.append(f'          <edge xmi:type="uml:ControlFlow" xmi:id="{edge_id}" source="{node_ids[i]}" target="{node_ids[i+1]}"/>')
        xml.append('        </packagedElement>')
    xml.append('      </packagedElement>')

    # 03. SEQUENCE MODEL (17 Sequences)
    xml.append('      <!-- ================= 03. SEQUENCE MODEL ================= -->')
    xml.append(f'      <packagedElement xmi:type="uml:Package" xmi:id="EAID_PKG_03_SEQUENCE" name="03. Sequence Model" visibility="public">')
    for seq_id, seq_name, lifelines, messages in sequences:
        xml.append(f'        <packagedElement xmi:type="uml:Interaction" xmi:id="{seq_id}" name="{esc(seq_name)}" visibility="public">')
        ll_map = {}
        for ll_name, ll_kind in lifelines:
            ll_id = uid("EAID_LL")
            ll_map[ll_name] = ll_id
            xml.append(f'          <lifeline xmi:type="uml:Lifeline" xmi:id="{ll_id}" name="{esc(ll_name)}" visibility="public"/>')
        for m_name, src, dst in messages:
            msg_id = uid("EAID_MSG")
            s_id = ll_map.get(src, ll_map.get(list(ll_map.keys())[0]))
            d_id = ll_map.get(dst, ll_map.get(list(ll_map.keys())[-1]))
            xml.append(f'          <message xmi:type="uml:Message" xmi:id="{msg_id}" name="{esc(m_name)}" sendEvent="{s_id}" receiveEvent="{d_id}"/>')
        xml.append('        </packagedElement>')
    xml.append('      </packagedElement>')

    # 04. CLASS MODEL (ARCHITECTURE)
    classes = [
        ("AuthController", ["login(req, res)", "me(req, res)", "logout(req, res)"]),
        ("UserController", ["getUsers(req, res)", "createUser(req, res)", "updateUser(req, res)"]),
        ("CustomerController", ["getCustomers(req, res)", "createCustomer(req, res)", "addPic(req, res)"]),
        ("TicketController", ["getTickets(req, res)", "createTicket(req, res)", "assignTicket(req, res)", "closeTicket(req, res)"]),
        ("SlaService", ["calculateTargetDeadlines()", "pauseTimer()", "resumeTimer()", "getComplianceMetrics()"]),
        ("MailService", ["sendNotification()", "testSmtpConnection()"]),
        ("KnowledgeBaseController", ["getArticles()", "createArticle()", "uploadDoc()"])
    ]
    xml.append('      <!-- ================= 04. CLASS MODEL ================= -->')
    xml.append(f'      <packagedElement xmi:type="uml:Package" xmi:id="EAID_PKG_04_CLASS" name="04. Class Model" visibility="public">')
    for c_name, methods in classes:
        cid = uid("EAID_CLS")
        xml.append(f'        <packagedElement xmi:type="uml:Class" xmi:id="{cid}" name="{esc(c_name)}" visibility="public">')
        for m in methods:
            mid = uid("EAID_OPER")
            xml.append(f'          <ownedOperation xmi:id="{mid}" name="{esc(m)}" visibility="public"/>')
        xml.append('        </packagedElement>')
    xml.append('      </packagedElement>')

    xml.append('    </packagedElement>')
    xml.append('  </uml:Model>')
    xml.append('</xmi:XMI>')

    return '\n'.join(xml)

def update_xmi_files():
    xmi_text = build_complete_xmi()

    xmi_out = os.path.join(ea_dir, "Enterprise_Architect_Helpdesk_GTT.xmi")
    xml_out = os.path.join(ea_dir, "Enterprise_Architect_Helpdesk_GTT.xml")
    brain_xmi = os.path.join(brain_ea_dir, "Enterprise_Architect_Helpdesk_GTT.xmi")
    brain_xml = os.path.join(brain_ea_dir, "Enterprise_Architect_Helpdesk_GTT.xml")

    with open(xmi_out, "w", encoding="windows-1252", errors="ignore") as f:
        f.write(xmi_text)
    shutil.copy2(xmi_out, xml_out)
    shutil.copy2(xmi_out, brain_xmi)
    shutil.copy2(xmi_out, brain_xml)

    print("SUKSES: Berkas Enterprise Architect Model berhasil diperbarui!")
    print(f"  -> {xmi_out}")
    print(f"  -> {xml_out}")
    print(f"  -> {brain_xmi}")
    print(f"  -> {brain_xml}")

if __name__ == "__main__":
    update_xmi_files()
