"""Generate the IoT Engineer variant of the CV as editable .docx files.

Tuned to the PT Adiwisista Finansial Teknologi "Internet of Things Engineer"
posting: end-to-end IoT (sensor to cloud/backend) in critical enterprise
environments, secure and reliable systems, Python / C / C++ / JavaScript, SQL
and DBMS. Same ATS rules as build-docx.py: no text boxes, no layout tables, no
header/footer content, real List Bullet style, one column, contact in the body.

Content is kept token-for-token identical to cv/cv-iot.html so the PDF and the
Word file extract the same text. Run this, then check with _docxcheck.py,
_drift.py and a Word page count.
"""
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

GREEN = RGBColor(0x1F, 0x4D, 0x3A)
RUST = RGBColor(0xA6, 0x5A, 0x1B)
INK = RGBColor(0x18, 0x22, 0x1D)
SOFT = RGBColor(0x34, 0x42, 0x3B)
MUTED = RGBColor(0x4A, 0x5A, 0x52)

FONT = "Calibri"

SZ_NAME = 17
SZ_ROLE = 9.5
SZ_CONTACT = 8.5
SZ_HEAD = 8.5
SZ_BODY = 8.6
SZ_JOB = 10
SZ_SKILL = 8.6
LINE = 0.98

GAP_SECTION = 4
GAP_JOB = 3.2
GAP_BULLET = 0.8


def set_font(run, size=None, bold=None, color=None, italic=None):
    run.font.name = FONT
    rpr = run._element.get_or_add_rPr()
    rf = rpr.find(qn('w:rFonts'))
    if rf is None:
        rf = OxmlElement('w:rFonts')
        rpr.append(rf)
    for attr in ('w:ascii', 'w:hAnsi', 'w:cs', 'w:eastAsia'):
        rf.set(qn(attr), FONT)
    if size is not None:
        run.font.size = Pt(size)
    if bold is not None:
        run.bold = bold
    if italic is not None:
        run.italic = italic
    if color is not None:
        run.font.color.rgb = color


def para(doc, space_before=0, space_after=0, line=LINE):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(space_before)
    pf.space_after = Pt(space_after)
    pf.line_spacing = line
    pf.widow_control = False
    return p


def bottom_rule(p, color="1F4D3A", size=8):
    """A paragraph border, not a shape -- ATS-safe and stays put when edited."""
    pPr = p._element.get_or_add_pPr()
    bdr = OxmlElement('w:pBdr')
    bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'), 'single')
    bottom.set(qn('w:sz'), str(size))
    bottom.set(qn('w:space'), '1')
    bottom.set(qn('w:color'), color)
    bdr.append(bottom)
    pPr.append(bdr)


def section_heading(doc, text):
    p = para(doc, space_before=GAP_SECTION, space_after=2)
    r = p.add_run(text.upper())
    set_font(r, SZ_HEAD, bold=True, color=GREEN)
    rPr = r._element.get_or_add_rPr()
    sp = OxmlElement('w:spacing')
    sp.set(qn('w:val'), '16')
    rPr.append(sp)
    bottom_rule(p)
    return p


def role_line(doc, title, dates):
    p = para(doc, space_before=GAP_JOB, space_after=0)
    r = p.add_run(title)
    set_font(r, SZ_JOB, bold=True, color=INK)
    r2 = p.add_run("\t" + dates)
    set_font(r2, SZ_BODY, color=SOFT)
    # right-aligned tab stop so dates sit flush right without a table
    pPr = p._element.get_or_add_pPr()
    tabs = OxmlElement('w:tabs')
    tab = OxmlElement('w:tab')
    tab.set(qn('w:val'), 'right')
    tab.set(qn('w:pos'), str(int(6.85 * 1440)))
    tabs.append(tab)
    pPr.append(tabs)
    return p


def sub_line(doc, text):
    p = para(doc, space_before=0, space_after=1)
    r = p.add_run(text)
    set_font(r, SZ_BODY, italic=True, color=SOFT)
    return p


