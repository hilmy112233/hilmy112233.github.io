/* ID/EN toggle — default Bahasa Indonesia; choice saved in localStorage. */
(function(){
"use strict";
var DICT = {
"Hilmy Abdurrahman Darmawan — IoT Developer · Mobile Developer · System Analyst (CSA) · Perakitan & Pengkabelan Panel": "Hilmy Abdurrahman Darmawan — IoT Developer · Mobile Developer · System Analyst (CSA) · Panel Assembly & Wiring",
"Tentang": "About",
"Keahlian": "Skills",
"Pengalaman": "Experience",
"Proyek": "Projects",
"Kontak": "Contact",
"Unduh CV": "Download CV",
"Indonesia (PDF)": "Indonesian (PDF)",
"Teknisi Panel & IoT": "Panel & IoT Technician",
"Umum / Generalist": "General / Generalist",
"IOT DEVELOPER · MOBILE DEVELOPER · CERTIFIED SYSTEM ANALYST (CSA) · PERAKITAN & PENGKABELAN PANEL · BANDUNG": "IOT DEVELOPER · MOBILE DEVELOPER · CERTIFIED SYSTEM ANALYST (CSA) · PANEL ASSEMBLY & WIRING · BANDUNG",
"IoT & Mobile Developer yang merakit perangkat kerasnya sendiri.": "An IoT & Mobile Developer who builds his own hardware.",
"Utama:": "Primary:",
"— juga terbuka untuk peran": "— also open to",
"web developer": "web developer",
", dan": ", and",
"teknisi panel & instrumentasi": "panel & instrumentation technician roles",
"Lulusan Teknik Informatika Universitas Komputer Indonesia (UNIKOM, IPK 3.47) dan Certified System Analyst (BNSP). Saya membangun antarmuka beserta sistem di belakangnya — dan saya juga merakit panel kontrol dengan tangan sendiri: memotong dan melubangi pelat, mengukur lalu memotong kabel. Tujuh panel dirakit dan dikabel untuk Smart Greenhouse Kementerian Pertanian, telemetri MQTT TLS yang aman ke Django/PostgreSQL, serta aplikasi mobile lintas platform dengan Flutter.": "An Informatics Engineering graduate of Universitas Komputer Indonesia (UNIKOM, GPA 3.47) and a Certified System Analyst (BNSP). I build interfaces and the systems behind them — and I also assemble control panels with my own hands: cutting and drilling plates, measuring and cutting cables. Seven panels assembled and wired for the Ministry of Agriculture's Smart Greenhouse, secure MQTT-over-TLS telemetry to Django/PostgreSQL, and cross-platform mobile apps with Flutter.",
"Lihat proyeknya →": "See the projects →",
"Baca perjalanannya ↓": "Read my journey ↓",
"Halo, saya Hilmy.": "Hi, I'm Hilmy.",
"Saya IoT Developer, Mobile App Developer, Certified System Analyst (CSA), dan pengrakit panel kontrol yang berbasis di Bandung, Indonesia.": "I'm an IoT Developer, Mobile App Developer, Certified System Analyst (CSA), and control-panel assembler based in Bandung, Indonesia.",
"Saya membangun antarmuka beserta sistem di belakangnya, dan saya sudah merakit panel kontrol dengan tangan sendiri — memotong dan melubangi pelat, mengukur lalu menyambung setiap kabel. Saya merakit dan mengkabel tujuh panel untuk Smart Greenhouse Kementerian Pertanian lalu mengujinya di lokasi, mengembangkan aplikasi mobile kelas produksi dengan Flutter (Dart) selama magang di PT Lattice Teknologi Mandiri, dan membangun telemetri kendaraan di ESP32.": "I build interfaces and the systems behind them, and I've assembled control panels with my own hands — cutting and drilling plates, measuring and connecting every cable. I assembled and wired seven panels for the Ministry of Agriculture's Smart Greenhouse and tested them on site, developed a production-grade mobile app with Flutter (Dart) during my internship at PT Lattice Teknologi Mandiri, and built vehicle telemetry on the ESP32.",
"Selama kontrak sebagai IoT Support & Testing Engineer di proyek Smart Greenhouse Kementerian Pertanian, saya mendampingi operator yang kebingungan membedakan mode online dan offline, serta kapan menyalakan irigasi atau menutup naungan. Saya membantu membuat panel kontrol jelas dengan indikator status yang mudah dibaca dan kontrol satu klik, mendukung instalasi dan commissioning di tujuh lokasi, serta menguji mode operasi dan menangani troubleshooting di lapangan. Pendekatan ini lahir dari kebiasaan saya mendengarkan pengguna dulu — seperti saat saya mengubah indikator bensin dari bar menjadi angka yang nyata di skripsi — agar teknologi terasa membantu, bukan membingungkan.": "During my contract as an IoT Support & Testing Engineer on the Ministry of Agriculture's Smart Greenhouse project, I assisted operators who were confused about telling online and offline modes apart, and about when to start irrigation or close the shading. I helped make the control panel clear, with an easy-to-read status indicator and one-click controls, supported installation and commissioning at seven sites, and tested operating modes and handled field troubleshooting. This approach comes from my habit of listening to users first — like when I turned the fuel indicator from a bar into a real number in my thesis — so technology feels helpful, not confusing.",
"S.Kom Teknik Informatika, Universitas Komputer Indonesia (UNIKOM) · IPK 3.47 / 4.00 · Certified System Analyst (CSA) — BNSP": "B.Sc. Informatics Engineering, Universitas Komputer Indonesia (UNIKOM) · GPA 3.47 / 4.00 · Certified System Analyst (CSA) — BNSP",
"Dua keahlian, satu orang": "Two skill sets, one person",
"Menjembatani perangkat keras, komunikasi cloud, antarmuka mobile, dan arsitektur perangkat lunak yang terstruktur.": "Bridging hardware, cloud communication, mobile interfaces, and structured software architecture.",
"IoT, Embedded & Perangkat Keras": "IoT, Embedded & Hardware",
"Fabrikasi panel, pengabelan, dan pengujian lapangan": "Panel fabrication, wiring, and field testing",
"Pengerjaan pelat panel: menandai, memotong, dan melubangi dudukan komponen": "Panel plate work: marking, cutting, and drilling component mounts",
"Pengabelan: mengukur panjang jalur, memotong, mengupas, menyolder, crimp & klem": "Wiring: measuring run lengths, cutting, stripping, soldering, crimping & clamping",
"Pemasangan komponen, perakitan panel & instalasi di lokasi": "Component mounting, panel assembly & on-site installation",
"Pengujian peralihan mode & fail-over · reproduksi gangguan dan pelaporannya": "Mode-switching & fail-over testing · fault reproduction and reporting",
"Relay, saklar changeover, MCB & pengabelan listrik industri": "Relays, changeover switches, MCBs & industrial electrical wiring",
"(level uji & dukung)": "(testing & support level)",
"Software, Mobile & Sistem": "Software, Mobile & Systems",
"Pengembangan aplikasi, API, dan analisis sistem": "App development, APIs, and systems analysis",
"REST API · JSON · Postman · Docker (dasar)": "REST API · JSON · Postman · Docker (basics)",
"Data: PostgreSQL, MySQL, MongoDB · Redis · REST API": "Data: PostgreSQL, MySQL, MongoDB · Redis · REST API",
"Perjalanan sampai sekarang": "My journey so far",
"Tiap peran bisa dibuka untuk melihat detail lengkapnya — sedalam LinkedIn saya, tanpa perlu menggulir jauh.": "Each role can be opened for full details — as deep as my LinkedIn, without scrolling far.",
"Jan 2023 – Sep 2025": "Jan 2023 – Sep 2025",
"KONTRAK": "CONTRACT",
"BAB 1 · IOT INDUSTRI & PERTANIAN CERDAS": "CHAPTER 1 · INDUSTRIAL IOT & SMART AGRICULTURE",
"Smart Greenhouse Kementerian Pertanian (Team Aligness)": "Ministry of Agriculture Smart Greenhouse (Team Aligness)",
"Panel Assembler, Wirer & Tester (Kontrak / Berbasis Proyek) · Subang & Sumedang": "Panel Assembler, Wirer & Tester (Contract / Project-Based) · Subang & Sumedang",
"Merakit tujuh panel kontrol dengan tangan untuk penerapan pertanian presisi — pengerjaan pelat, pengabelan, perakitan — lalu memasang dan mengujinya di lokasi.": "Hand-assembled seven control panels for a precision-agriculture deployment — plate work, wiring, assembly — then installed and tested them on site.",
"Memotong dan melubangi pelat panel untuk setiap komponen, menyesuaikan tiap lubang dengan ukuran komponennya dan menyisakan ruang untuk kabel di belakangnya.": "Cut and drilled the panel plate for every component, sizing each hole to its component and leaving room for the cables behind it.",
"Mengukur, memotong, dan menyambung seluruh pengabelan panel — menyolder sambungan, crimp dan klem terminal, lalu merapikan jalur kabel agar enclosure bisa ditutup.": "Measured, cut, and connected all the panel wiring — soldering joints, crimping and clamping terminals, then dressing the cable runs so the enclosure could close.",
"Merakit dan memasang tujuh panel kontrol di lokasi greenhouse Subang dan Sumedang.": "Assembled and installed seven control panels at greenhouse sites in Subang and Sumedang.",
"Menguji peralihan mode manual/otomatis pada panel yang saya rakit sendiri, dan melaporkan bahwa dua dari tujuh lokasi akhirnya berjalan pada jalur fail-safe manual.": "Tested manual/automatic mode switching on the panels I assembled myself, and reported that two of the seven sites ultimately run on the manual fail-safe path.",
"Detail lengkap — apa yang saya kerjakan, dan apa yang tim rancang": "Full details — what I did, and what the team designed",
"Yang saya pegang": "What I handled",
"Fabrikasi pelat panel: menandai dan memotong setiap lubang komponen di tujuh enclosure.": "Panel plate fabrication: marking and cutting every component hole across seven enclosures.",
"Pengabelan: panjang jalur diukur per konduktor, dipotong dan dikupas sesuai ukuran, disolder atau di-crimp lalu diklem, kemudian dirapikan agar ada jarak aman.": "Wiring: run lengths measured per conductor, cut and stripped to size, soldered or crimped then clamped, then dressed to keep safe clearance.",
"Pemasangan komponen, perakitan panel, instalasi di lokasi, dan pengujian peralihan mode pada perangkat keras yang sudah jadi.": "Component mounting, panel assembly, on-site installation, and mode-switching tests on the finished hardware.",
"Yang tim rancang (terdokumentasi, bukan milik saya)": "What the team designed (documented, not mine)",
"Pemilihan komponen, skematik kelistrikan, rating MCB, dan arsitektur daya — Ega dan Luthfi.": "Component selection, electrical schematics, MCB ratings, and power architecture — Ega and Luthfi.",
"Firmware panel ESP32/FreeRTOS dengan aturan three-strike untuk arbitrase mode — Ega dan Dendi.": "ESP32/FreeRTOS panel firmware with a three-strike rule for mode arbitration — Ega and Dendi.",
"Node sensor pada protokol biner fixed-offset khusus dengan pembaruan firmware OTA — Dendi.": "Sensor nodes on a custom fixed-offset binary protocol with OTA firmware updates — Dendi.",
"Agu 2025 – Jan 2026": "Aug 2025 – Jan 2026",
"MAGANG": "INTERNSHIP",
"BAB 2 · PENGEMBANGAN MOBILE ENTERPRISE": "CHAPTER 2 · ENTERPRISE MOBILE DEVELOPMENT",
"Frontend Mobile Developer (Kerja Praktek / Magang) · Bandung, Indonesia": "Frontend Mobile Developer (Internship) · Bandung, Indonesia",
"Mengembangkan aplikasi enterprise": "Developed the enterprise app",
"memakai Flutter (Dart). Fokus pada arsitektur modular yang bersih, manajemen state reaktif, dan pencatatan inventaris yang siap dipakai di lapangan.": "using Flutter (Dart), focused on clean modular architecture, reactive state management, and field-ready inventory recording.",
"Membangun antarmuka mobile dan alur bisnis yang kokoh mengikuti panduan UI/UX berstandar tinggi serta prinsip tata letak responsif.": "Built robust mobile interfaces and business flows following high-standard UI/UX guidelines and responsive layout principles.",
"Menerapkan arsitektur manajemen state Provider untuk menangani siklus autentikasi, navigasi bertingkat, dan mutasi stok barang.": "Implemented Provider state management to handle the authentication cycle, nested navigation, and stock mutations.",
"Mengintegrasikan pemindaian barcode dan QR code secara real-time lewat library": "Integrated real-time barcode and QR code scanning via the",
"untuk verifikasi barang cepat di lokasi.": "library for fast on-site item verification.",
"Menghubungkan aplikasi klien ke server backend lewat REST API untuk autentikasi berbasis token dan sinkronisasi data inventaris secara langsung.": "Connected the client app to the backend server via REST APIs for token-based authentication and live inventory data sync.",
"Detail lengkap — stack teknis & alur kerja": "Full details — tech stack & workflow",
"Arsitektur Inti & Manajemen State": "Core Architecture & State Management",
"Menyusun basis kode modular yang mengikuti prinsip Clean Architecture di Flutter/Dart, memisahkan presentasi UI, model domain, dan repository data.": "Structured a modular codebase following Clean Architecture principles in Flutter/Dart, separating UI presentation, domain models, and data repositories.",
"Mengelola transisi state global maupun scoped yang kompleks (token sesi pengguna, inventaris ter-cache, pembaruan status real-time) memakai Provider.": "Managed complex global and scoped state transitions (user session tokens, cached inventory, real-time status updates) using Provider.",
"Integrasi Perangkat Keras & REST API": "Hardware Integration & REST APIs",
"Menerapkan integrasi kamera native untuk pengenalan barcode dan QR secara optik dan instan dengan optimasi autofokus.": "Implemented native camera integration for instant optical barcode and QR recognition with autofocus optimization.",
"Menangani payload jaringan asinkron, HTTP interceptor, strategi penanganan error, dan alur data yang tetap tahan saat koneksi terputus.": "Handled asynchronous network payloads, HTTP interceptors, error-handling strategies, and data flows that stay resilient when the connection drops.",
"Proses Pengembangan": "Development Process",
"Bekerja dalam siklus hidup pengembangan perangkat lunak Waterfall, melakukan tinjauan kebutuhan secara sistematis, uji kompatibilitas perangkat di berbagai kerapatan layar Android, dan perbaikan bug secara menyeluruh.": "Worked within a Waterfall software development life cycle, with systematic requirements reviews, device compatibility testing across Android screen densities, and thorough bug fixing.",
"2016 – Sekarang": "2016 – Present",
"BAB 3 · SERVIS ELEKTRONIK & PERBAIKAN PCB": "CHAPTER 3 · ELECTRONICS REPAIR & PCB WORK",
"Teknisi Elektronik (Freelance / Mandiri)": "Electronics Technician (Freelance / Independent)",
"Melakukan diagnosa dan perbaikan perangkat elektronik rumah tangga dan personal, meliputi smartphone/HP, laptop dan komputer, TV dan radio, dispenser, magic com, kulkas, dan mesin cuci. Terbiasa melakukan troubleshooting rangkaian tegangan rendah (low voltage), menyolder dan mengganti komponen pada PCB, serta pengujian fungsi perangkat setelah perbaikan.": "Diagnosing and repairing household and personal electronics, including smartphones, laptops and computers, TVs and radios, water dispensers, rice cookers, refrigerators, and washing machines. Experienced in low-voltage circuit troubleshooting, soldering and replacing PCB components, and functional testing after repair.",
"Proyek Unggulan": "Featured Projects",
"Semua proyek & riset →": "All projects & research →",
"Panel Kontrol Smart Greenhouse": "Smart Greenhouse Control Panel",
"Merakit tujuh panel kontrol dengan tangan untuk pertanian presisi — pengerjaan pelat, pengabelan motor CW/CCW, pemasangan, dan pengujian di lokasi — menjembatani kontroler fertigasi tanpa API ke gateway tepi Raspberry Pi dan cloud ThingsBoard.": "Hand-assembled seven control panels for precision agriculture — plate work, CW/CCW motor wiring, installation, and on-site testing — bridging an API-less fertigation controller to a Raspberry Pi edge gateway and the ThingsBoard cloud.",
"Fabrikasi pelat & pengabelan:": "Plate fabrication & wiring:",
"Memotong dan melubangi pelat panel untuk setiap komponen, mengukur lalu memotong kabel, menyolder sambungan, crimp dan klem terminal, lalu merapikan jalur kabel agar enclosure bisa ditutup.": "Cut and drilled the panel plate for every component, measured and cut cables, soldered joints, crimped and clamped terminals, then dressed the cable runs so the enclosure could close.",
"Perakitan & instalasi di lokasi:": "Assembly & on-site installation:",
"Merakit tujuh panel kontrol dan memasangnya di lokasi greenhouse Subang dan Sumedang.": "Assembled seven control panels and installed them at greenhouse sites in Subang and Sumedang.",
"Pengujian mode & hasil:": "Mode testing & results:",
"Menguji peralihan mode manual/otomatis pada panel yang saya rakit sendiri — tujuh lokasi beroperasi sejak 2023, dua di antaranya berjalan pada jalur fail-safe manual yang memang dipertahankan desainnya.": "Tested manual/automatic mode switching on the panels I assembled myself — seven sites operating since 2023, two of them on the manual fail-safe path the design deliberately keeps.",
"Baca tulisan lengkapnya →": "Read the full write-up →",
"Panel yang saya rakit — saklar pemilih, lampu indikator, dan tombol darurat di enclosure yang sama.": "A panel I assembled — selector switch, indicator lights, and emergency button in the same enclosure.",
"PROYEK TUGAS AKHIR (S1 UNIKOM)": "FINAL PROJECT (UNIKOM BACHELOR'S)",
"Sistem Monitoring Konsumsi Bahan Bakar Sepeda Motor Berbasis IoT": "IoT-Based Motorcycle Fuel Consumption Monitoring System",
"Mengubah indikator bensin motor karburator dari bar/jarum menjadi tampilan digital berupa angka liter dan persen, lengkap dengan telemetri IoT dan efisiensi (km/L).": "Turning a carbureted motorcycle's bar/needle fuel indicator into a digital display showing litres and percent, complete with IoT telemetry and efficiency (km/L).",
"APLIKASI MOBILE · MAGANG": "MOBILE APP · INTERNSHIP",
"Aplikasi mobile manufaktur untuk Pabrik BAPP yang dibangun dengan Flutter & Dart selama magang di PT Lattice Teknologi Mandiri. Mendukung pemindaian kode QR, integrasi timbangan digital untuk penimbangan otomatis, dan konektivitas backend melalui REST API.": "A manufacturing mobile app for the BAPP factory, built with Flutter & Dart during my internship at PT Lattice Teknologi Mandiri. Supports QR code scanning, digital-scale integration for automatic weighing, and backend connectivity via REST APIs.",
"PLATFORM WEB · ANALISIS SISTEM": "WEB PLATFORM · SYSTEMS ANALYSIS",
"CineStream — Platform Streaming Video": "CineStream — Video Streaming Platform",
"Memimpin tim berisi 6 orang sebagai Project Manager sekaligus System Analyst. Menyusun dokumentasi SRS/SKPL yang menyeluruh, seluruh diagram UML, dan membangun platform web PHP/Laravel yang mengagregasi API katalog film publik.": "Led a team of 6 as Project Manager and System Analyst. Wrote comprehensive SRS/SKPL documentation and the full set of UML diagrams, and built a PHP/Laravel web platform aggregating a public movie-catalog API.",
"PHP / Laravel · Pemodelan UML · SRS · REST API · MySQL": "PHP / Laravel · UML Modeling · SRS · REST API · MySQL",
"UI/UX EMBEDDED · PROYEK TIM": "EMBEDDED UI/UX · TEAM PROJECT",
"Desain Antarmuka Mobile Apps Flood & Water Tank": "Flood & Water Tank Mobile App Interface Design",
"Saya merancang antarmuka aplikasi mobile-nya — 32 frame — agar dua staf lapangan non-teknis bisa memantau status banjir dan tangki air dari ponsel, termasuk saat tidak ada orang di rumah. Panel dan perangkat kerasnya dikerjakan tim.": "I designed the mobile app interface — 32 frames — so two non-technical field staff can monitor flood and water-tank status from their phones, including when nobody is home. The panel and hardware were built by the team.",
"Desain UI/UX · Arsitektur Informasi · Desain Aplikasi Mobile · Figma": "UI/UX Design · Information Architecture · Mobile App Design · Figma",
"Baca studi kasus desainnya →": "Read the design case study →",
"KONTAK": "CONTACT",
"Mari": "Let's",
"terhubung": "connect",
"Terbuka untuk peran IoT / embedded, aplikasi mobile (Flutter), web developer, firmware, dan system analyst. Berbasis di Bandung, siap untuk posisi on-site, hybrid, maupun remote.": "Open to IoT / embedded, mobile app (Flutter), web developer, firmware, and system analyst roles. Based in Bandung, available for on-site, hybrid, or remote positions.",
"Telepon & WhatsApp": "Phone & WhatsApp",
"Tersertifikasi BNSP": "BNSP Certified",
"Badge Credly — Cisco Networking Academy": "Credly Badge — Cisco Networking Academy",
"Lihat badge di Credly ↗": "View badge on Credly ↗",
"S.Kom Teknik Informatika, Universitas Komputer Indonesia (UNIKOM) · IPK 3.47 / 4.00 · Certified System Analyst (CSA) — BNSP · CCNA: Introduction to Networks — Cisco Networking Academy (badge Credly, Feb 2024)": "B.Sc. Informatics Engineering, Universitas Komputer Indonesia (UNIKOM) · GPA 3.47 / 4.00 · Certified System Analyst (CSA) — BNSP · CCNA: Introduction to Networks — Cisco Networking Academy (Credly badge, Feb 2024)",
"CCNA: Introduction to Networks — Cisco Networking Academy (badge Credly, Feb 2024): Ethernet, IP subnetting, IPv4/IPv6, switching": "CCNA: Introduction to Networks — Cisco Networking Academy (Credly badge, Feb 2024): Ethernet, IP subnetting, IPv4/IPv6, switching",
"No: 62029 2511 6 0038769 2026": "No. 62029 2511 6 0038769 2026",
"Kembali ke atas ↑": "Back to top ↑",
"Proyek — Hilmy Abdurrahman Darmawan": "Projects — Hilmy Abdurrahman Darmawan",
"IoT Engineer · Mobile Dev · Certified System Analyst": "IoT Engineer · Mobile Dev · Certified System Analyst",
"← Kisahnya": "← My story",
"IoT & Perangkat Keras · 2": "IoT & Hardware · 2",
"Software, Mobile & Sistem · 3": "Software, Mobile & Systems · 3",
"SEMUA PROYEK": "ALL PROJECTS",
"Setiap proyek dimulai dari": "Every project starts with",
"sesuatu yang tidak berjalan.": "something that doesn't work.",
"Berikut lima proyek rekayasa — masalahnya, apa yang saya kerjakan, dan apa yang berubah. Empat di antaranya punya tulisan lengkap. Mencakup sistem IoT & embedded industri, pengembangan aplikasi mobile dengan Flutter, analisis sistem, dan desain antarmuka embedded.": "Here are five engineering projects — the problem, what I did, and what changed. Four of them have full write-ups. They cover industrial IoT & embedded systems, mobile app development with Flutter, systems analysis, and embedded interface design.",
"BAGIAN SATU": "PART ONE",
"Di lapangan: IoT & Perangkat Keras Embedded": "In the field: IoT & Embedded Hardware",
"UNGULAN · PROYEK KLIEN · 2023 – 2025": "FEATURED · CLIENT PROJECT · 2023 – 2025",
"Masalahnya.": "The problem.",
"Pengendali fertigasi komersial tidak punya API, peralihan ke mode manual menuntut seseorang datang ke lokasi untuk memutar knob, dan daya listrik pedesaan yang tidak stabil membuat sistem sering mati.": "The commercial fertigation controller had no API, switching to manual mode required someone to come on site and turn a knob, and unstable rural power kept knocking the system out.",
"Yang saya kerjakan.": "What I did.",
"Merakit dan mengkabel panel kontrol kelistrikan industri, lalu mengujinya di lokasi: memotong dan melubangi pelat, mengukur lalu memotong setiap jalur kabel, menyolder, crimp dan klem seluruh harness, memasang komponen, kemudian menguji peralihan mode dan perilaku gangguan. Desain kelistrikan, interlock motor (CW/CCW), fail-over UPS, gateway Raspberry Pi, dan firmware ESP32 dikerjakan anggota tim Aligness lainnya.": "Assembled and wired the industrial electrical control panels, then tested them on site: cutting and drilling plates, measuring and cutting every cable run, soldering, crimping and clamping the whole harness, mounting components, then testing mode switching and fault behavior. The electrical design, motor interlock (CW/CCW), UPS fail-over, Raspberry Pi gateway, and ESP32 firmware were done by other Aligness team members.",
"Yang berubah.": "What changed.",
"Dipasang di tujuh lokasi. Dua di antaranya kembali ke operasi manual — jalur manual berkabel itulah yang membuatnya tetap jalan, dan itulah pelajaran yang akan saya bawa ke v2.": "Installed at seven sites. Two of them went back to manual operation — that hardwired manual path is what keeps them running, and that's the lesson I'll carry into v2.",
"ESP32 · FreeRTOS · Raspberry Pi · ThingsBoard · Panel Kelistrikan Industri · Python": "ESP32 · FreeRTOS · Raspberry Pi · ThingsBoard · Industrial Electrical Panels · Python",
"UNGGULAN · TUGAS AKHIR S1 UNIKOM · 2025 – 2026": "FEATURED · UNIKOM BACHELOR'S FINAL PROJECT · 2025 – 2026",
"Indikator bensin motor karburator hanya berupa bar atau jarum, jadi sisa bahan bakar tidak pernah terbaca sebagai angka liter maupun persen.": "A carbureted motorcycle's fuel indicator is only a bar or needle, so the remaining fuel is never readable as litres or a percentage.",
"Firmware ESP32 dengan ADC eksternal 16-bit (ADS1115), GPS NEO-6M dengan pelacakan jarak Haversine, dan uplink MQTT TLS terenkripsi ke Django & PostgreSQL.": "ESP32 firmware with an external 16-bit ADC (ADS1115), NEO-6M GPS with Haversine distance tracking, and an encrypted MQTT-over-TLS uplink to Django & PostgreSQL.",
"Indikator bensin berubah menjadi tampilan digital: sisa BBM terbaca sebagai angka liter dan persen di LCD, dilengkapi efisiensi real-time (km/L) dan dashboard monitoring.": "The fuel indicator becomes a digital display: remaining fuel reads as litres and percent on the LCD, with real-time efficiency (km/L) and a monitoring dashboard.",
"Baca tulisan tugas akhirnya →": "Read the final-project write-up →",
"BAGIAN DUA": "PART TWO",
"Satu aplikasi mobile produksi, satu pekerjaan analisis sistem, dan desain antarmuka untuk panel dinding beserta aplikasi pendampingnya.": "One production mobile app, one systems-analysis job, and interface design for a wall panel and its companion app.",
"Proses operasional manufaktur di Pabrik BAPP membutuhkan aplikasi mobile untuk mendukung identifikasi produk dan penimbangan, terhubung langsung ke backend.": "Manufacturing operations at the BAPP factory needed a mobile app to support product identification and weighing, connected directly to the backend.",
"Mengembangkan frontend aplikasi mobile manufaktur untuk Pabrik BAPP memakai Flutter dan Dart: komponen UI yang dapat digunakan kembali, integrasi REST API (HTTP GET dan POST), pemindaian kode QR dengan kamera, serta integrasi timbangan digital dan pemrosesan data berat.": "Developed the frontend of the BAPP factory manufacturing mobile app using Flutter and Dart: reusable UI components, REST API integration (HTTP GET and POST), camera QR code scanning, plus digital-scale integration and weight-data processing.",
"Pengukuran berat tertangkap otomatis selama proses penimbangan dan data aplikasi terkirim ke backend melalui REST API.": "Weight measurements are captured automatically during weighing and the app data is sent to the backend via REST APIs.",
"Proyek perangkat lunak akademik dengan banyak anggota sering mengalami scope creep, spesifikasi yang ambigu, dan skema database yang tidak konsisten.": "Multi-member academic software projects often suffer scope creep, ambiguous specifications, and inconsistent database schemas.",
"Memimpin tim 6 orang sebagai PM & Certified System Analyst (BNSP), menulis dokumentasi SKPL/SRS formal, model UML lengkap (Use Case, Activity, Sequence, Class), dan membangun aplikasi web PHP/Laravel yang mengonsumsi API katalog film publik.": "Led a team of 6 as PM & Certified System Analyst (BNSP), wrote formal SKPL/SRS documentation and complete UML models (Use Case, Activity, Sequence, Class), and built a PHP/Laravel web app consuming a public movie-catalog API.",
"Kebutuhan yang terstruktur memastikan tidak ada penyimpangan arsitektur, pengiriman tepat waktu, dan konsumsi REST API yang modular.": "Structured requirements ensured no architecture drift, on-time delivery, and modular REST API consumption.",
"PHP / Laravel · Pemodelan UML · Kebutuhan Sistem (SRS) · REST API · MySQL": "PHP / Laravel · UML Modeling · System Requirements (SRS) · REST API · MySQL",
"Flood & Water Tank — Desain Antarmuka Mobile Apps": "Flood & Water Tank — Mobile App Interface Design",
"Dua tangki air dan teras yang kebanjiran butuh seseorang hadir di saat yang tepat — dan dua staf lapangan non-teknis yang merawat sistem ini butuh cara memantau statusnya dari ponsel tanpa harus selalu berada di lokasi.": "Two water tanks and a flooded terrace need someone present at the right moment — and the two non-technical field staff who maintain this system needed a way to monitor its status from their phones without always being on site.",
"Yang saya rancang.": "What I designed.",
"Antarmuka aplikasi mobile-nya saja: 32 frame Figma meliputi autentikasi, beranda dan status, pemasangan perangkat, dan pengaturan — dengan status yang terbaca jelas untuk pengguna non-teknis.": "The mobile app interface only: 32 Figma frames covering authentication, home and status, device setup, and settings — with clearly readable status for non-technical users.",
"Aplikasinya sudah dirancang dan dispesifikasikan penuh tetapi belum dibangun. Panel dinding, firmware, jaringan sensor, dan enclosure dikerjakan anggota tim Aligness lainnya — kontribusi saya adalah desain antarmuka aplikasi mobile-nya.": "The app is fully designed and specified but not yet built. The wall panel, firmware, sensor network, and enclosure were done by other Aligness team members — my contribution is the mobile app interface design.",
"Mau kita bangun apa selanjutnya?": "What shall we build next?",
"Email saya": "Email me",
"Kembali ke kisahnya": "Back to my story",
"← Semua proyek": "← All projects",
"Perjalanan": "Journey",
"CV": "CV",
"Tulisan lengkap proyek": "Full project write-up"
};
var orig = new WeakMap(); var origTitle = document.title;
function norm(s){return s.replace(/\s+/g,' ').trim();}
function apply(lang){
  document.documentElement.lang = lang;
  var walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, {acceptNode:function(n){
    var p=n.parentNode; if(!p) return NodeFilter.FILTER_REJECT;
    var t=p.nodeName; if(t==='SCRIPT'||t==='STYLE') return NodeFilter.FILTER_REJECT;
    if(p.closest && p.closest('#lang-toggle')) return NodeFilter.FILTER_REJECT;
    return n.nodeValue.trim() ? NodeFilter.FILTER_ACCEPT : NodeFilter.FILTER_REJECT;
  }});
  var nodes=[]; while(walker.nextNode()) nodes.push(walker.currentNode);
  nodes.forEach(function(n){
    if(!orig.has(n)) orig.set(n, n.nodeValue);
    var o = orig.get(n), key = norm(o);
    if(lang==='en' && DICT[key]) n.nodeValue = o.replace(key, DICT[key]);
    else n.nodeValue = o;
  });
  document.title = (lang==='en' && DICT[norm(origTitle)]) ? DICT[norm(origTitle)] : origTitle;
  document.querySelectorAll('#lang-toggle button').forEach(function(b){
    var on = b.dataset.lang===lang;
    b.setAttribute('aria-pressed', on?'true':'false');
    b.style.background = on ? '#1F4D3A' : 'transparent';
    b.style.color = on ? '#fff' : '#34423B';
  });
  try{ localStorage.setItem('lang', lang); }catch(e){}
}
function init(){
  var host = document.querySelector('header .in') || document.querySelector('header.site') || document.querySelector('header');
  if(!host || document.getElementById('lang-toggle')) return;
  var wrap=document.createElement('div'); wrap.id='lang-toggle';
  wrap.setAttribute('role','group'); wrap.setAttribute('aria-label','Language / Bahasa');
  wrap.style.cssText='display:inline-flex;border:1px solid #B9C6BE;border-radius:999px;overflow:hidden;margin-left:8px;vertical-align:middle';
  ['id','en'].forEach(function(l){
    var b=document.createElement('button'); b.type='button'; b.dataset.lang=l;
    b.textContent=l.toUpperCase();
    b.style.cssText='border:0;background:transparent;padding:7px 12px;font:600 13px inherit;cursor:pointer;color:#34423B';
    b.addEventListener('click',function(){apply(l);});
    wrap.appendChild(b);
  });
  host.appendChild(wrap);
  var saved='id'; try{ saved=localStorage.getItem('lang')||'id'; }catch(e){}
  apply(saved==='en'?'en':'id');
}
if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',init); else init();
})();
