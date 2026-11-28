# Enterprise Architect UML Modeling Artifacts

Direktori ini berisi berkas model arsitektur sistem berbasis **Sparx Systems Enterprise Architect (EA)** yang sepenuhnya sinkron dengan Laporan Kerja Praktek, diagram UML terkini, dan implementasi kode:

## Daftar Berkas:
1. 📄 **[PANDUAN_STANDAR_UML_ENTERPRISE_ARCHITECT.md](file:///d:/Unpam/Semester%206/KP/Ticketing-helpdesk/dev_utilities/docs/enterprise-architect/PANDUAN_STANDAR_UML_ENTERPRISE_ARCHITECT.md)**  
   *Panduan standar dan cetak biru (blueprint) untuk mengimpor dan merancang model UML berstandar Enterprise Architect.*
2. 📦 **[Enterprise_Architect_Helpdesk_GTT.xml](file:///d:/Unpam/Semester%206/KP/Ticketing-helpdesk/dev_utilities/docs/enterprise-architect/Enterprise_Architect_Helpdesk_GTT.xml)**  
   *Berkas model XML format Sparx Systems EA (1.045 elemen UML).*
3. 📦 **[Enterprise_Architect_Helpdesk_GTT.xmi](file:///d:/Unpam/Semester%206/KP/Ticketing-helpdesk/dev_utilities/docs/enterprise-architect/Enterprise_Architect_Helpdesk_GTT.xmi)**  
   *Berkas model XMI 2.1 / UML 2.1 standar OMG untuk diimpor ke Enterprise Architect (`Ctrl + Alt + I` atau `Publish -> Model Exchange -> Import XMI`).*

## Paket Model yang Termuat dalam Berkas XMI:
- **01. Use Case Model**: 3 Aktor (Admin, Engineer, Customer PIC), 17 Modul Use Case, dan Asosiasi Lengkap.
- **02. Activity Model**: Alur Sistem Berjalan, Alur Sistem Usulan (5 Swimlanes), serta 9 Activity Diagram Fungsional Terkini.
- **03. Sequence Model**: 9 Sequence Diagram Terkini (Interaksi Objek, Lifeline, Messages) + 3 Sequence Diagram Legacy (Draft Awal).
- **04. Class Model**: Arsitektur Perangkat Lunak 3-Tier MVC (Controllers, Services, dan Domain Entities dengan method & attributes).
- **05. Data Model**: 15 Tabel Basis Data MySQL, Kolom Tipe Data, Primary Key [PK], Foreign Key [FK], dan Relasi Kardinalitas 1:N.
- **06. Software Flowchart**: Logika Prosedural Algoritma Sistem Usulan (16 node alur eksekusi).
- **07. Archive Legacy Models**: Koleksi Model Draf Awal terdahulu untuk ketertelusuran akademik.

## Script Generator:
- 🛠️ **[generate_ea_xmi.py](file:///d:/Unpam/Semester%206/KP/Ticketing-helpdesk/dev_utilities/scripts/generate_ea_xmi.py)**: Skrip Python untuk meregenerasi berkas XML/XMI secara otomatis.