def bullet(doc, text):
    p = doc.add_paragraph(style='List Bullet')
    pf = p.paragraph_format
    pf.space_before = Pt(0)
    pf.space_after = Pt(GAP_BULLET)
    pf.line_spacing = LINE
    pf.left_indent = Inches(0.20)
    pf.first_line_indent = Inches(-0.13)
    pf.widow_control = False
    r = p.add_run(text)
    set_font(r, SZ_BODY, color=SOFT)
    return p


def note_line(doc, text):
    p = para(doc, space_before=0, space_after=1)
    r = p.add_run(text)
    set_font(r, SZ_BODY, color=SOFT)
    return p


def skill_line(doc, label, value):
    p = para(doc, space_before=0, space_after=0.8, line=1.0)
    r = p.add_run(label + ": ")
    set_font(r, SZ_SKILL, bold=True, color=GREEN)
    r2 = p.add_run(value)
    set_font(r2, SZ_SKILL, color=SOFT)
    return p


def build(lang, out_path):
    en = lang == 'en'
    doc = Document()

    s = doc.sections[0]
    s.page_width = Inches(8.27)
    s.page_height = Inches(11.69)
    s.top_margin = Inches(0.34)
    s.bottom_margin = Inches(0.34)
    s.left_margin = Inches(0.43)
    s.right_margin = Inches(0.43)

    normal = doc.styles['Normal']
    normal.font.name = FONT
    normal.font.size = Pt(SZ_BODY)
    normal.element.rPr.rFonts.set(qn('w:eastAsia'), FONT)
    normal.paragraph_format.space_before = Pt(0)
    normal.paragraph_format.space_after = Pt(0)

    # ---- header -------------------------------------------------------
    p = para(doc, space_after=1)
    r = p.add_run("Hilmy Abdurrahman Darmawan")
    set_font(r, SZ_NAME, bold=True, color=GREEN)

    p = para(doc, space_after=1)
    role = ("Internet of Things Engineer · Sensor sampai Cloud · Firmware Embedded & Backend"
            if not en else
            "Internet of Things Engineer · Sensor to Cloud · Embedded Firmware & Backend")
    r = p.add_run(role)
    set_font(r, SZ_ROLE, bold=True, color=RUST)

    p = para(doc, space_after=0)
    r = p.add_run("Bandung, " + ("West Java" if en else "Jawa Barat")
                  + ", Indonesia | +62 838-9189-9401 | adhilmy159@gmail.com")
    set_font(r, SZ_CONTACT, color=MUTED)

    p = para(doc, space_after=2)
    r = p.add_run("linkedin.com/in/hilmy-abdurrahman-darmawan | github.com/hilmy112233 | hilmy112233.github.io")
    set_font(r, SZ_CONTACT, color=MUTED)
    bottom_rule(p, size=10)

    # ---- summary ------------------------------------------------------
    section_heading(doc, "Summary" if en else "Ringkasan")
    summary = (
        "Internet of Things engineer in Bandung who owns the whole chain — sensor and actuator, "
        "microcontroller firmware, edge gateway, cloud and database — and keeps it running where "
        "a dropped link costs real money. Seven greenhouse monitoring sites wired, commissioned "
        "and maintained since 2023, ESP32 nodes reporting to ThingsBoard every 10 seconds over "
        "MQTT with local logging that survives an outage. Firmware in C++, backend in Python and "
        "SQL: motorcycle telemetry reads a 16-bit ADC and GPS, then streams every second into "
        "Django + PostgreSQL. Secure and scalable by default — TLS "
        "transport, token auth, relays that drop to a safe state, and schemas that hold as the "
        "site count grows."
        if en else
        "Internet of Things engineer di Bandung yang memegang seluruh rantai: sensor dan aktuator, "
        "firmware mikrokontroler, gateway tepi, sampai cloud dan basis data — lalu menjaganya tetap "
        "jalan di lingkungan tempat koneksi putus berarti kerugian nyata. Tujuh situs monitoring "
        "greenhouse dipasang, dikomisioning, dan dirawat sejak 2023: node ESP32 melapor ke "
        "ThingsBoard tiap 10 detik lewat MQTT, dengan pencatatan lokal yang selamat saat jaringan "
        "mati. Firmware C++ dan backend Python/SQL: telemetri sepeda motor membaca ADC 16-bit dan "
        "GPS lalu mengalirkan data tiap detik ke Django + PostgreSQL. Dirancang aman dan terukur "
        "sejak awal: transport TLS, token auth, relay yang jatuh ke kondisi aman, dan skema yang "
        "tetap waras saat jumlah situs bertambah."
    )
    p = para(doc, space_after=0, line=1.02)
    r = p.add_run(summary)
    set_font(r, SZ_BODY, color=SOFT)

    # ---- experience ---------------------------------------------------
    section_heading(doc, "Experience" if en else "Pengalaman Kerja")

    EXP = [
        {
            "title": "IoT & Hardware Engineer (Contract)" if en else "IoT & Hardware Engineer (Kontrak)",
            "dates": "Jan 2023 – Sep 2025",
            "sub": ("Team Aligness · Smart Greenhouse Project, Ministry of Agriculture — Subang & Sumedang"
                    if en else
                    "Team Aligness · Proyek Smart Greenhouse, Kementerian Pertanian — Subang & Sumedang"),
            "bullets": [
                "Designed and implemented the IoT solution end to end — ESP32 sensor nodes > Raspberry Pi edge gateway > ThingsBoard cloud — then deployed it across seven 18 × 18 m greenhouse sites with the field team: component fitting, industrial wiring, and functional test inside the client's handover window."
                if en else
                "Merancang dan menerapkan solusi IoT ujung ke ujung — node sensor ESP32 > gateway tepi Raspberry Pi > cloud ThingsBoard — lalu memasangnya di tujuh situs greenhouse 18 × 18 m bersama tim lapangan: pemasangan komponen, pengkabelan industrial, dan uji fungsi di dalam jendela serah terima klien.",
                "Selected components against the field requirement — a digital LTR390 UV sensor over an analog LDR for calibration stability — then wrote the ESP32 firmware in C++ (PlatformIO) for UV and temperature/humidity nodes with automated relay actuation, plus the Raspberry Pi Python for sensor acquisition, local logging and MQTT/FTP uplink."
                if en else
                "Memilih komponen dari kebutuhan lapangan — LTR390 UV digital ketimbang LDR analog demi stabilitas kalibrasi — lalu menulis firmware ESP32 dalam C++ (PlatformIO) untuk node UV dan suhu/kelembapan dengan aktuasi relay otomatis, plus Python di Raspberry Pi untuk akuisisi sensor, pencatatan lokal, dan uplink MQTT/FTP.",
                "Drew the motor control schematics behind the panel — CW/CCW direction, dual limit switches, relay bank, PLN mains input, UPS and 12 V / 5 V regulation — then maintained the sites already in service by tracing field faults to root cause: relay chatter, mode switching that would not latch, nodes dropping their link."
                if en else
                "Menggambar skematik kendali motor di balik panel — arah CW/CCW, dua limit switch, bank relay, input PLN, UPS, dan regulasi 12 V / 5 V — lalu merawat situs yang sudah berjalan dengan menelusuri gangguan lapangan sampai akar masalah: relay chatter, mode tak mengunci, node lepas koneksi.",
                "Kept seven unattended sites reliable: local logging on the gateway so a dropped connection did not lose the record, relay paths re-verified after every change, and a written escalation that two sites could not hold automated mode."
                if en else
                "Menjaga tujuh situs tanpa pengawasan tetap andal: pencatatan lokal di gateway supaya data tidak hilang saat koneksi putus, jalur relay diverifikasi ulang tiap perubahan, dan eskalasi tertulis bahwa dua situs tak mampu bertahan di mode otomatis.",
            ],
        },
        {
            "title": "Frontend Mobile Developer (Intern)" if en else "Frontend Mobile Developer (Magang)",
            "dates": "Aug 2025 – Jan 2026",
            "sub": "Leapfactor · PT Lattice Teknologi Mandiri — Bandung, Indonesia",
            "bullets": [
                "Built the warehouse inventory flows of Arjuna Mobile in Flutter/Dart on a modular architecture — Provider for auth state, navigation and item mutation — against token-authenticated REST endpoints."
                if en else
                "Membangun alur inventaris gudang Arjuna Mobile dengan Flutter/Dart di atas arsitektur modular — Provider untuk state autentikasi, navigasi, dan mutasi item — ke endpoint REST bertoken.",
                "Integrated barcode/QR capture through mobile_scanner, releasing the camera on route exit and debouncing duplicate scans, then kept item mutation sync consistent with the backend so stock counts stayed correct after a reconnect."
                if en else
                "Mengintegrasikan pembacaan barcode/QR lewat mobile_scanner, melepas kamera saat keluar route dan menahan scan ganda, lalu menjaga sinkronisasi mutasi item konsisten dengan backend supaya jumlah stok tetap benar setelah koneksi pulih.",
            ],
        },
    ]

    for job in EXP:
        role_line(doc, job["title"], job["dates"])
        if job.get("sub"):
            sub_line(doc, job["sub"])
        for b in job.get("bullets", []):
            bullet(doc, b)

    # ---- projects -----------------------------------------------------
    section_heading(doc, "Selected Projects" if en else "Proyek Pilihan")

    PROJ = [
        {
            "title": ("IoT Fuel Consumption Telemetry for Carburettor Motorcycles" if en
                      else "Telemetri Konsumsi BBM Sepeda Motor Karburator Berbasis IoT"),
            "dates": "2025 – 2026",
            "sub": ("S1 Capstone Thesis · UNIKOM — Hardware & Software Developer" if en
                    else "Tugas Akhir S1 · UNIKOM — Hardware & Software Developer"),
            "bullets": [
                "Built the whole chain on a carburettor motorcycle — 16-bit ADS1115 ADC on the tank float, NEO-6M GPS over serial, ESP32 firmware in C++ pushing MQTT/TLS, Django + PostgreSQL receiving it."
                if en else
                "Membangun rantai penuhnya di sepeda motor karburator — ADC 16-bit ADS1115 pada pelampung tangki, GPS NEO-6M lewat serial, firmware ESP32 dalam C++ mengirim MQTT/TLS, Django + PostgreSQL di ujung penerima.",
                "Cut engine-vibration and fuel-slosh noise with a three-stage firmware filter (7-sample median > EMA alpha 0.1 > 0.03 L hysteresis), then streamed telemetry every second and accumulated distance with the Haversine formula."
                if en else
                "Memangkas noise getaran mesin dan fuel slosh dengan filter tiga lapis di firmware (median 7 sampel > EMA alpha 0.1 > histeresis 0.03 L), lalu mengalirkan telemetri tiap detik dan mengakumulasi jarak dengan rumus Haversine.",
            ],
        },
        {
            "title": ("Flood & Water-Tank Monitoring — Panel & App Interface" if en
                      else "Flood & Water-Tank Monitoring — Antarmuka Panel & Aplikasi"),
            "dates": ("2026 – Present" if en else "2026 – Sekarang"),
            "sub": "Team Aligness — UI/UX Designer",
            "bullets": [
                "Designed both operator surfaces for a flood and water-tank monitoring system read by two non-technical on-site staff: a 7-inch ESP32-P4 wall panel with status as word + colour + icon, sized for 1.5–2 m viewing, and the 32-frame companion app."
                if en else
                "Merancang kedua permukaan operator sistem monitoring banjir dan tangki air untuk dua staf lapangan non-teknis: panel dinding ESP32-P4 7 inci dengan status kata + warna + ikon, disesuaikan baca jarak 1.5–2 m, plus aplikasi pendamping 32 frame.",
            ],
        },
    ]

    for job in PROJ:
        role_line(doc, job["title"], job["dates"])
        if job.get("sub"):
            sub_line(doc, job["sub"])
        for b in job.get("bullets", []):
            bullet(doc, b)

    # ---- skills -------------------------------------------------------
    section_heading(doc, "Technical Skills" if en else "Keahlian Teknis")
    SKILLS = [
        ("Programming" if en else "Pemrograman",
         ("Python, C/C++ (embedded firmware, PlatformIO), JavaScript, SQL, Dart, PHP, HTML/CSS"
          if en else
          "Python, C/C++ (firmware embedded, PlatformIO), JavaScript, SQL, Dart, PHP, HTML/CSS")),
        ("IoT & Embedded",
         ("ESP32 and ESP32-P4, Raspberry Pi, sensor nodes, actuators and relay banks, ADS1115 ADC, "
          "NEO-6M GPS, LTR390 UV, industrial wiring, UPS and 12 V / 5 V regulation, ThingsBoard"
          if en else
          "ESP32 dan ESP32-P4, Raspberry Pi, node sensor, aktuator, bank relay, ADS1115, "
                    "GPS NEO-6M, LTR390 UV, pengkabelan industrial, UPS, ThingsBoard")),
        ("Protocols & Integration" if en else "Protokol & Integrasi",
         ("MQTT and MQTT/TLS, HTTP/REST, UART and I2C, FTP uplink, token auth, local logging and uplink fallback"
          if en else
          "MQTT / MQTT-TLS, HTTP/REST, UART dan I2C, uplink FTP, token auth, pencatatan lokal")),
        ("Databases & Backend" if en else "Basis Data & Backend",
         ("PostgreSQL, MySQL, schema and ERD design, SQL queries and indexing, Django, Laravel, REST APIs, Docker"
          if en else
          "PostgreSQL, MySQL, skema dan ERD, query SQL dan indexing, Django, Laravel, REST API, Docker")),
        ("Reliability & Security" if en else "Keandalan & Keamanan",
         ("TLS transport, token auth, relay logic that drops to a safe state, local logging that "
          "survives a dropped link, commissioning and handover documentation"
          if en else
          "transport TLS, token auth, relay yang jatuh ke kondisi aman, pencatatan lokal saat "
          "jaringan putus, dokumentasi komisioning dan serah terima")),
        ("Systems & Tools" if en else "Sistem & Tools",
         "Linux / Raspberry Pi OS, Windows, Git & GitHub, VS Code, PlatformIO, Postman, Pentaho"),
        ("Languages" if en else "Bahasa",
         ("Indonesian (native) · English (professional — technical, documentation, work communication)"
          if en else
          "Indonesia (asli) · Inggris (profesional — teknis, dokumentasi, komunikasi kerja)")),
    ]
    for label, value in SKILLS:
        skill_line(doc, label, value)

    # ---- education ----------------------------------------------------
    section_heading(doc, "Education & Certification" if en else "Pendidikan & Sertifikasi")
    role_line(doc, ("S.Kom — Informatics, Universitas Komputer Indonesia (UNIKOM)" if en
                    else "S.Kom — Teknik Informatika, Universitas Komputer Indonesia (UNIKOM)"),
              "2022 – 2026")
    note_line(doc, "Bandung, Indonesia — GPA 3.47 / 4.00" if en
              else "Bandung, Indonesia — IPK 3.47 / 4.00")

    role_line(doc, "Certified System Analyst (CSA)", "2026 – 2029")
    note_line(doc, ("BNSP · LSP Informatika — SRS/SyRS, UML/ERD/DFD, system feasibility verification." if en
                    else "BNSP · LSP Informatika — SRS/SyRS, UML/ERD/DFD, verifikasi kelayakan sistem."))

    cp = doc.core_properties
    cp.author = "Hilmy Abdurrahman Darmawan"
    cp.title = "Hilmy Abdurrahman Darmawan — CV (Internet of Things Engineer)"
    cp.subject = "Curriculum Vitae"
    cp.keywords = ("Internet of Things Engineer, Embedded Systems, ESP32, Raspberry Pi, MQTT, TLS, "
                   "Python, C/C++, JavaScript, SQL, PostgreSQL, MySQL, Django, Sensor Integration, "
                   "Actuators, Edge Gateway, ThingsBoard, Warehouse Inventory, Site Monitoring")

    doc.save(out_path)
    print(f"wrote {out_path}")


if __name__ == "__main__":
    build('en', 'assets/CV_Hilmy_Abdurrahman_Darmawan_IoT.docx')
    build('id', 'assets/CV_Hilmy_Abdurrahman_Darmawan_IoT_ID.docx')
