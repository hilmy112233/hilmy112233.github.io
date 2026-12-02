"""Generate the Mobile Developer (Flutter & Kotlin) variant of the CV as .docx.

Tuned to Android/Flutter mobile developer postings: production app work in
Flutter/Dart, Kotlin on the Android side, REST integration, and interface design
for non-technical field users. Same ATS rules as build-docx.py: no text boxes,
no layout tables, no header/footer content, real List Bullet style, one column,
contact in the body.

Content is kept token-for-token identical to cv/cv-mobile.html so the PDF and
the Word file extract the same text. Run this, then check with _docxcheck.py,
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
    role = ("Mobile Developer · Flutter & Kotlin · Field Apps That Keep Working"
            if en else
            "Mobile Developer · Flutter & Kotlin · Aplikasi Lapangan yang Tetap Jalan")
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
        "Mobile developer in Bandung who ships production apps in Flutter/Dart, with Kotlin "
        "for the Android side. Built the warehouse inventory flows of Arjuna Mobile for field "
        "staff at Leapfactor: modular architecture, Provider state management, camera-based "
        "barcode/QR capture through mobile_scanner, and REST sync that keeps stock counts "
        "correct after the connection drops. What I test is a cheap phone on a bad signal, not "
        "the demo device. I also designed all 25 screens of the companion app for a flood and "
        "water-tank monitoring system, and write the Django/PostgreSQL backend those apps talk to."
        if en else
        "Mobile developer di Bandung yang merilis aplikasi produksi dengan Flutter/Dart, dengan "
        "Kotlin untuk sisi Android. Membangun alur inventaris gudang Arjuna Mobile untuk staf "
        "lapangan di Leapfactor: arsitektur modular, manajemen state Provider, penangkapan "
        "barcode/QR lewat kamera dengan mobile_scanner, dan sinkronisasi REST yang tetap membuat "
        "jumlah stok benar setelah koneksi putus. Yang saya uji adalah ponsel murah di area "
        "sinyal buruk, bukan perangkat demo. Saya juga merancang seluruh 25 layar aplikasi "
        "pendamping sistem pemantauan banjir dan tangki air, dan menulis backend yang diajak "
        "bicara aplikasi-aplikasi itu dalam Django/PostgreSQL."
    )
    p = para(doc, space_after=0, line=1.02)
    r = p.add_run(summary)
    set_font(r, SZ_BODY, color=SOFT)

    # ---- experience ---------------------------------------------------
    section_heading(doc, "Experience" if en else "Pengalaman Kerja")

    EXP = [
        {
            "title": "Frontend Mobile Developer (Intern)" if en else "Frontend Mobile Developer (Magang)",
            "dates": "Aug 2025 – Jan 2026",
            "sub": "Leapfactor · PT Lattice Teknologi Mandiri — Bandung, Indonesia",
            "bullets": [
                "Built the warehouse inventory flows of Arjuna Mobile in Flutter/Dart on a modular architecture — Provider for auth state, navigation and item mutation — against token-authenticated REST endpoints."
                if en else
                "Membangun alur inventaris gudang Arjuna Mobile dengan Flutter/Dart di atas arsitektur modular — Provider untuk state autentikasi, navigasi, dan mutasi item — ke endpoint REST bertoken.",
                "Integrated barcode/QR capture through mobile_scanner, releasing the camera on route exit and debouncing duplicate scans, so the scanner did not hang the device between screens."
                if en else
                "Mengintegrasikan pembacaan barcode/QR lewat mobile_scanner, melepas kamera saat keluar route dan menahan scan ganda, sehingga pemindai tidak menggantungkan perangkat antar layar.",
                "Kept item mutation sync consistent with the backend so stock counts stayed correct after a reconnect, then tested across Android screen densities rather than a single reference device."
                if en else
                "Menjaga sinkronisasi mutasi item tetap konsisten dengan backend supaya jumlah stok benar setelah koneksi pulih, lalu menguji di berbagai kerapatan layar Android ketimbang satu perangkat acuan.",
            ],
        },
        {
            "title": ("Panel Assembler, Wirer & Tester/Support (Contract)" if en
                      else "Panel Assembler, Wirer & Tester/Support (Kontrak)"),
            "dates": "Jan 2023 – Sep 2025",
            "sub": ("Team Aligness · Smart Greenhouse Project, Ministry of Agriculture — Subang & Sumedang"
                    if en else
                    "Team Aligness · Proyek Smart Greenhouse, Kementerian Pertanian — Subang & Sumedang"),
            "bullets": [
                "Commissioned seven control panels across seven 18 × 18 m greenhouse sites, then supported them in service: diagnosing faults to root cause — mode switching that would not latch, relay chatter, nodes dropping their link — instead of swapping parts until something came back on."
                if en else
                "Mengomisioning tujuh panel kontrol di tujuh lokasi greenhouse 18 × 18 m, lalu mendukungnya saat sudah berjalan: mendiagnosis gangguan sampai akar masalah — peralihan mode tak mengunci, relay chatter, node lepas koneksi — bukan menukar komponen sampai kebetulan hidup.",
                "Documented each fault and its fix, and escalated in writing that two of the seven sites could not hold automated mode — the habit of testing on the real device in real conditions, which is what I carried into mobile work."
                if en else
                "Mendokumentasikan tiap gangguan dan perbaikannya, serta mengeskalasi tertulis bahwa dua dari tujuh situs tidak mampu bertahan di mode otomatis — kebiasaan menguji di perangkat dan kondisi sebenarnya yang saya bawa ke kerja mobile.",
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
            "title": ("Arjuna Mobile — Warehouse Inventory App" if en
                      else "Arjuna Mobile — Aplikasi Inventaris Gudang"),
            "dates": "2025 – 2026",
            "sub": "Leapfactor · PT Lattice Teknologi Mandiri — Flutter Developer",
            "bullets": [
                "A Flutter/Dart inventory app for warehouse staff working on the floor: item lookup, barcode/QR capture through mobile_scanner, and mutation flows that stay consistent with the backend when the connection drops mid-count."
                if en else
                "Aplikasi inventaris Flutter/Dart untuk staf gudang di lapangan: pencarian item, penangkapan barcode/QR lewat mobile_scanner, dan alur mutasi yang tetap konsisten dengan backend saat koneksi putus di tengah penghitungan.",
                "Modular codebase with Provider state management over token-authenticated REST endpoints, so session, navigation and item state stay separate from the widgets that draw them."
                if en else
                "Basis kode modular dengan Provider di atas endpoint REST bertoken, sehingga state sesi, navigasi, dan item terpisah dari widget yang menggambarnya.",
            ],
        },
        {
            "title": ("Flood & Water-Tank Monitoring — Companion App" if en
                      else "Flood & Water-Tank Monitoring — Aplikasi Pendamping"),
            "dates": "2026 – Present" if en else "2026 – Sekarang",
            "sub": "Team Aligness — UI/UX Designer",
            "bullets": [
                "Designed all 25 screens of the companion app — nine auth, seven home and status, five device pairing, four settings — on the same status vocabulary as the 7-inch wall panel, so one fault reads identically on the wall and on the phone."
                if en else
                "Merancang seluruh 25 layar aplikasi pendamping — sembilan autentikasi, tujuh beranda dan status, lima pemasangan perangkat, empat pengaturan — dengan kosakata status yang sama seperti panel dinding 7 inci, supaya satu gangguan terbaca identik di dinding dan di ponsel.",
                "Added the Messages surface the panel cannot offer: the panel can only warn someone standing in front of it — which is exactly the failure the system existed to solve."
                if en else
                "Menambahkan permukaan Messages yang tidak bisa diberikan panel: panel hanya bisa memperingatkan orang yang berdiri di depannya — justru kegagalan yang ingin dipecahkan sistem ini.",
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
        ("Mobile",
         ("Flutter, Dart, Kotlin (Android), Provider state management, mobile_scanner "
          "(camera & barcode), responsive layout, Android device compatibility"
          if en else
          "Flutter, Dart, Kotlin (Android), Provider state management, mobile_scanner "
          "(kamera & barcode), tata letak responsif, kompatibilitas perangkat Android")),
        ("Programming Languages" if en else "Bahasa Pemrograman",
         "Dart, Kotlin, Python, C/C++, SQL, JavaScript, PHP, HTML/CSS"),
        ("Android & Tooling" if en else "Android & Tools",
         "Android Studio, Gradle, Git & GitHub, VS Code, Postman"),
        ("Backend & Data",
         ("REST APIs, token auth, Django, Laravel, PostgreSQL, MySQL, Docker" if en else
          "REST API, token auth, Django, Laravel, PostgreSQL, MySQL, Docker")),
        ("Interface Design" if en else "Desain Antarmuka",
         ("Figma, status vocabulary and colour system, panel and phone layout for "
          "non-technical readers"
          if en else
          "Figma, kosakata status dan sistem warna, tata letak panel dan ponsel untuk "
          "pembaca non-teknis")),
        ("Analysis & Documentation" if en else "Analisis & Dokumentasi",
         ("SRS/SyRS, UML, ERD, DFD, Agile & Waterfall (CSA certified)" if en else
          "SRS/SyRS, UML, ERD, DFD, Agile & Waterfall (sertifikasi CSA)")),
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
    cp.title = "Hilmy Abdurrahman Darmawan — CV (Mobile Developer)"
    cp.subject = "Curriculum Vitae"
    cp.keywords = ("Mobile Developer, Flutter, Dart, Kotlin, Android, Provider, mobile_scanner, "
                   "REST API, Django, PostgreSQL, UI/UX, Figma, Warehouse Inventory, "
                   "Cross-platform Application")

    doc.save(out_path)
    print(f"wrote {out_path}")


if __name__ == "__main__":
    build('en', 'assets/CV_Hilmy_Abdurrahman_Darmawan_Mobile.docx')
    build('id', 'assets/CV_Hilmy_Abdurrahman_Darmawan_Mobile_ID.docx')
