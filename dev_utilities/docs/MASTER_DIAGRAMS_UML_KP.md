# Master Dokumentasi UML & Arsitektur Sistem Helpdesk Ticketing SLA 24x7
## PT Global Transformasi Teknologi (GTT)
**Standar Pemodelan:** Sparx Systems Enterprise Architect (UML 2.5 / ISO/IEC 19501 Compliant)  
**Tujuan Dokumen:** Buku Induk Lampiran Perancangan Sistem & Diagram Rekayasa Perangkat Lunak untuk Laporan Kerja Praktek (KP).

---

## Daftar Isi
1. [Standar Notasi & Palet Visual Enterprise Architect](#1-standar-notasi--palet-visual-enterprise-architect)
2. [Use Case Diagram & Spesifikasi Fungsional](#2-use-case-diagram--spesifikasi-fungsional)
3. [Activity Diagram (5 Skenario Operasional)](#3-activity-diagram-5-skenario-operasional)
   - [3.1 Activity Diagram Login Pengguna](#31-activity-diagram-login-pengguna)
   - [3.2 Activity Diagram Penanganan Tiket & SLA Flow](#32-activity-diagram-penanganan-tiket--sla-flow)
   - [3.3 Activity Diagram Monitoring Tiket Customer](#33-activity-diagram-monitoring-tiket-customer)
   - [3.4 Activity Diagram Knowledge Base (SOP & Runbook)](#34-activity-diagram-knowledge-base-sop--runbook)
   - [3.5 Activity Diagram Customer & Binding SLA Tier](#35-activity-diagram-customer--binding-sla-tier)
4. [Sequence Diagram (5 Skenario Aktivitas)](#4-sequence-diagram-5-skenario-aktivitas)
   - [4.1 Sequence Diagram Login & Verifikasi JWT](#41-sequence-diagram-login--verifikasi-jwt)
   - [4.2 Sequence Diagram Penanganan Tiket, Milestone & Pause/Resume SLA](#42-sequence-diagram-penanganan-tiket-milestone--pauseresume-sla)
   - [4.3 Sequence Diagram Monitoring Tiket via Token Magic Link](#43-sequence-diagram-monitoring-tiket-via-token-magic-link)
   - [4.4 Sequence Diagram Publikasi SOP Knowledge Base & Upload Dokumen](#44-sequence-diagram-publikasi-sop-knowledge-base--upload-dokumen)
   - [4.5 Sequence Diagram Registrasi Customer & SLA Policy Binding](#45-sequence-diagram-registrasi-customer--sla-policy-binding)
5. [Class Diagram Arsitektur Perangkat Lunak](#5-class-diagram-arsitektur-perangkat-lunak)
6. [Entity Relationship Diagram (ERD & Physical Data Model)](#6-entity-relationship-diagram-erd--physical-data-model)
7. [Ringkasan Berkas Hasil Render (300 DPI Print-Ready)](#7-ringkasan-berkas-hasil-render-300-dpi-print-ready)

---

## 1. Standar Notasi & Palet Visual Enterprise Architect

Seluruh diagram dalam dokumen ini dirancang dengan kepatuhan visual terhadap **Sparx Systems Enterprise Architect Versi 16**:
- **Bingkai Resmi (EA Diagram Frame):** Menggunakan *outer frame* ganda dengan tab lipat kiri atas berformat `[diagram_type] [package] package_name [diagram_title]`.
- **Palet Warna Enterprise:**
  - Unsur Utama (Use Case Oval, Class Box, Lifeline, Entity): Biru pastel lembut (`#F1F6FC`), garis tepi *navy slate* (`#1E3A5F`).
  - Aktor Manusia Primer: Wajah krem pastel (`#FFFBEB`), garis tubuh tegas (`#1E3A5F`).
  - Titik Percabangan (Decision Diamond): Kuning gading (`#FFFBEB`), garis batas amber (`#92400E`).
  - Header Swimlane / Boundary: Biru es lembut (`#EBF2F8`), garis batas `#334155`.
- **Tipografi:** Huruf antarmuka Windows Enterprise `'Segoe UI', Arial, sans-serif` dengan ukuran proporsional.
- **Resolusi Gambar:** Dirender pada resolusi ultra-tinggi **300 DPI (3x Device Scale Factor)** sehingga tajam saat dicetak dalam format laporan fisik A4.

---


---

## 1.1 Struktur Hirarki Paket UML & Matriks Domain Modul Fungsional

Untuk mempermudah penelaahan akademik dan pengujian sidang Kerja Praktek, seluruh model UML (Use Case, Activity, Sequence, Class, dan Database) telah dikelompokkan ke dalam **5 Paket Domain Fungsional Bisnis** yang rapi:

```text
Helpdesk Ticketing System (Root Package)
 ├── 📁 01_use_case/         -> Use Case Diagram Lengkap (17 Fungsional Modul)
 ├── 📁 02_activity/         -> Activity Diagram (Alur Sistem Usulan + 9 Skenario Fungsional)
 ├── 📁 03_sequence/         -> Sequence Diagram (9 Skenario Interaksi Objek Simetris)
 ├── 📁 04_class/            -> Structural Model (Class Diagram Arsitektur 3-Tier OOP)
 ├── 📁 05_database/         -> Data Model (ERD Normalisasi & Relasi Tabel MySQL)
 ├── 📁 06_flowchart/        -> Flowchart Logika Perangkat Lunak Sistem Usulan
 └── 📁 simbol/              -> Kumpulan Simbol Standar Notasi Diagram Bab 3
```

### Matriks Pengelompokan Berdasarkan 5 Domain Modul Bisnis:

| Domain Bisnis | Ruang Lingkup Fungsional | Use Case Terkait | Activity Diagram (300 DPI) | Sequence Diagram (300 DPI) |
| :--- | :--- | :--- | :--- | :--- |
| **Domain 1: Autentikasi & Akun Pengguna** | Login pengguna ber-role RBAC & pengelolaan akun staf teknis. | • Login & Autentikasi RBAC<br>• Kelola Pengguna & Hak Akses | • `activity_diagram_login.png`<br>• `activity_diagram_kelola_pengguna.png` | • `sequence_diagram_login.png`<br>• `sequence_diagram_kelola_pengguna.png` |
| **Domain 2: Master Pelanggan & SLA Tier** | Registrasi profil perusahaan, kontak PIC, dan binding kebijakan waktu SLA. | • Kelola Data Pelanggan & PIC<br>• Kelola Kebijakan & Matriks SLA | • `activity_diagram_customer_sla.png` | • `sequence_diagram_customer_sla.png` |
| **Domain 3: Siklus Tiket & Operasional SLA** | Transaksi tiket masuk, dispatch engineer, pengerjaan, pause SLA, eskalasi vendor, resolusi RCA, closing tiket, dan monitoring countdown dashboard 24x7. | • Pembuatan Tiket Baru<br>• Penugasan Engineer Pelaksana<br>• Update Milestone & Bukti<br>• Manajemen Pause SLA Timer<br>• Penyelesaian RCA & Solusi<br>• Verifikasi & Closing Admin<br>• Pengiriman Notifikasi Email<br>• Monitoring Dashboard SLA | • `activity_diagram_sistem_usulan.png` *(Makro)*<br>• `activity_diagram_penanganan_tiket.png`<br>• `activity_diagram_dashboard_sla.png` | • `sequence_diagram_penanganan_tiket.png`<br>• `sequence_diagram_dashboard_sla.png` |
| **Domain 4: Integrasi Gateway & Pelaporan** | Pengaturan koneksi universal mail server & pembuatan laporan kinerja eksekutif. | • Konfigurasi Universal SMTP Gateway<br>• Export Laporan Eksekutif SLA | • `activity_diagram_konfigurasi_smtp.png`<br>• `activity_diagram_export_laporan.png` | • `sequence_diagram_konfigurasi_smtp.png`<br>• `sequence_diagram_export_laporan.png` |
| **Domain 5: Self-Service Klien & Knowledge** | Pelacakan mandiri tiket via magic link anti-IDOR, konfirmasi kepuasan, dan runbook SOP gangguan. | • Monitoring Tiket Magic Link<br>• Verifikasi & Konfirmasi Klien<br>• Pengelolaan SOP Runbook KB | • `activity_diagram_monitoring_customer.png`<br>• `activity_diagram_knowledge_base.png` | • `sequence_diagram_monitoring_customer.png`<br>• `sequence_diagram_knowledge_base.png` |

---

## 2. Use Case Diagram & Spesifikasi Fungsional

### 2.1 Deskripsi Model Use Case
Use Case Diagram ini memetakan interaksi fungsional antara seluruh pengguna dengan batas sistem (*system boundary*) Helpdesk Ticketing SLA 24x7 PT Global Transformasi Teknologi. Model telah diperbarui mencakup 4 aktor (Admin, Engineer, Customer dengan pelacakan token anti-IDOR, dan Universal SMTP Gateway).

### 2.2 Tabel Definisi Aktor
| No | Nama Aktor | Kategori | Peran & Tanggung Jawab dalam Sistem |
| :---: | :--- | :--- | :--- |
| 1 | **Admin / Helpdesk Lead** | Aktor Primer | Bertanggung jawab atas administrasi master data pelanggan, binding kontrak SLA, penerimaan laporan gangguan, penugasan engineer (*dispatch*), konfigurasi Universal SMTP Gateway, dan verifikasi penutupan tiket (*close ticket*). |
| 3 | **IT Support Engineer** | Aktor Primer | Bertanggung jawab melaksanakan penanganan teknis insiden, memperbarui milestone pengerjaan (0-100%) dengan unggahan bukti foto terkompresi, mengajukan penangguhan timer SLA (*pause/resume*), memanfaatkan SOP runbook, serta menginput Root Cause Analysis (RCA). |
| 4 | **Customer / Klien** | Aktor Primer | Mengakses sistem secara mandiri (*self-service*) tanpa registrasi akun melalui tautan ber-token keamanan (*Magic Link*), memantau hitung mundur timer SLA, riwayat milestone perbaikan, dan melakukan verifikasi serta konfirmasi penyelesaian tiket. |
| 5 | **Universal SMTP Gateway** | Aktor Sekunder | Layanan perantara eksternal (Nodemailer melalui protokol SMTP port 587/465 TLS) yang mengirimkan email konfirmasi pembuatan tiket, instruksi penugasan, dan peringatan eskalasi SLA secara opsional (melalui kontrol toggle/trigger manual pada antarmuka helpdesk). |

### 2.3 Visual Diagram Use Case (Enterprise Architect Style)
![Use Case Diagram](./diagrams/01_use_case/use_case_diagram.png)

### 2.4 Diagram Use Case dalam Format Mermaid
```mermaid
flowchart LR
  Admin["fa:fa-user-tie Admin / Helpdesk Lead"]
  Engineer["fa:fa-user-cog IT Support Engineer"]
  Customer["fa:fa-user Customer / Klien (Tanpa Login)"]
  SMTP["fa:fa-envelope Universal SMTP Gateway"]

  subgraph Boundary["Sistem Helpdesk & Monitoring SLA 24x7 (PT GTT)"]
    Login(["Login & Autentikasi RBAC"])
    
    subgraph AdminFeatures["Fitur Administrasi Master & Operasional Admin"]
      UC01(["Kelola Pengguna & Hak Akses (Staff Users)"])
      UC02(["Kelola Data Pelanggan & Kontak PIC"])
      UC03(["Kelola Kebijakan & Matriks SLA (8x5 / 24x7)"])
      UC04(["Pembuatan Tiket Insiden Baru & Auto SLA"])
      UC05(["Penugasan Engineer & Eskalasi Multi-Tier"])
      UC06(["Monitoring Dashboard SLA & Countdown Real-time"])
      UC07(["Verifikasi Hasil & Penutupan Tiket (Closing)"])
      UC08(["Konfigurasi Universal SMTP Gateway"])
      UC09(["Export Laporan Eksekutif SLA & Audit Trail"])
    end

    subgraph EngineerFeatures["Fitur Penanganan Teknis Engineer"]
      UC10(["Update Milestone Penanganan & Bukti Foto"])
      UC11(["Manajemen Pause & Resume SLA Timer"])
      UC12(["Akses & Pengelolaan SOP Knowledge Base"])
      UC13(["Penyelesaian Tiket (RCA & Solusi Permanen)"])
    end

    subgraph CustomerFeatures["Fitur Self-Service Klien (Public Magic Link)"]
      UC14(["Monitoring Tiket Real-time via Token Link"])
      UC15(["Verifikasi Hasil Perbaikan & Konfirmasi Selesai"])
    end

    UC16(["Pengiriman Notifikasi Email Insiden & SLA"])

    %% Relasi Wajib «include» ke Login & Autentikasi RBAC
    UC01 -.->|«include»| Login
    UC02 -.->|«include»| Login
    UC03 -.->|«include»| Login
    UC04 -.->|«include»| Login
    UC05 -.->|«include»| Login
    UC06 -.->|«include»| Login
    UC07 -.->|«include»| Login
    UC08 -.->|«include»| Login
    UC09 -.->|«include»| Login

    UC10 -.->|«include»| Login
    UC11 -.->|«include»| Login
    UC12 -.->|«include»| Login
    UC13 -.->|«include»| Login

    %% Relasi Kondisional «extend»
    UC16 -.->|«extend»| UC04
    UC11 -.->|«extend»| UC10
    UC12 -.->|«extend»| UC13
  end

  %% Garis Asosiasi Lurus Langsung dari Setiap Aktor
  Admin --- UC01
  Admin --- UC02
  Admin --- UC03
  Admin --- UC04
  Admin --- UC05
  Admin --- UC06
  Admin --- UC07
  Admin --- UC08
  Admin --- UC09

  Engineer --- UC10
  Engineer --- UC11
  Engineer --- UC12
  Engineer --- UC13

  Customer --- UC14
  Customer --- UC15

  UC16 --- SMTP
```

### 2.5 Kaidah Relasi UML & Integritas Bisnis
1. **Relasi Asosiasi Lurus (*Straight Association Lines* `---`):** Setiap aktor dihubungkan secara lurus tanpa garis patah/bengkok ke use case yang berada dalam wewenangnya. Admin terhubung ke 9 use case administratif; IT Support Engineer terhubung ke 4 use case teknis; Customer terhubung ke 2 use case tracking mandiri; dan Universal SMTP Gateway terhubung ke use case dispatch notifikasi email. Aktor internal tidak ditarik garis langsung ke Login karena seluruh otorisasi telah diatur melalui relasi ketergantungan `«include»` dari use case fungsional masing-masing.
2. **Relasi Ketergantungan `«include»` Tegak Lurus:** Seluruh 13 use case operasional internal (Admin dan IT Support Engineer) meng-`«include»` use case `Login & Autentikasi RBAC` melalui jalur bus vertikal tegak lurus yang mengarah langsung ke dasar oval Login tanpa lekukan siku yang bertabrakan.
3. **Pengecualian Customer (Zero-Login Public Access):** Use case Customer (`UC14` & `UC15`) secara sengaja **tidak** meng-`«include»` Login. Klien mengakses antarmuka pelacakan tiket melalui *Secure Tokenized Magic Link* dengan pengaman anti-IDOR (*Insecure Direct Object Reference*). Pada tahap akhir, pelanggan memverifikasi hasil perbaikan teknis dan melakukan konfirmasi penyelesaian tiket (*confirm resolved*) tanpa mekanisme rating kepuasan.
4. **Relasi Perluasan `«extend»`:** Pengiriman email (`UC16`) memperluas (*extends*) pembuatan tiket (`UC04`) dengan kondisi *extension point* `[trigger manual]`. Pengiriman email notifikasi tidak dieksekusi secara otomatis jika Admin menghapus centang (*toggle checkbox*) `sendEmailNotification` pada form pembuatan tiket di Vue 3.

---

## 3. Activity Diagram (10 Diagram Alur Operasional)

### 3.1 Activity Diagram: Alur Operasional Sistem Usulan Terintegrasi
Diagram ini memodelkan keseluruhan proses bisnis (*end-to-end*) sistem helpdesk usulan yang mencakup 5 *swimlanes*: **Customer PIC (Pelapor)**, **Admin / Helpdesk Lead**, **Sistem Web Helpdesk (Engine & DB)**, **IT Support Engineer**, dan **Vendor Rekanan OEM**. 

Fitur operasional utama mencakup:
1. **Laporan Masuk**: Pelaporan gangguan oleh klien melalui portal mandiri, email, atau kontak darurat.
2. **Dispatch & Notifikasi Opsional**: Admin memverifikasi profil SLA klien, membuka tiket, dengan opsi pengiriman notifikasi email (*toggle checkbox* opsional).
3. **Kalkulasi & Tokenisasi Otomatis**: Sistem secara otomatis menghitung tenggat waktu SLA (respon dan resolusi) serta menerbitkan token unik pelacakan tanpa memerlukan akun login bagi customer.
4. **Penanganan Teknis & Bukti Lapangan**: Engineer menjalankan investigasi, memperbarui progres milestone dengan upload foto bukti pengerjaan yang dikompresi otomatis di sisi browser klien.
5. **Freeze SLA & Koordinasi Vendor**: Engineer dapat mengajukan *pause SLA* jika ada kendala di luar kendali teknis, atau melakukan eskalasi penggantian suku cadang hardware/RMA ke vendor prinsipal tanpa membebani tenggat waktu berjalan.
6. **Resolusi & Verifikasi**: Engineer mencatat *Root Cause Analysis* (RCA) dan solusi perbaikan permanen, lalu sistem mengunci durasi SLA resolusi.
7. **Verifikasi Mandiri & Closing**: Customer memverifikasi hasil pemulihan layanan secara mandiri via link pelacakan tiket, kemudian Admin memverifikasi pemulihan teknis operasional dan menutup tiket (*CLOSED*). Admin murni menutup tiket teknis dan tidak dibebani proses verifikasi dokumen Knowledge Base.

![Activity Diagram Sistem Usulan Terintegrasi](./diagrams/02_activity/activity_diagram_sistem_usulan.png)

```mermaid
flowchart TD
  subgraph Customer["Customer PIC / Klien (Pelapor)"]
    C_Start([Start]) --> C1[Melaporkan Insiden IT via Web Portal / Hotline]
    C2[Buka Link Tracking Ber-token Mandiri & Verifikasi Layanan] --> C3[Konfirmasi Perbaikan Selesai]
  end

  subgraph Admin["Admin / Helpdesk Lead (Service Delivery)"]
    C1 --> A1[Verifikasi Profil Klien & Kontrak SLA]
    A1 --> A2["Input Tiket Baru & Opsi Notifikasi Email (Toggle)"]
    S1 --> A3[Dispatch Penugasan ke IT Support Engineer]
    C3 --> A4["Verifikasi Hasil Perbaikan & Penutupan Tiket (CLOSED)"]
    A4 --> A_End([End])
  end

  subgraph Engine["Sistem Web Helpdesk (Engine & DB)"]
    A2 --> S1["Generate Nomor Tiket, Hitung SLA & Tokenize Link"]
    E2 --> S2[SLA Freeze: Bekukan Countdown Timer]
    E5 --> S3["Status Tiket = RESOLVED & Kunci Durasi SLA Resolusi"]
    S3 --> C2
  end

  subgraph Engineer["IT Support Engineer (Technical Specialist)"]
    A3 --> E1["Mulai Penanganan (IN_PROGRESS) & Buka SOP KB"]
    E1 --> E2["Update Milestone Progres & Upload Foto Bukti"]
    E2 --> D1{Kendala Eksternal?}
    D1 -- Ya --> S2
    S2 -. Resume .-> E3{Eskalasi Vendor?}
    D1 -- Tidak --> E3
    E3 -- Ya --> V1[Buka Case Dukungan Vendor / RMA Part]
    V1 --> E4[Penerimaan Part & Eksekusi Perbaikan]
    E3 -- Tidak --> E4
    E4 --> E5["Input RCA & Solusi Permanen Perbaikan"]
  end

  subgraph Vendor["Vendor Principal / Rekanan OEM"]
    V1["Koordinasi Dukungan Hardware & Penggantian Sparepart"]
  end
```

---

### 3.2 Activity Diagram Login Pengguna & Autentikasi RBAC
Diagram ini memodelkan validasi kredensial pengguna, pencarian hash kata sandi menggunakan algoritma Bcrypt, pembuatan JSON Web Token (JWT), penyimpanan state pada Vue 3 Pinia Store, dan pengalihan rute dinamis sesuai hak akses (*Role-Based Access Control*).

![Activity Diagram Login](./diagrams/02_activity/activity_diagram_login.png)

```mermaid
flowchart TD
  subgraph User["Pengguna (Admin / IT Engineer)"]
    A([Start]) --> B[Buka Halaman Login & Input Kredensial]
    K[Menerima Tampilan Dashboard Sistem] --> L([End])
  end

  subgraph Frontend["Frontend Client (Vue 3 + Pinia)"]
    B --> C[Validasi Format Email & Kelengkapan Form]
    C --> D{Form Valid?}
    D -- Tidak --> B
    D -- Ya --> E[Kirim POST /api/auth/login]
    I[Tampilkan Pesan Error: Kredensial Tidak Sesuai] --> B
    J[Simpan JWT di LocalStorage & Redirect Role] --> K
  end

  subgraph Backend["Backend API & Database (MySQL)"]
    E --> F[Cari User Aktif di DB & Bandingkan Hash Bcrypt]
    F --> G{Autentik?}
    G -- Tidak --> I
    G -- Ya --> H[Generate JWT Token & Return User Role]
    H --> J
  end
```

---


### 3.3 Activity Diagram Kelola Pengguna & Hak Akses (RBAC)
Diagram ini memodelkan tata kelola pendaftaran pengguna internal (*Admin / Service Delivery Lead* dan *IT Support Engineer*), validasi keunikan alamat email, pengacakan kata sandi dengan algoritma Bcrypt (Salt rounds 10), serta penetapan hak akses berbasis peran (*Role-Based Access Control*).

![Activity Diagram Kelola Pengguna](./diagrams/02_activity/activity_diagram_kelola_pengguna.png)

```mermaid
flowchart TD
  subgraph Admin["Admin / Helpdesk Lead"]
    A_Start([Start]) --> A1[Buka Menu Kelola Pengguna & Klik Tambah Pengguna]
    A1 --> A2["Input Nama, Email, Password, No Telp, & Role (ADMIN/ENGINEER)"]
    A3[Akun Aktif & Siap Digunakan Sesuai Hak Akses Role] --> A_End([End])
  end

  subgraph Frontend["Modul Pengguna (Vue 3 Client)"]
    A2 --> F1[Validasi Format Email & Kelengkapan Form]
    F1 --> D1{Form Valid?}
    D1 -- Tidak --> A2
    D1 -- Ya --> F2[Kirim POST /api/users]
    B_Err[Tampilkan Pesan Peringatan: Email Sudah Terdaftar] --> A2
    B_Ok[Tampilkan Toast Sukses & Perbarui Tabel Pengguna] --> A3
  end

  subgraph Backend["Auth Engine & Database (MySQL)"]
    F2 --> B1[Cek Duplikasi Email di DB: SELECT users WHERE email]
    B1 --> D2{Email Unik?}
    D2 -- Tidak --> B_Err
    D2 -- Ya --> B2["Hash Password (Bcrypt Salt 10) & INSERT INTO users"]
    B2 --> B_Ok
  end
```

---

### 3.4 Activity Diagram Customer & Binding SLA Tier
Memodelkan pendaftaran data korporat pelanggan, penetapan daftar Person in Charge (PIC), dan pengikatan (*binding*) kontrak Service Level Agreement (SLA) baik tier *8x5 GOLD ENTERPRISE* maupun *PLATINUM 24x7*.

![Activity Diagram Customer & SLA](./diagrams/02_activity/activity_diagram_customer_sla.png)

```mermaid
flowchart TD
  subgraph Admin["Admin / Helpdesk Lead"]
    Start([Start]) --> InputCust[Input Profil Perusahaan Pelanggan Baru]
    InputCust --> SelectTier[Pilih SLA Tier Kontrak: 8x5 Gold / 24x7 Platinum]
    SelectTier --> InputPIC[Input Daftar Kontak Person In Charge PIC]
    Ready[Customer Siap Menerima Layanan SLA] --> Done([End])
  end

  subgraph ModulCust["Modul Customer & Kontrak"]
    InputPIC --> ValidateForm[Validasi Kelengkapan Data & Format Kontak]
    ValidateForm --> SendCreate[Kirim Payload Registrasi ke API]
    NotifySuccess[Tampilkan Notifikasi Sukses: Profil Customer Aktif] --> Ready
  end

  subgraph SlaEngine["SLA Engine & MySQL Database"]
    SendCreate --> SaveCustDB[Simpan Data Customer & PIC ke Database]
    SaveCustDB --> BindMatrix[Hubungkan Kontrak Pelanggan ke Matrix Target SLA]
    BindMatrix --> NotifySuccess
  end
```

---

### 3.5 Activity Diagram Penanganan Tiket & SLA Flow
Memodelkan siklus hidup insiden secara lengkap: mulai dari pelaporan, kalkulasi tenggat waktu respon dan resolusi berbasis jam kerja (*8x5 Gold vs 24x7 Platinum*), penugasan engineer, pembaruan milestone dengan kompresi gambar otomatis, mekanisme penangguhan timer (*Pause SLA*) jika menunggu suku cadang atau pihak ketiga, pengisian Root Cause Analysis (RCA), hingga penutupan tiket (*Closed*).

![Activity Diagram Penanganan Tiket](./diagrams/02_activity/activity_diagram_penanganan_tiket.png)

```mermaid
flowchart TD
  subgraph Admin["Admin / Service Desk Lead"]
    Start([Start]) --> Input[Input Laporan Insiden & Pilih Pelanggan/Severity]
    Assign[Tugaskan Engineer Pelaksana]
    Verify[Verifikasi Hasil Perbaikan & Tutup Tiket] --> EndNode([End])
  end

  subgraph Engineer["IT Support Engineer"]
    Accept[Buka Halaman Tiket & Mulai Penanganan IN_PROGRESS]
    Investigate[Investigasi, Update Milestone % & Upload Bukti Foto]
    CheckHold{Kendala Eksternal / Part Indent?}
    ReqPause[Ajukan Pause SLA dengan Alasan Valid]
    ReqResume[Resume Penanganan Saat Kendala Selesai]
    Resolve[Input Root Cause Analysis, Solusi Permanen & Resolve]

    Accept --> Investigate --> CheckHold
    CheckHold -- Ya --> ReqPause
    CheckHold -- Tidak --> Resolve
    ReqPause --> ReqResume --> Resolve
  end

  subgraph System["Sistem SLA & Database"]
    Calc[Hitung SLA Respon & Resolusi, Generate Token]
    FreezeTimer[Bekukan Hitung Mundur SLA Timer: PAUSED]
    ResumeTimer[Lanjutkan Hitung Mundur Timer & Akumulasi Durasi]
    NotifyCustomer[Kirim Notifikasi Email & Link Pelacakan]

    Input --> Calc --> Assign --> Accept
    ReqPause --> FreezeTimer
    ReqResume --> ResumeTimer
    Resolve --> NotifyCustomer --> Verify
  end
```

---


### 3.6 Activity Diagram Monitoring Dashboard SLA & Real-time Countdown
Diagram ini memodelkan pemantauan kesehatan operasional helpdesk 24x7 oleh Admin, kalkulasi metrik agregasi SLA secara real-time, perhitungan mundur waktu sisa respon/resolusi per tiket aktif, deteksi peringatan tiket mendekati batas tenggat waktu (&lt;1 jam), serta visualisasi tingkat kepatuhan (*SLA Compliance Rate*).

![Activity Diagram Dashboard SLA](./diagrams/02_activity/activity_diagram_dashboard_sla.png)

```mermaid
flowchart TD
  subgraph Admin["Admin / Helpdesk Lead"]
    A_Start([Start]) --> A1[Buka Dashboard Utama Monitoring SLA 24x7]
    F_Warn --> A2[Admin Pantau SLA Real-Time & Identifikasi Tiket Urgent]
    F_Norm --> A2
    A2 --> A_End([End])
  end

  subgraph Frontend["Dashboard SPA Client (Vue 3 + Pinia)"]
    A1 --> F1[Inisialisasi Komponen & Request GET /api/dashboard/sla-metrics]
    B2 --> F2[Render Kartu Metrik, Donut Chart Kepatuhan & Countdown Timers]
    F2 --> F3[Jalankan Background Interval Timer Polling 30 Detik]
    F3 --> D1{Sisa Waktu < 1 Jam?}
    D1 -- Ya --> F_Warn[Tampilkan Peringatan Visual Badge Kuning / Merah]
    D1 -- Tidak --> F_Norm[Tampilkan Badge Normal Hijau Terkendali]
  end

  subgraph Backend["SLA Calculation Engine & DB (MySQL)"]
    F1 --> B1[Ambil Tiket Aktif WHERE status != CLOSED]
    B1 --> B2[Kalkulasi Durasi Terpause, Sisa Batas SLA & Deteksi Status BREACHED]
  end
```

---


### 3.7 Activity Diagram Konfigurasi Universal SMTP Gateway
Diagram ini memodelkan integrasi dan pengujian jalur komunikasi gateway email notifikasi independen (Universal SMTP) yang dapat dikonfigurasi secara dinamis ke penyedia manapun (Gmail, Office 365, Zimbra, atau SMTP Relay internal) dengan pengujian jabat tangan (*handshake*) TLS/SSL sebelum konfigurasi disimpan.

![Activity Diagram Konfigurasi SMTP](./diagrams/02_activity/activity_diagram_konfigurasi_smtp.png)

```mermaid
flowchart TD
  subgraph Admin["Admin / Helpdesk Lead"]
    A_Start([Start]) --> A1[Buka Menu Pengaturan Sistem & Tab Universal SMTP]
    A1 --> A2["Input SMTP Host, Port (587/465), Protokol TLS, User & Password"]
    A2 --> A3[Klik Tombol 'Test Koneksi SMTP' untuk Validasi Pra-Simpan]
    F_Success --> A4[Klik 'Simpan Konfigurasi' & Gateway SMTP Siap Aktif]
    A4 --> A_End([End])
  end

  subgraph Frontend["Modul Pengaturan (Vue 3 Client)"]
    A3 --> F1[Kirim POST /api/settings/smtp/test dengan Kredensial]
    B_Err[Tampilkan Pesan Error: Autentikasi Gagal / Port Tidak Terbuka] --> A2
    B_Ok[Kembalikan Status Verified & Aktifkan Tombol Simpan] --> F_Success
  end

  subgraph Backend["Nodemailer Service & Server SMTP"]
    F1 --> B1[Inisialisasi Transporter & Eksekusi transporter.verify]
    B1 --> D1{Koneksi & Auth Berhasil?}
    D1 -- Tidak --> B_Err
    D1 -- Ya --> B_Ok
  end
```

---


### 3.8 Activity Diagram Export Laporan Eksekutif SLA & Audit Trail
Diagram ini memodelkan penarikan dan ekspor data performa layanan helpdesk ke berkas spreadsheet (Excel .xlsx / CSV), pemfilteran periode tanggal dan profil klien, perhitungan metrik kepatuhan SLA eksekutif, serta pencatatan otomatis ke dalam log audit keamanan (*audit trail*).

![Activity Diagram Export Laporan](./diagrams/02_activity/activity_diagram_export_laporan.png)

```mermaid
flowchart TD
  subgraph Admin["Admin / Helpdesk Lead"]
    A_Start([Start]) --> A1[Buka Menu Laporan Eksekutif SLA & Audit Trail]
    A1 --> A2["Pilih Rentang Tanggal, Filter Pelanggan & Format (Excel XLSX)"]
    A2 --> A3[Klik Tombol 'Export Laporan']
    F2[Berkas Laporan Terunduh Otomatis di Browser] --> A4[Menerima Laporan Eksekutif Siap Pakai Evaluasi Manajemen]
    A4 --> A_End([End])
  end

  subgraph Frontend["Modul Laporan (Vue 3 Client)"]
    A3 --> F1[Kirim Request Unduh: GET /api/reports/tickets/export]
    B3 --> F2
  end

  subgraph Backend["Reporting Engine & DB (MySQL)"]
    F1 --> B1[Query Database Relasional: Join Tiket, Durasi SLA & Milestones]
    B1 --> B2[Bangun Spreadsheet Excel Buffer & Hitung Ringkasan KPI]
    B2 --> B3[Catat Aksi di audit_logs & Stream Binary File ke Browser]
  end
```

---

### 3.9 Activity Diagram Monitoring Tiket Customer via Magic Link
Memodelkan portal pelacakan mandiri bagi pelanggan korporat. Akses dilakukan secara instan tanpa proses login melalui token acak anti-IDOR berdaya acak tinggi (*cryptographically secure random token*).

![Activity Diagram Monitoring Customer](./diagrams/02_activity/activity_diagram_monitoring_customer.png)

```mermaid
flowchart TD
  subgraph Customer["Customer / Klien Pelapor"]
    Start([Start]) --> ClickLink[Terima Notifikasi & Klik Magic Link]
    Review[Pantau Progres Perbaikan & Tinjau Bukti Foto]
    Confirm[Verifikasi Hasil & Konfirmasi Layanan Selesai] --> Finish([End])
  end

  subgraph Portal["Public Tracking Portal (Vue 3)"]
    ClickLink --> ExtractToken[Ekstrak Token Pelacakan dari URL]
    ExtractToken --> CallApi[Kirim GET /api/tickets/track/:token]
    ShowError[Tampilkan Error: Link Tidak Valid / Expired] --> ClickLink
    RenderLive[Render Live Countdown SLA, Milestone Bar & Bukti] --> Review
    Review --> Confirm
  end

  subgraph Backend["Backend API & Database"]
    CallApi --> ValidateToken{Token Valid & Ada di DB?}
    ValidateToken -- Tidak --> ShowError
    ValidateToken -- Ya --> FetchData[Ambil Data Tiket, SLA Timer & Milestones]
    FetchData --> RenderLive
  end
```

---

### 3.10 Activity Diagram Knowledge Base (SOP & Runbook)
Memodelkan modul repository Standar Operasional Prosedur (SOP) dan runbook teknis. Mendukung pencarian solusi insiden dan penerbitan artikel baru dengan lampiran dokumen resmi (Word/PDF) hingga batas 15 MB.

![Activity Diagram Knowledge Base](./diagrams/02_activity/activity_diagram_knowledge_base.png)

```mermaid
flowchart TD
  subgraph User["User (Admin / IT Engineer)"]
    Start([Start]) --> Search[Buka Menu KB & Cari Kata Kunci Gangguan]
    ReadSOP[Baca Prosedur & Unduh Lampiran Panduan] --> Done([End])
    InputNew[Input Judul, Kategori & Pilih Dokumen Dokumen]
  end

  subgraph ModulKB["Modul Knowledge Base (UI & API)"]
    Search --> FilterQuery[Cari SOP Berdasarkan Kategori & Fulltext]
    CheckFound{SOP Ditemukan?}
    FilterQuery --> CheckFound
    CheckFound -- Ya --> ReadSOP
    CheckFound -- Tidak --> InputNew
    InputNew --> ValidateDoc[Validasi Format Dokumen SOP]
  end

  subgraph Storage["Storage Server & MySQL Database"]
    ValidateDoc --> SaveDisk[Simpan Berkas ke ./uploads/kb/ via Multer]
    SaveDisk --> SaveDB[INSERT INTO knowledge_base & Update Index]
    SaveDB --> Done
  end
```

---

## 4. Sequence Diagram (9 Skenario Aktivitas)

### 4.1 Sequence Diagram Login & Verifikasi JWT
Memperlihatkan interaksi sekuensial pertukaran pesan sinkron dan asinkron antara antarmuka pengguna, pengontrol autentikasi, layanan enkripsi, dan basis data relasional.

![Sequence Diagram Login](./diagrams/03_sequence/sequence_diagram_login.png)

```mermaid
sequenceDiagram
  autonumber
  actor User as Pengguna
  participant View as :LoginView (Vue 3)
  participant Ctrl as :AuthController
  participant Svc as :AuthService
  participant DB as :Database (MySQL)

  User->>View: Input email & password
  View->>View: validateForm()
  View->>Ctrl: POST /api/auth/login { email, password }
  Ctrl->>Svc: authenticate(email, password)
  Svc->>DB: findUnique({ where: { email } })
  DB-->>Svc: Return userRecord (hash, role)
  Svc->>Svc: bcrypt.compare(password, hash)
  Svc->>Svc: jwt.sign({ id, role })
  Svc-->>Ctrl: Return { token, user }
  Ctrl-->>View: HTTP 200 OK { token, role }
  View->>View: setAuthToken() & router.push()
  View-->>User: Tampilkan Dashboard Sesuai Role
```

---


### 4.2 Sequence Diagram Kelola Pengguna & Hash Password Bcrypt
Diagram ini memodelkan interaksi pertukaran pesan saat Admin membuat akun staf helpdesk baru, pemeriksaan duplikasi email di MySQL, pengacakan kata sandi menggunakan pustaka Bcrypt, dan pengembalian respons akun tersanitasi (tanpa membocorkan hash password).

![Sequence Diagram Kelola Pengguna](./diagrams/03_sequence/sequence_diagram_kelola_pengguna.png)

```mermaid
sequenceDiagram
  autonumber
  actor Admin as Admin Helpdesk
  participant View as :UserManageView (Vue)
  participant Ctrl as :UserController
  participant Bcrypt as :BcryptAuthService
  participant DB as :Database (MySQL)

  Admin->>View: Isi Form Pengguna & Pilih Role (ADMIN/ENGINEER)
  View->>View: validateUserInput(email, role)
  View->>Ctrl: POST /api/users { name, email, role, password, phone }
  Ctrl->>DB: findUnique({ where: { email } })
  DB-->>Ctrl: Return null (Email Belum Terdaftar)
  Ctrl->>Bcrypt: hashPassword(rawPassword, saltRounds=10)
  Bcrypt-->>Ctrl: Return hashedPassword ($2a$10$...)
  Ctrl->>DB: INSERT INTO users (name, email, role, password, isActive)
  DB-->>Ctrl: Return user record (sanitized tanpa field password)
  Ctrl-->>View: HTTP 201 Created { success: true, user }
  View-->>Admin: Tampilkan Toast Sukses & Refresh Tabel Pengguna
```

---

### 4.3 Sequence Diagram Registrasi Customer & SLA Policy Binding
Memodelkan registrasi identitas perusahaan, pengikatan kebijakan target waktu respon/resolusi insiden, serta relasi multi-PIC.

![Sequence Diagram Customer & SLA](./diagrams/03_sequence/sequence_diagram_customer_sla.png)

```mermaid
sequenceDiagram
  autonumber
  actor Admin as Admin Helpdesk
  participant View as :CustomerView (Vue)
  participant Ctrl as :CustomerController
  participant Engine as :SlaCalculationEngine
  participant DB as :Database (MySQL)

  Admin->>View: Isi Data Pelanggan & Pilih SLA Tier
  Admin->>View: Tambah Data PIC Kontak Pelanggan
  View->>Ctrl: POST /api/customers { name, slaTier, pics: [...] }
  Ctrl->>Engine: validateSlaTierPolicy(slaTier)
  Engine->>DB: findUnique({ where: { tierName: slaTier } })
  Engine->>DB: createCustomerWithPics(payload)
  DB-->>Engine: Customer & PIC Terdaftar
  Engine-->>Ctrl: Return newCustomerRecord
  Ctrl-->>View: HTTP 201 Created { customer }
  View-->>Admin: Tampilkan Profil Customer & Matrix SLA Aktif
```

---

### 4.4 Sequence Diagram Penanganan Tiket, Milestone & Pause/Resume SLA
Memodelkan pembaruan status pengerjaan tiket, kompresi foto bukti otomatis di sisi browser menggunakan Canvas API sebelum transmisi, pengajuan penangguhan SLA dengan alasan valid, pemulihan timer, dan pencatatan Root Cause Analysis (RCA).

![Sequence Diagram Penanganan Tiket](./diagrams/03_sequence/sequence_diagram_penanganan_tiket.png)

```mermaid
sequenceDiagram
  autonumber
  actor Eng as IT Support Engineer
  participant View as :TicketDetailView
  participant Ctrl as :TicketController
  participant SLA as :SlaService
  participant Mail as :MailService
  participant DB as :Database (MySQL)

  Eng->>View: Buka Halaman Detail Tiket
  View->>Ctrl: GET /api/tickets/:id
  Ctrl->>DB: SELECT * FROM tickets WHERE id = :id
  DB-->>Ctrl: Data Tiket, Relasi Klien, & Riwayat Milestone
  Ctrl-->>View: HTTP 200 OK (Render Detail Tiket & Countdown SLA)
  Eng->>View: Klik 'Mulai Penanganan'
  View->>Ctrl: PUT /api/tickets/:id/status { status: 'IN_PROGRESS' }
  Ctrl->>DB: UPDATE tickets SET status='IN_PROGRESS', respondedAt=NOW()
  
  Eng->>View: Input Milestone & Upload Bukti Foto
  View->>View: compressImageFile(file)
  View->>Ctrl: POST /api/tickets/:id/milestones (FormData)
  Ctrl->>DB: INSERT INTO ticket_milestones (progressPercent, notes, proofFile)

  Eng->>View: Klik 'Pause SLA' (Pilih Alasan Hold)
  View->>Ctrl: POST /api/tickets/:id/pause-sla { pauseReason }
  Ctrl->>SLA: executePauseSla(ticketId, reason)
  SLA->>DB: UPDATE tickets SET isPaused=TRUE, pausedAt=NOW()

  Eng->>View: Klik 'Resume SLA' (Kendala Selesai)
  View->>Ctrl: POST /api/tickets/:id/resume-sla
  Ctrl->>SLA: executeResumeSla(ticketId)
  SLA->>DB: UPDATE tickets SET isPaused=FALSE, totalPausedDurationSec += diff

  Eng->>View: Submit RCA & Resolusi Permanen
  View->>Ctrl: PUT /api/tickets/:id/resolve { rootCause, resolutionStrategy }
  Ctrl->>Mail: sendTicketResolvedNotification(customerEmail, trackingLink)
  Ctrl-->>View: HTTP 200 OK (Tiket Teratasi)
  View-->>Eng: Tampilkan Status RESOLVED & SLA Achieved
```

---


### 4.5 Sequence Diagram Monitoring Dashboard SLA & Metrik Real-time
Diagram ini memodelkan permintaan metrik berkala ke backend, eksekusi query tiket berjalan, perhitungan countdown sisa durasi resolusi per tiket berdasarkan kebijakan kontrak (8x5 Gold / 24x7 Platinum), dan pembaruan visual indikator status pada antarmuka admin.

![Sequence Diagram Dashboard SLA](./diagrams/03_sequence/sequence_diagram_dashboard_sla.png)

```mermaid
sequenceDiagram
  autonumber
  actor Admin as Admin Helpdesk
  participant View as :DashboardView (Vue)
  participant Ctrl as :DashboardController
  participant Engine as :SlaCalculationEngine
  participant DB as :Database (MySQL)

  Admin->>View: Buka Dashboard Helpdesk SLA
  View->>Ctrl: GET /api/dashboard/sla-metrics (Bearer JWT)
  Ctrl->>Engine: calculateSummaryMetrics()
  Engine->>DB: SELECT * FROM tickets WHERE status != 'CLOSED'
  DB-->>Engine: Return activeTickets list & customer contracts
  Engine->>Engine: computeRemainingSlaAndCompliance()
  Engine-->>Ctrl: Return { totalOpen, inProgress, breached, complianceRate }
  Ctrl-->>View: HTTP 200 OK (SLA Summary Metrics JSON)
  View->>View: renderChartsAndCountdownTimers()
  View-->>Admin: Tampilkan Dashboard Visual (Badge Urgent <1 Jam)
```

---


### 4.6 Sequence Diagram Konfigurasi Universal SMTP Gateway & Port Test
Diagram ini memodelkan verifikasi kredensial mail server secara transparan, pelaksanaan negosiasi STARTTLS di port 587 atau SSL di port 465, jabat tangan protokol SMTP dengan respon status server 250 OK, serta penyimpanan konfigurasi ke lingkungan aplikasi.

![Sequence Diagram Konfigurasi SMTP](./diagrams/03_sequence/sequence_diagram_konfigurasi_smtp.png)

```mermaid
sequenceDiagram
  autonumber
  actor Admin as Admin Helpdesk
  participant View as :SettingsView (Vue)
  participant Ctrl as :SettingsController
  participant NodeMail as :NodemailerService
  participant SMTP as :UniversalSmtpServer

  Admin->>View: Input Host, Port (587/465), User, & App Password
  Admin->>View: Klik 'Test Koneksi SMTP'
  View->>Ctrl: POST /api/settings/smtp/test (Kredensial)
  Ctrl->>NodeMail: verifyConnection(smtpConfig)
  NodeMail->>SMTP: TCP Handshake & AUTH LOGIN (Port 587 TLS)
  SMTP-->>NodeMail: 250 OK / 235 Authentication Successful
  NodeMail-->>Ctrl: Return { verified: true, server: 'Ready' }
  Ctrl-->>View: HTTP 200 OK (Indikator Koneksi Hijau)
  Admin->>View: Klik 'Simpan Konfigurasi'
  View->>Ctrl: PUT /api/settings/smtp (Save Settings)
  Ctrl-->>View: HTTP 200 OK (Konfigurasi Disimpan)
  View-->>Admin: Tampilkan Toast 'Gateway SMTP Aktif'
```

---


### 4.7 Sequence Diagram Export Laporan Eksekutif SLA & Audit Trail
Diagram ini memodelkan penarikan data relasional tiket dan riwayat milestone, pembuatan lembar kerja Excel berbasis buffer memori, pencatatan otomatis aktivitas ekspor ke tabel audit log, serta pengaliran (*streaming*) dokumen binary ke peramban pengguna.

![Sequence Diagram Export Laporan](./diagrams/03_sequence/sequence_diagram_export_laporan.png)

```mermaid
sequenceDiagram
  autonumber
  actor Admin as Admin Helpdesk
  participant View as :ReportsView (Vue)
  participant Ctrl as :ReportController
  participant Excel as :ExcelExportEngine
  participant DB as :Database (MySQL)

  Admin->>View: Pilih Rentang Tanggal, Filter Pelanggan & Format XLSX
  Admin->>View: Klik 'Export Laporan SLA'
  View->>Ctrl: GET /api/reports/tickets/export?startDate=...&format=xlsx
  Ctrl->>DB: SELECT t.*, c.name, m.* FROM tickets t JOIN customers c ...
  DB-->>Ctrl: Return recordset riwayat tiket & metrik durasi SLA
  Ctrl->>Excel: generateWorkbook(dataset, summarySlaMetrics)
  Excel-->>Ctrl: Return binaryBuffer (.xlsx workbook)
  Ctrl->>DB: INSERT INTO audit_logs (action='EXPORT_SLA_REPORT', adminId)
  Ctrl-->>View: Stream binary (Content-Disposition: attachment; filename=...)
  View-->>Admin: Berkas Laporan Eksekutif Terunduh ke Komputer Klien
```

---

### 4.8 Sequence Diagram Monitoring Tiket via Token Magic Link Anti-IDOR
Memperlihatkan alur inspeksi tiket tanpa otentikasi kata sandi konvensional, di mana integritas data dijamin melalui verifikasi kunci token kriptografis.

![Sequence Diagram Monitoring Customer](./diagrams/03_sequence/sequence_diagram_monitoring_customer.png)

```mermaid
sequenceDiagram
  autonumber
  actor Cust as Customer / Klien
  participant View as :PublicTrackView (Vue)
  participant Ctrl as :PublicApiController
  participant Svc as :TicketService
  participant DB as :Database (MySQL)

  Cust->>View: Klik Magic Link (/track/:token)
  View->>View: parseRouteParams(token)
  View->>Ctrl: GET /api/tickets/track/:token
  Ctrl->>Svc: getTicketByTrackingToken(token)
  Svc->>DB: findUnique({ where: { trackingToken }, include: { milestones } })
  DB-->>Svc: Return ticketRecord & milestones
  Svc->>Svc: sanitizePublicPayload()
  Svc-->>Ctrl: Return sanitizedTicket
  Ctrl-->>View: HTTP 200 OK { ticket, milestones, slaCountDown }
  View->>View: startRealtimeCountdownTimer()
  View-->>Cust: Tampilkan Progress Bar & Status Terkini
```

---

### 4.9 Sequence Diagram Publikasi SOP Knowledge Base & Upload Dokumen
Memodelkan mekanisme penulisan panduan perbaikan insiden dan proses unggah dokumen pendukung resmi (Word/PDF hingga 15 MB) melalui stream Multer ke direktori fisik server.

![Sequence Diagram Knowledge Base](./diagrams/03_sequence/sequence_diagram_knowledge_base.png)

```mermaid
sequenceDiagram
  autonumber
  actor Eng as IT Support Engineer
  participant View as :KnowledgeBaseView
  participant Ctrl as :KbController
  participant Upload as :MulterUploadService
  participant DB as :Database (MySQL)

  Eng->>View: Isi Judul, Kategori, & Pilih File SOP
  View->>View: validateFileFormatAndSize(file)
  View->>Ctrl: POST /api/knowledge-base (FormData)
  Ctrl->>Upload: upload.single('document')
  Upload->>Upload: fs.writeFile('./uploads/kb/...')
  Upload-->>Ctrl: Return { filename, size, path }
  Ctrl->>Ctrl: generateKbCode() ('KB-1025')
  Ctrl->>DB: INSERT INTO knowledge_base (kbCode, title, pdfAttachmentUrl, ...)
  DB-->>Ctrl: Record SOP Baru Berhasil Disimpan
  Ctrl-->>View: HTTP 201 Created { kbArticle }
  View-->>Eng: Toast 'SOP Berhasil Diterbitkan' & Refresh List
```

---

## 5. Class Diagram Arsitektur Perangkat Lunak

Class Diagram berikut memodelkan struktur logika berorientasi objek dalam sistem Helpdesk Ticketing, yang disusun berdasarkan pola arsitektur berlapis (*Layered Architecture*):
1. **Presentation / Controller Layer:** Bertanggung jawab menerima HTTP request, validasi input, dan memetakan respon status HTTP (`AuthController`, `TicketController`, `CustomerController`, `KnowledgeBaseController`, `MailController`, `PublicTrackController`).
2. **Business Logic / Service Layer:** Mengelola aturan bisnis utama sistem seperti perhitungan durasi jam operasional SLA, kalkulasi penangguhan, kompresi berkas, dan pengiriman email (`AuthService`, `TicketService`, `SlaService`, `MailService`, `KnowledgeBaseService`).
3. **Data Access / Entity Layer (Prisma ORM):** Memetakan entitas relasional tabel MySQL ke objek model JavaScript (`User`, `Customer`, `CustomerPic`, `Ticket`, `TicketMilestone`, `SlaPolicy`, `KnowledgeBase`, `AuditLog`).

![Class Diagram](./diagrams/04_class/class_diagram.png)

```mermaid
classDiagram
  direction TB

  class AuthController {
    -authService: AuthService
    +login(req, res): Promise
    +me(req, res): Promise
  }

  class TicketController {
    -ticketService: TicketService
    -slaService: SlaService
    +createTicket(req, res): Promise
    +getTickets(req, res): Promise
    +addMilestone(req, res): Promise
    +pauseSla(req, res): Promise
    +resumeSla(req, res): Promise
    +resolveTicket(req, res): Promise
  }

  class CustomerController {
    -customerService: CustomerService
    +getCustomers(req, res): Promise
    +createCustomer(req, res): Promise
    +addPic(req, res): Promise
  }

  class KnowledgeBaseController {
    -kbService: KnowledgeBaseService
    +getArticles(req, res): Promise
    +createArticle(req, res): Promise
    +downloadDocument(req, res): Promise
  }

  class MailController {
    -mailService: MailService
    +getSmtpConfig(req, res): Promise
    +updateSmtpConfig(req, res): Promise
    +testSmtpConnection(req, res): Promise
  }

  class AuthService {
    -jwtSecret: String
    -saltRounds: Int
    +authenticate(email, pass): Object
    +generateToken(user): String
    +verifyToken(token): Object
  }

  class TicketService {
    -slaService: SlaService
    -mailService: MailService
    +create(data): Ticket
    +updateStatus(id, st): Ticket
    +addMilestone(id, data): Milestone
    +resolve(id, rca): Ticket
  }

  class SlaService {
    +calculateDeadlines(tier, sev): Object
    +pauseTimer(ticketId, reason): Object
    +resumeTimer(ticketId): Object
    +checkBreach(): void
  }

  class MailService {
    -transporter: Transporter
    +sendTicketCreatedMail(t): Promise
    +sendAssignedMail(t, eng): Promise
    +sendResolvedMail(t): Promise
    +testConnection(): Promise
  }

  class User {
    +id: Int
    +name: String
    +email: String
    +role: String
    +password: String
    +isActive: Boolean
    +validatePassword(pass): Boolean
    +isAdmin(): Boolean
  }

  class Customer {
    +id: Int
    +name: String
    +industry: String
    +slaTier: String
    +address: String
    +isActive: Boolean
    +hasPlatinumSla(): Boolean
  }

  class CustomerPic {
    +id: Int
    +customerId: Int
    +name: String
    +phone: String
    +email: String
    +getContactInfo(): String
  }

  class Ticket {
    +id: Int
    +ticketNumber: String
    +customerId: Int
    +severity: String
    +status: String
    +trackingToken: String
    +assignedToId: Int
    +responseDeadline: DateTime
    +resolutionDeadline: DateTime
    +isPaused: Boolean
    +pausedAt: DateTime
    +totalPausedDurationSec: Int
    +rootCause: String
    +resolutionStrategy: String
    +isResponseBreached(): Boolean
    +isResolutionBreached(): Boolean
  }

  class TicketMilestone {
    +id: Int
    +ticketId: Int
    +stepName: String
    +status: String
    +progressPercent: Int
    +proofFile: String
    +timestampUtc: DateTime
    +getProofUrl(): String
  }

  class SlaPolicy {
    +id: Int
    +tierName: String
    +operatingHours: String
    +p1ResponseHours: Float
    +p1ResolutionHours: Float
    +isActive: Boolean
  }

  AuthController ..> AuthService
  TicketController ..> TicketService
  TicketController ..> SlaService
  CustomerController ..> Customer
  KnowledgeBaseController ..> KnowledgeBaseService
  MailController ..> MailService

  TicketService ..> Ticket
  TicketService ..> SlaService
  TicketService ..> MailService

  Customer "1" *-- "1..*" CustomerPic : has
  User "1" --> "0..*" Ticket : assignedTo
  Customer "1" --> "0..*" Ticket : requestedBy
  Ticket "1" *-- "0..*" TicketMilestone : contains
```

---

## 6. Entity Relationship Diagram (ERD & Physical Data Model)

### 6.1 Tahapan Normalisasi Basis Data (1NF, 2NF, 3NF)

Tahapan normalisasi dilakukan secara berjenjang untuk menghilangkan anomali penyisipan (*insert*), pembaruan (*update*), dan penghapusan (*delete*) serta redundansi data dari berkas keluhan mentah (UNF) hingga skema 3NF relasional MySQL aktual:

1. **Bentuk Tidak Ternormalisasi (UNF / Unnormalized Form)**:
   Data tiket dan keluhan awal berada dalam format spreadsheet/dokumen tunggal yang mengandung *repeating groups* (riwayat progres troubleshooting `milestones`) dan atribut multivalued.
2. **Bentuk Normal Pertama (1NF / First Normal Form)**:
   Menghilangkan *repeating group* sehingga seluruh atribut bernilai skalar atomik tunggal. Membentuk *Primary Key Komposit Sementara* `(ticketNumber, milestoneId)`. Terdapat masalah ketergantungan parsial (*Partial Dependency*) karena data tiket utama hanya bergantung pada `ticketNumber`.
3. **Bentuk Normal Kedua (2NF / Second Normal Form)**:
   Mendekomposisi tabel berdasarkan ketergantungan fungsional penuh pada Primary Key:
   - `TABLE: TICKETS (Header Transaksi)` dengan PK `ticketId, ticketNumber`.
   - `TABLE: TICKET_MILESTONES (Detail Progres)` dengan PK `milestoneId`, FK `ticketId`.
   Terdapat masalah ketergantungan transitif (*Transitive Dependency*), di mana PIC transitif terhadap customer, akun staf teknisi transitif terhadap ID user, dan matriks SLA transitif terhadap tier kontrak.
4. **Bentuk Normal Ketiga (3NF / Third Normal Form - Skema Produksi Aktual)**:
   Menghilangkan seluruh ketergantungan transitif dengan memecah entitas menjadi 10 tabel terstandarisasi yang siap diimplementasikan pada MySQL melalui Prisma ORM:
   - **Tabel Master & Referensi**: `users` (RBAC skalar `'ADMIN'` / `'ENGINEER'`), `customers`, `customer_pics`, `sla_policies`, `kb_options`, dan `industry_sectors`.
   - **Tabel Transaksional Inti**: `tickets` (mencakup batas SLA, state hold `isPaused`, `pausedAt`, `pauseReason`, `totalPausedDurationSec`, serta bukti lampiran berkas).
   - **Tabel Relasional & Riwayat**: `ticket_milestones`, `knowledge_base`, dan `audit_logs`.

![Tahapan Normalisasi Basis Data](./diagrams/05_database/diagram_normalisasi.png)

---

### 6.2 Entity Relationship Diagram (ERD Konseptual Notasi Chen)

Diagram ERD konseptual menyajikan pemodelan semantik data Helpdesk menggunakan Notasi Chen terstandarisasi Enterprise Architect, memisahkan secara tegas antara entitas bisnis (persegi panjang biru), relasi kata kerja (*relationship verbs* pada belah ketupat kuning), atribut data (elips dengan penandaan garis bawah pada *Primary Key*), serta derajat kardinalitas (1 : N):
- **Entitas Utama**: `USERS`, `CUSTOMERS`, `CUSTOMER_PICS`, `TICKETS`, `TICKET_MILESTONES`.
- **Relasi Semantik Bisnis**:
  - `CUSTOMERS` --[1 : N, MEMILIKI]--> `CUSTOMER_PICS`
  - `CUSTOMERS` --[1 : N, MENGAJUKAN]--> `TICKETS`
  - `CUSTOMER_PICS` --[1 : N, MELAPORKAN]--> `TICKETS`
  - `USERS` --[1 : N, MEMBUAT]--> `TICKETS`
  - `KB_OPTIONS` --[1 : N, KLASIFIKASI]--> `TICKETS`
  - `TICKETS` --[1 : N, MEMILIKI]--> `TICKET_MILESTONES`
- **Entitas Master & Jejak Audit Pendukung**: `SLA_POLICIES`, `INDUSTRY_SECTORS`, `KNOWLEDGE_BASE`, `AUDIT_LOGS`.

![Entity Relationship Diagram](./diagrams/05_database/erd_diagram.png)

---

### 6.3 Relasi Antar Tabel (Physical Data Model / PDM MySQL 3NF)

Diagram Relasi Antar Tabel (*Physical Data Model*) memvisualisasikan skema fisik basis data relasional MySQL aktual sistem Helpdesk PT Global Transformasi Teknologi yang telah dinormalisasi penuh hingga 3NF. Seluruh tabel dilengkapi tipe data fisik riil (`INT AUTO_INC`, `VARCHAR`, `TINYINT`, `DATETIME`), penataan badge `[PK]` (kuning) dan `[FK]` (biru) yang presisi rata vertikal, serta garis relasi *Crow's Foot Notation* yang menghubungkan tabel dari sisi luar tanpa memotong teks atau banner Enterprise Architect:
- **`users`:** Akun pengguna sistem dengan role skalar (`'ADMIN'`, `'ENGINEER'`).
- **`customers`:** Profil korporasi klien dengan binding kontrak `slaTier` ('8x5 GOLD' / '24x7 PLATINUM').
- **`customer_pics`:** Narahubung representatif klien (`customerId` FK).
- **`tickets`:** Entitas transaksional utama yang merekam nomor tiket unik, foreign keys relasional (`customerId`, `customerPicId`, `categoryId`, `createdById`, `assignedToId`), status, token pelacakan IDOR-proof, deadline respon/resolusi, state pause SLA, dan RCA.
- **`ticket_milestones`:** Riwayat log milestone progres penanganan tiket (`ticketId` FK, `actorId` FK) beserta lampiran berkas bukti penyelesaian.
- **`sla_policies`:** Parameter operasional matriks SLA durasi target respon dan resolusi.
- **`kb_options`:** Master tipe dan kategori tiket dinamis.
- **`industry_sectors`:** Klasifikasi sektor industri pelanggan.
- **`knowledge_base`:** SOP dan referensi runbook penanganan insiden.
- **`audit_logs`:** Log pencatatan transaksi audit keamanan dan operasional sistem.

![Relasi Antar Tabel Basis Data MySQL](./diagrams/05_database/relasi_tabel_diagram.png)

```mermaid
erDiagram
  users ||--o{ tickets : "creates / assignedTo"
  users ||--o{ ticket_milestones : "logs"
  customers ||--|{ customer_pics : "has"
  customers ||--o{ tickets : "requests"
  customer_pics ||--o{ tickets : "reports"
  tickets ||--o{ ticket_milestones : "contains"
  kb_options ||--o{ tickets : "categorizes"

  users {
    int id PK
    string name
    string email UK
    string role
    string password
    string phone
    boolean isActive
    datetime createdAt
    datetime updatedAt
  }

  customers {
    int id PK
    string name
    string industry
    string slaTier
    text address
    string ticketQuota
    boolean isActive
    datetime createdAt
    datetime updatedAt
  }

  customer_pics {
    int id PK
    int customerId FK
    string name
    string phone
    string email
    datetime createdAt
  }

  tickets {
    int id PK
    string ticketNumber UK
    int customerId FK
    int customerPicId FK
    int categoryId FK
    string severity
    string title
    text description
    string status
    string trackingToken UK
    int createdById FK
    int assignedToId FK
    datetime responseDeadline
    datetime resolutionDeadline
    datetime respondedAt
    datetime resolvedAt
    datetime closedAt
    boolean isPaused
    datetime pausedAt
    string pauseReason
    int totalPausedDurationSec
    text rootCause
    text resolutionStrategy
    datetime createdAt
  }

  ticket_milestones {
    int id PK
    int ticketId FK
    string stepName
    string status
    int actorId FK
    int progressPercent
    text notes
    string proofFile
    datetime timestampUtc
  }

  sla_policies {
    int id PK
    string tierName UK
    string operatingHours
    float p1ResponseHours
    float p1ResolutionHours
    float p2ResponseHours
    float p2ResolutionHours
    boolean isActive
  }

  knowledge_base {
    int id PK
    string kbCode UK
    string title
    string category
    string author
    string pdfAttachmentUrl
    string documentName
    string documentSize
    int viewsCount
    datetime createdAt
  }

  audit_logs {
    int id PK
    string userName
    string role
    string action
    string entityType
    string entityId
    text description
    datetime timestampUtc
  }
```

---

## 7. Ringkasan Berkas Hasil Render (300 DPI Print-Ready)

Semua berkas diagram telah digenerate dan disimpan ke direktori dokumentasi resmi proyek:

| No | Kategori Model UML | Nama Diagram UML / Basis Data | Lokasi File PNG (High-Res 300 DPI) | Resolusi Pixel |
| :---: | :--- | :--- | :--- | :---: |
| 1 | **Use Case Model** | Use Case Diagram (17 Modul Fungsional) | [`use_case_diagram.png`](./diagrams/01_use_case/use_case_diagram.png) | 4374 × 3234 px |
| 2 | **Activity Model** | Activity Diagram: Alur Sistem Usulan (5 Swimlanes) | [`activity_diagram_sistem_usulan.png`](./diagrams/02_activity/activity_diagram_sistem_usulan.png) | 4344 × 3294 px |
| 3 | **Activity Model** | Activity Diagram: Login Pengguna & RBAC | [`activity_diagram_login.png`](./diagrams/02_activity/activity_diagram_login.png) | 3594 × 2754 px |
| 4 | **Activity Model** | Activity Diagram: Kelola Pengguna & Hak Akses | [`activity_diagram_kelola_pengguna.png`](./diagrams/02_activity/activity_diagram_kelola_pengguna.png) | 3594 × 2754 px |
| 5 | **Activity Model** | Activity Diagram: Customer & Binding SLA Tier | [`activity_diagram_customer_sla.png`](./diagrams/02_activity/activity_diagram_customer_sla.png) | 3594 × 2754 px |
| 6 | **Activity Model** | Activity Diagram: Penanganan Tiket & SLA Flow | [`activity_diagram_penanganan_tiket.png`](./diagrams/02_activity/activity_diagram_penanganan_tiket.png) | 4044 × 3144 px |
| 7 | **Activity Model** | Activity Diagram: Monitoring Dashboard SLA | [`activity_diagram_dashboard_sla.png`](./diagrams/02_activity/activity_diagram_dashboard_sla.png) | 3594 × 2754 px |
| 8 | **Activity Model** | Activity Diagram: Konfigurasi Universal SMTP | [`activity_diagram_konfigurasi_smtp.png`](./diagrams/02_activity/activity_diagram_konfigurasi_smtp.png) | 3594 × 2754 px |
| 9 | **Activity Model** | Activity Diagram: Export Laporan Eksekutif SLA | [`activity_diagram_export_laporan.png`](./diagrams/02_activity/activity_diagram_export_laporan.png) | 3594 × 2754 px |
| 10 | **Activity Model** | Activity Diagram: Monitoring Tiket Customer | [`activity_diagram_monitoring_customer.png`](./diagrams/02_activity/activity_diagram_monitoring_customer.png) | 3594 × 2754 px |
| 11 | **Activity Model** | Activity Diagram: Knowledge Base SOP | [`activity_diagram_knowledge_base.png`](./diagrams/02_activity/activity_diagram_knowledge_base.png) | 3594 × 2754 px |
| 12 | **Sequence Model** | Sequence Diagram: Login & JWT Role | [`sequence_diagram_login.png`](./diagrams/03_sequence/sequence_diagram_login.png) | 4254 × 2454 px |
| 13 | **Sequence Model** | Sequence Diagram: Kelola Pengguna & Hash Bcrypt | [`sequence_diagram_kelola_pengguna.png`](./diagrams/03_sequence/sequence_diagram_kelola_pengguna.png) | 4254 × 2454 px |
| 14 | **Sequence Model** | Sequence Diagram: Customer & SLA Binding | [`sequence_diagram_customer_sla.png`](./diagrams/03_sequence/sequence_diagram_customer_sla.png) | 4254 × 2454 px |
| 15 | **Sequence Model** | Sequence Diagram: Penanganan & Pause SLA | [`sequence_diagram_penanganan_tiket.png`](./diagrams/03_sequence/sequence_diagram_penanganan_tiket.png) | 4734 × 3114 px |
| 16 | **Sequence Model** | Sequence Diagram: Dashboard SLA & Real-time Metrics | [`sequence_diagram_dashboard_sla.png`](./diagrams/03_sequence/sequence_diagram_dashboard_sla.png) | 4254 × 2454 px |
| 17 | **Sequence Model** | Sequence Diagram: Konfigurasi Universal SMTP | [`sequence_diagram_konfigurasi_smtp.png`](./diagrams/03_sequence/sequence_diagram_konfigurasi_smtp.png) | 4254 × 2454 px |
| 18 | **Sequence Model** | Sequence Diagram: Export Laporan & Audit Trail | [`sequence_diagram_export_laporan.png`](./diagrams/03_sequence/sequence_diagram_export_laporan.png) | 4254 × 2454 px |
| 19 | **Sequence Model** | Sequence Diagram: Monitoring via Magic Link | [`sequence_diagram_monitoring_customer.png`](./diagrams/03_sequence/sequence_diagram_monitoring_customer.png) | 4254 × 2454 px |
| 20 | **Sequence Model** | Sequence Diagram: Publikasi SOP & Upload | [`sequence_diagram_knowledge_base.png`](./diagrams/03_sequence/sequence_diagram_knowledge_base.png) | 4254 × 2454 px |
| 21 | **Structural Model** | Class Diagram Arsitektur Perangkat Lunak | [`class_diagram.png`](./diagrams/04_class/class_diagram.png) | 5574 × 3594 px |
| 22 | **Data Model** | Tahapan Normalisasi Basis Data (1NF, 2NF, 3NF) | [`diagram_normalisasi.png`](./diagrams/05_database/diagram_normalisasi.png) | 4272 × 2082 px |
| 23 | **Data Model** | Entity Relationship Diagram (ERD Konseptual Chen) | [`erd_diagram.png`](./diagrams/05_database/erd_diagram.png) | 4392 × 2592 px |
| 24 | **Data Model** | Relasi Antar Tabel (Physical Data Model MySQL) | [`relasi_tabel_diagram.png`](./diagrams/05_database/relasi_tabel_diagram.png) | 4272 × 2772 px |

---
*Dokumentasi ini disusun secara otomatis dan diverifikasi sesuai arsitektur produksi sistem Helpdesk PT Global Transformasi Teknologi (2026).*
