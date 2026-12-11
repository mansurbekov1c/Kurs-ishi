#!/usr/bin/env python3
"""Kurs ishi Word (.docx) yig'uvchisi.

Ishlatish:
    python3 yigish.py <talaba_papkasi>            # .docx yig'adi, PDF orqali mundarija raqamlarini
                                                   # topadi va betlar to'lishi haqida hisobot beradi
    python3 yigish.py <talaba_papkasi> --tez       # faqat .docx (mundarija raqamlari eskisicha)

    Formulalar odatda YANGI uslubda (2026-12-11 dan): STIX Two Math shrifti, alohida formula chegarasiz
    jadvalda — o'rtada displey formula (kasr to'liq, yig'indi chegaralari ustida/ostida), o'ngda raqam
    oddiy matn (MathType "Convert Equations" raqamni formulaga qo'shmaydi).
      --eski                        ESKI uslub: Cambria Math, raqam tab bilan (muammo chiqsa shunga qaytiladi)
      --matshrift="..."             formulalar shriftini almashtirish

Manba: <talaba_papkasi>/manba/malumot.md (anketa jadvali) va manba/matn/*.md (belgilash README.md da).
Natija: <talaba_papkasi>/<Familiya_Ism>.docx, tekshiruv PDF va rasmlar: manba/tekshiruv/.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING, WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls
from docx.oxml.ns import qn
from docx.shared import Cm, Pt
from lxml import etree

DASTUR = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(DASTUR)
LOGO = os.path.join(REPO, "shablon", "logo.png")
REJA_BET_RAQAMI = False  # yoriqnoma.md 5-bo'lim: hozircha REJA, bet raqamlarisiz

M_NS = "http://schemas.openxmlformats.org/officeDocument/2006/math"
W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"

STANDART = {"Fakultet": "Fizika-matematika",
            "Yo'nalish": "Mexanika va matematik modellashtirish"}
# Muqovada kafedra yozilmaydi (yoriqnoma.md 4-bo'lim, 2026-12-11).

MATN_ENI = 17.0          # sm: 21 - 2.5 - 1.5
SHRIFT = "Times New Roman"
# Formulalar uslubi (2026-12-11 dan YANGI uslub odatiy — yoriqnoma.md 8-bo'lim):
#   shrift STIX Two Math (Times'ga o'xshash, MathType ko'rinishiga yaqin; kompyuterda o'rnatilgan bo'lishi kerak:
#   kurs_ishi/word/shrift/shrift-ornatish.ps1); alohida formula chegarasiz jadvalda — o'rtada displey formula,
#   o'ngda raqam oddiy matn (MathType'ga toza o'tadi).
# ESKI uslubga qaytish (Cambria Math + tab bilan raqam): buyruqqa --eski qo'shiladi.
YANGI_SHRIFT, ESKI_SHRIFT = "STIX Two Math", "Cambria Math"
MATEMATIK_SHRIFT = YANGI_SHRIFT   # --matshrift="..." bilan almashtirish mumkin
DISPLEY = True                    # --eski: False
ROMAN = {"I": 1, "II": 2, "III": 3, "IV": 4, "V": 5}


# ----------------------------------------------------------------------------- yordamchilar
def uz(matn):
    """O'zbekcha tutuq belgilarini bir xil qiladi: o‘ g‘ (U+2018), qolgani ’ (U+2019)."""
    matn = re.sub(r'"([^"]*)"', "\u201c\\1\u201d", matn)
    matn = re.sub(r"([oOgG])['‘’ʻʼ`]", "\\1\u2018", matn)
    return re.sub(r"['ʼ`]", "\u2019", matn)


def malumot_oqi(papka):
    yol = os.path.join(papka, "manba", "malumot.md")
    d = dict(STANDART)
    for qator in open(yol, encoding="utf-8"):
        m = re.match(r"\|\s*([^|]+?)\s*\|\s*([^|]*?)\s*\|", qator)
        if m and m.group(1) not in ("Maydon", "---"):
            qiymat = re.sub(r"\s*\(standart\)\s*$", "", m.group(2))
            if qiymat:
                d[m.group(1)] = qiymat
    for k in ("Talaba", "Guruh", "Mavzu", "Rahbar"):
        if not d.get(k):
            sys.exit(f"malumot.md da '{k}' yo'q")
    d.setdefault("Yil", "2026")
    return d


# ----------------------------------------------------------------------------- formulalar (LaTeX -> OMML)
class Formulalar:
    """LaTeX formulalarni pandoc orqali Word formulasiga (OMML) aylantiradi."""

    def __init__(self, keshyol):
        self.keshyol = keshyol
        self.kesh = json.load(open(keshyol, encoding="utf-8")) if os.path.exists(keshyol) else {}

    def tayyorla(self, royxat):
        yangi = [f for f in dict.fromkeys(royxat) if f not in self.kesh]
        if not yangi:
            return
        with tempfile.TemporaryDirectory() as t:
            md = os.path.join(t, "f.md")
            with open(md, "w", encoding="utf-8") as f:
                for i, lat in enumerate(yangi):
                    f.write(f"F{i} ${lat}$\n\n")
            out = os.path.join(t, "f.docx")
            subprocess.run(["pandoc", md, "-f", "markdown", "-o", out], check=True)
            shutil.unpack_archive(out, os.path.join(t, "x"), "zip")
            tree = etree.parse(os.path.join(t, "x", "word", "document.xml"))
            ns = {"w": W_NS, "m": M_NS}
            for p in tree.iter(f"{{{W_NS}}}p"):
                txt = "".join(p.xpath(".//w:t/text()", namespaces=ns)).strip()
                m = re.match(r"F(\d+)", txt)
                if not m:
                    continue
                om = p.find(f".//{{{M_NS}}}oMath")
                if om is None:
                    sys.exit(f"Formula aylanmadi: {yangi[int(m.group(1))]}")
                self.kesh[yangi[int(m.group(1))]] = etree.tostring(om, encoding="unicode")
        for lat in yangi:
            if lat not in self.kesh:
                sys.exit(f"Formula aylanmadi: {lat}")
        json.dump(self.kesh, open(self.keshyol, "w", encoding="utf-8"), ensure_ascii=False, indent=0)

    def element(self, lat, olcham=28):
        el = parse_xml(self.kesh[lat].replace("<m:oMath", f'<m:oMath xmlns:w="{W_NS}"', 1)
                       if "xmlns:w=" not in self.kesh[lat] else self.kesh[lat])
        for r in el.iter(f"{{{M_NS}}}r"):
            rpr = etree.SubElement(r, qn("w:rPr"))
            f = etree.SubElement(rpr, qn("w:rFonts"))
            for a in ("w:ascii", "w:hAnsi", "w:cs"):
                f.set(qn(a), MATEMATIK_SHRIFT)
            etree.SubElement(rpr, qn("w:sz")).set(qn("w:val"), str(olcham))
            etree.SubElement(rpr, qn("w:szCs")).set(qn("w:val"), str(olcham))
            r.remove(rpr)
            mrpr = r.find(f"{{{M_NS}}}rPr")
            r.insert(1 if mrpr is not None else 0, rpr)
        for npr in el.iter(f"{{{M_NS}}}naryPr"):
            if npr.find(f"{{{M_NS}}}limLoc") is None:
                ll = etree.SubElement(npr, f"{{{M_NS}}}limLoc")
                ll.set(f"{{{M_NS}}}val", "undOvr")
        return el

    def displey(self, lat, olcham=28):
        """Alohida qatordagi formula: <m:oMathPara> — Word uni displey ko'rinishda chizadi
        (kasr to'liq o'lchamda, yig'indi chegaralari ustida/ostida). Raqam formulaga KIRMAYDI:
        MathType "Convert Equations" formulani toza o'girishi uchun u qo'shni katakda oddiy matn."""
        para = etree.Element(f"{{{M_NS}}}oMathPara")
        para.append(self.element(lat, olcham))
        return para


# ----------------------------------------------------------------------------- matnni o'qish
INLINE = re.compile(r"(\$[^$]+\$|\*\*[^*]+\*\*|\*[^*]+\*|@(?:eq|rasm|jadval):[A-Za-z0-9_]+)")


def bloklar_oqi(papka):
    """matn/*.md -> bloklar ro'yxati."""
    matn = os.path.join(papka, "manba", "matn")
    bloklar = []
    for fayl in sorted(os.listdir(matn)):
        if not fayl.endswith(".md"):
            continue
        kod = None   # ``` ... ``` ichidagi qatorlar (dastur kodi listingi)
        for qator in open(os.path.join(matn, fayl), encoding="utf-8"):
            q = qator.rstrip("\n").strip()
            if q.startswith("```"):
                if kod is None:
                    kod = []
                else:
                    bloklar.append(("kod", kod))
                    kod = None
                continue
            if kod is not None:
                kod.append(qator.rstrip("\n").rstrip().replace("\t", "    "))
                continue
            if not q or q.startswith("%"):
                continue
            if q.startswith("# "):
                bloklar.append(("bob", q[2:].strip()))
            elif q.startswith("## "):
                bloklar.append(("bolim", q[3:].strip()))
            elif q.startswith("$$"):
                m = re.match(r"\$\$(.+?)\$\$\s*(?:\{(?:#([\w\-]+)|(-))\})?\s*$", q)
                if not m:
                    sys.exit(f"Formula qatori noto'g'ri: {q}")
                bloklar.append(("formula", m.group(1).strip(), m.group(2) or m.group(3)))
            elif q.startswith("!rasm"):
                qism = [s.strip() for s in q[5:].split("|")]
                bloklar.append(("rasm", qism[0], qism[1], float(qism[2]), qism[3]))
            elif q.startswith("!jadval"):
                qism = [s.strip() for s in q[7:].split("|", 1)]
                bloklar.append(("jadval", qism[0], qism[1], []))
            elif q.startswith("||"):
                if not bloklar or bloklar[-1][0] != "jadval":
                    sys.exit(f"Jadval qatori '!jadval' dan keyin bo'lishi kerak: {q}")
                bloklar[-1][3].append([c.strip() for c in q[2:].strip().strip("|").split("|")])
            elif q.startswith("|"):
                bloklar.append(("xatboshisiz", q[1:].strip()))
            else:
                bloklar.append(("matn", q))
    return bloklar


def raqamla(bloklar):
    """Formula, rasm va jadval raqamlari (havolalar uchun)."""
    eq, rasm = {}, {}
    n, bob, rn, jn = 0, 0, 0, 0
    for b in bloklar:
        if b[0] == "bob":
            bob = ROMAN.get(b[1].split(".")[0].strip(), bob + 1)
            rn = jn = 0
        elif b[0] == "jadval":
            jn += 1
            rasm["jadval:" + b[1]] = f"{bob}.{jn}"
        elif b[0] == "formula":
            if b[2] == "-":          # {-} — raqamsiz formula
                continue
            n += 1
            if b[2]:
                if b[2] in eq:
                    sys.exit(f"Formula nomi takrorlangan: {b[2]}")
                eq[b[2]] = str(n)
        elif b[0] == "rasm":
            rn += 1
            rasm[b[1]] = f"{bob}.{rn}"
    return eq, rasm


# ----------------------------------------------------------------------------- Word qurish
class Quruvchi:
    def __init__(self, papka, info, formulalar, toc_betlar):
        self.papka, self.info, self.f, self.toc_betlar = papka, info, formulalar, toc_betlar
        self.doc = Document()
        self._uslublar()

    # --- umumiy sozlamalar
    def _uslublar(self):
        st = self.doc.styles["Normal"]
        st.font.name = SHRIFT
        st.font.size = Pt(14)
        rpr = st.element.get_or_add_rPr()
        rf = rpr.find(qn("w:rFonts"))
        for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
            rf.set(qn(a), SHRIFT)
        pf = st.paragraph_format
        pf.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
        pf.space_before = Pt(0)
        pf.space_after = Pt(0)
        pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        pf.first_line_indent = Cm(1.25)
        pf.widow_control = False
        s = self.doc.sections[0]
        s.page_width, s.page_height = Cm(21.0), Cm(29.7)
        s.left_margin, s.right_margin = Cm(2.5), Cm(1.5)
        s.top_margin, s.bottom_margin = Cm(2.0), Cm(2.0)
        s.header_distance, s.footer_distance = Cm(1.0), Cm(0.8)
        s.different_first_page_header_footer = True
        fp = s.footer.paragraphs[0]
        fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        fp.paragraph_format.first_line_indent = Cm(0)
        fp.paragraph_format.line_spacing = 1.0
        self._maydon(fp, "PAGE")
        # formulalar shrifti
        mp = parse_xml(f'<m:mathPr xmlns:m="{M_NS}"><m:mathFont m:val="{MATEMATIK_SHRIFT}"/><m:brkBin m:val="before"/>'
                       '<m:smallFrac m:val="0"/><m:dispDef/><m:lMargin m:val="0"/><m:rMargin m:val="0"/>'
                       '<m:defJc m:val="centerGroup"/><m:intLim m:val="subSup"/><m:naryLim m:val="undOvr"/></m:mathPr>')
        for eski in self.doc.settings.element.findall(f"{{{M_NS}}}mathPr"):
            self.doc.settings.element.remove(eski)   # andozadagi Cambria Math sozlamasi qolmasin
        self.doc.settings.element.append(mp)
        # Word 2013+ rejimi ("Compatibility Mode" bo'lmasin)
        st_el = self.doc.settings.element
        compat = st_el.find(qn("w:compat"))
        if compat is None:
            compat = OxmlElement("w:compat")
            st_el.append(compat)
        for cs in compat.findall(qn("w:compatSetting")):
            if cs.get(qn("w:name")) == "compatibilityMode":
                compat.remove(cs)
        cs = OxmlElement("w:compatSetting")
        for k, v in (("w:name", "compatibilityMode"), ("w:uri", "http://schemas.microsoft.com/office/word"), ("w:val", "15")):
            cs.set(qn(k), v)
        compat.append(cs)

    def _maydon(self, p, kod):
        r = p.add_run()
        for tur, matn in (("begin", None), (None, kod), ("separate", None), (None, "1"), ("end", None)):
            if tur:
                e = OxmlElement("w:fldChar")
                e.set(qn("w:fldCharType"), tur)
                r._r.append(e)
            elif matn == kod:
                e = OxmlElement("w:instrText")
                e.set(qn("xml:space"), "preserve")
                e.text = f" {kod} "
                r._r.append(e)
            else:
                e = OxmlElement("w:t")
                e.text = matn
                r._r.append(e)
        r.font.size = Pt(14)

    def para(self, align=None, indent=True, oraliq=None, oldin=0, keyin=0):
        p = self.doc.add_paragraph()
        pf = p.paragraph_format
        if align is not None:
            pf.alignment = align
        if not indent:
            pf.first_line_indent = Cm(0)
        if oraliq is not None:
            pf.line_spacing = oraliq
        pf.space_before, pf.space_after = Pt(oldin), Pt(keyin)
        return p

    def run(self, p, matn, bold=False, italic=False, size=None, caps=False):
        r = p.add_run(uz(matn))
        r.bold, r.italic = bold or None, italic or None
        if size:
            r.font.size = Pt(size)
        if caps:
            r.text = r.text.upper()
        return r

    def qator(self, p, matn, size=None):
        """Matn ichidagi $formula$, **qalin**, *kursiv*, @eq:nom, @rasm:nom ni qo'shadi."""
        for bo in INLINE.split(matn):
            if not bo:
                continue
            if bo.startswith("$") and bo.endswith("$") and len(bo) > 1:
                p._p.append(self.f.element(bo[1:-1], olcham=2 * (size or 14)))
            elif bo.startswith("**"):
                self.qator_qalin(p, bo[2:-2], size)
            elif bo.startswith("*"):
                self.run(p, bo[1:-1], italic=True, size=size)
            elif bo.startswith("@eq:"):
                self.run(p, self.eq[bo[4:]], size=size)
            elif bo.startswith("@rasm:"):
                self.run(p, self.rasm[bo[6:]], size=size)
            elif bo.startswith("@jadval:"):
                self.run(p, self.rasm[bo[1:]], size=size)
            else:
                self.run(p, bo, size=size)

    def qator_qalin(self, p, matn, size):
        for bo in re.split(r"(\$[^$]+\$)", matn):
            if bo.startswith("$"):
                p._p.append(self.f.element(bo[1:-1], olcham=2 * (size or 14)))
            elif bo:
                self.run(p, bo, bold=True, size=size)

    # --- muqova
    def muqova(self):
        i = self.info
        p = self.para(WD_ALIGN_PARAGRAPH.CENTER, False, 1.15)
        self.run(p, "O'ZBEKISTON RESPUBLIKASI OLIY TA'LIM, FAN VA INNOVATSIYALAR VAZIRLIGI", bold=True)
        p = self.para(WD_ALIGN_PARAGRAPH.CENTER, False, 1.15, oldin=6)
        self.run(p, f"ABU RAYHON BERUNIY NOMIDAGI URGANCH DAVLAT UNIVERSITETI {i['Fakultet']} FAKULTETI".upper(),
                 bold=True)
        p = self.para(WD_ALIGN_PARAGRAPH.CENTER, False, 1.0, oldin=24, keyin=24)
        p.add_run().add_picture(LOGO, width=Cm(4.2))
        p = self.para(WD_ALIGN_PARAGRAPH.CENTER, False, 1.5)
        yonalish = i["Yo'nalish"]
        self.run(p, f"{i['Guruh']}-guruh {yonalish} guruhi talabasi {i['Talaba']}ning "
                    f"\u201c{i['Mavzu']}\u201d mavzusida yozgan")
        p = self.para(WD_ALIGN_PARAGRAPH.CENTER, False, 1.0, oldin=30, keyin=36)
        self.run(p, "KURS ISHI", bold=True, size=72)
        for nom, ism in (("Bajardi:", i["Talaba"]), ("Tekshirdi:", i["Rahbar"]), ("Baholash:", "")):
            p = self.para(WD_ALIGN_PARAGRAPH.LEFT, False, 1.5, keyin=6)
            p.paragraph_format.tab_stops.add_tab_stop(Cm(3.2))
            p.paragraph_format.tab_stops.add_tab_stop(Cm(8.5))
            self.run(p, f"{nom}\t____________" + (f"\t{ism}" if ism else ""))
        p = self.para(WD_ALIGN_PARAGRAPH.CENTER, False, 1.0, oldin=self.toc_betlar.get("_muqova", 60))
        self.run(p, f"Urganch-{i['Yil']}.", bold=True)

    # --- reja (mundarija)
    # REJA_BET_RAQAMI = True bo'lsa: sarlavha "MUNDARIJA", nuqtalar va bet raqamlari bilan.
    # Hozircha (rahbar tasdig'igacha): sarlavha "REJA", bet raqamlari va nuqtalarsiz.
    def mundarija(self, bloklar):
        p = self.para(WD_ALIGN_PARAGRAPH.CENTER, False, keyin=12)
        p.paragraph_format.page_break_before = True
        self.run(p, "MUNDARIJA" if REJA_BET_RAQAMI else "REJA", bold=True)
        for b in bloklar:
            if b[0] not in ("bob", "bolim"):
                continue
            p = self.para(WD_ALIGN_PARAGRAPH.LEFT, False)
            p.paragraph_format.left_indent = Cm(0 if b[0] == "bob" else 0.8)
            if REJA_BET_RAQAMI:
                p.paragraph_format.tab_stops.add_tab_stop(Cm(MATN_ENI), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)
                bet = self.toc_betlar.get(b[1], "0")
                self.run(p, f"{b[1]}\t{bet}")
            else:
                self.run(p, b[1])

    # --- asosiy matn
    def asosiy(self, bloklar):
        self.eq, self.rasm = raqamla(bloklar)
        n = 0
        for b in bloklar:
            t = b[0]
            if t == "bob":
                p = self.para(WD_ALIGN_PARAGRAPH.CENTER, False, keyin=12)
                p.paragraph_format.page_break_before = True
                p.paragraph_format.keep_with_next = True
                self.run(p, b[1].upper(), bold=True)
            elif t == "bolim":
                p = self.para(WD_ALIGN_PARAGRAPH.CENTER, False, oldin=6, keyin=6)
                p.paragraph_format.keep_with_next = True
                self.run(p, b[1], bold=True)
            elif t == "matn":
                self.qator(self.para(), b[1])
            elif t == "kod":
                self.kod_listing(b[1])
            elif t == "jadval":
                self.jadval(b)
            elif t == "xatboshisiz":
                self.qator(self.para(indent=False), b[1])
            elif t == "formula":
                raqamsiz = b[2] == "-"
                if not raqamsiz:
                    n += 1
                if DISPLEY:
                    self.displey_formula(b[1], None if raqamsiz else n)
                    continue
                p = self.para(WD_ALIGN_PARAGRAPH.LEFT, False)
                ts = p.paragraph_format.tab_stops
                ts.add_tab_stop(Cm(MATN_ENI / 2), WD_TAB_ALIGNMENT.CENTER)
                ts.add_tab_stop(Cm(MATN_ENI), WD_TAB_ALIGNMENT.RIGHT)
                p.paragraph_format.keep_together = True
                p.add_run("\t")
                p._p.append(self.f.element(b[1]))
                if not raqamsiz:
                    p.add_run(f"\t({n})")
            elif t == "rasm":
                p = self.para(WD_ALIGN_PARAGRAPH.CENTER, False, 1.0, oldin=6, keyin=4)
                p.paragraph_format.keep_with_next = True
                p.add_run().add_picture(os.path.join(self.papka, "manba", "chizmalar", b[2]), width=Cm(b[3]))
                p = self.para(WD_ALIGN_PARAGRAPH.CENTER, False, 1.0, keyin=8)
                self.run(p, f"{self.rasm[b[1]]}-rasm.", bold=True, size=12)
                self.qator(p, " " + b[4], size=12)

    def jadval(self, b):
        """Jadval: ustida markazda '2.1-jadval. Nomi' (12 pt), ichida 12 pt, bittalik interval, chiziqli to'r.
        Birinchi qator — sarlavha (qalin, har betda takrorlanadi)."""
        _, nom, sarlavha, qatorlar = b
        p = self.para(WD_ALIGN_PARAGRAPH.CENTER, False, 1.0, oldin=6, keyin=4)
        p.paragraph_format.keep_with_next = True
        self.run(p, f"{self.rasm['jadval:' + nom]}-jadval.", bold=True, size=12)
        self.qator(p, " " + sarlavha, size=12)
        ustun = max(len(q) for q in qatorlar)
        t = self.doc.add_table(rows=len(qatorlar), cols=ustun)
        t.style = self.doc.styles["Table Grid"]
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        for i, q in enumerate(qatorlar):
            tr = t.rows[i]._tr.get_or_add_trPr()
            tr.append(OxmlElement("w:cantSplit"))
            if i == 0:
                tr.append(OxmlElement("w:tblHeader"))
            for j in range(ustun):
                kat = t.cell(i, j)
                kat.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
                kp = kat.paragraphs[0]
                kp.alignment = WD_ALIGN_PARAGRAPH.CENTER
                pf = kp.paragraph_format
                pf.first_line_indent = Cm(0)
                pf.line_spacing = 1.0
                pf.space_before = pf.space_after = Pt(1)
                if i < len(qatorlar) - 1:
                    pf.keep_with_next = True
                matn = q[j] if j < len(q) else ""
                if i == 0:
                    self.qator_qalin(kp, matn, 12)
                else:
                    self.qator(kp, matn, size=12)
        p = self.para(WD_ALIGN_PARAGRAPH.LEFT, False, 1.0)   # jadvaldan keyin kichik bo'shliq
        p.add_run(" ").font.size = Pt(6)

    def kod_listing(self, qatorlar):
        """Dastur kodi: ingichka ramkali, och kulrang fonli 1x1 jadval ichida; Courier New 10 pt,
        qator oralig'i aniq 11.5 pt, chapga tekis, chekinishlar saqlanadi. Ketma-ket bo'sh qatorlar bittaga
        qisqartiriladi. Tutuq belgilari o'zgartirilmaydi (kod buzilmasin). Jadval betlar orasida bo'linishi mumkin."""
        toza = []
        for q in qatorlar:
            if q.strip() or (toza and toza[-1].strip()):
                toza.append(q)
        while toza and not toza[-1].strip():
            toza.pop()
        p = self.para(WD_ALIGN_PARAGRAPH.LEFT, False, 1.0)     # jadvaldan oldin kichik bo'shliq
        p.add_run(" ").font.size = Pt(4)
        t = self.doc.add_table(rows=1, cols=1)
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        t.autofit = False
        tpr = t._tbl.tblPr
        for eski in tpr.findall(qn("w:tblBorders")) + tpr.findall(qn("w:tblCellMar")):
            tpr.remove(eski)
        tpr.append(parse_xml(
            f'<w:tblBorders {nsdecls("w")}>' + "".join(
                f'<w:{c} w:val="single" w:sz="4" w:space="0" w:color="808080"/>' for c in ("top", "left", "bottom", "right"))
            + "</w:tblBorders>"))
        tpr.append(parse_xml(f'<w:tblCellMar {nsdecls("w")}><w:top w:w="85" w:type="dxa"/><w:left w:w="142" w:type="dxa"/>'
                             '<w:bottom w:w="85" w:type="dxa"/><w:right w:w="113" w:type="dxa"/></w:tblCellMar>'))
        kat = t.rows[0].cells[0]
        kat.width = Cm(MATN_ENI)
        kat._tc.get_or_add_tcPr().append(parse_xml(f'<w:shd {nsdecls("w")} w:val="clear" w:color="auto" w:fill="F2F2F2"/>'))
        for k, q in enumerate(toza):
            kp = kat.paragraphs[0] if k == 0 else kat.add_paragraph()
            pf = kp.paragraph_format
            pf.alignment = WD_ALIGN_PARAGRAPH.LEFT
            pf.first_line_indent = Cm(0)
            pf.line_spacing_rule = WD_LINE_SPACING.EXACTLY
            pf.line_spacing = Pt(11.5)
            pf.space_before = pf.space_after = Pt(0)
            pf.widow_control = True
            r = kp.add_run(q if q else " ")
            r.font.name = "Courier New"
            rf = r._r.get_or_add_rPr().get_or_add_rFonts()
            for a in ("w:hAnsi", "w:cs", "w:eastAsia"):
                rf.set(qn(a), "Courier New")
            r.font.size = Pt(10)
        p = self.para(WD_ALIGN_PARAGRAPH.LEFT, False, 1.0)     # jadvaldan keyin kichik bo'shliq
        p.add_run(" ").font.size = Pt(4)

    def displey_formula(self, lat, n):
        """Chegarasiz 1x3 jadval: [bo'sh | formula (o'rtada) | (n) (o'ng chetda)], eni = matn eni."""
        chet = 1.5
        eni = [chet, MATN_ENI - 2 * chet, chet]
        t = self.doc.add_table(rows=1, cols=3)
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        t.autofit = False
        tpr = t._tbl.tblPr
        for eski in tpr.findall(qn("w:tblBorders")) + tpr.findall(qn("w:tblCellMar")):
            tpr.remove(eski)
        tpr.append(parse_xml(
            f'<w:tblBorders {nsdecls("w")}>' + "".join(
                f'<w:{c} w:val="nil"/>' for c in ("top", "left", "bottom", "right", "insideH", "insideV"))
            + "</w:tblBorders>"))
        tpr.append(parse_xml(f'<w:tblCellMar {nsdecls("w")}><w:left w:w="0" w:type="dxa"/>'
                             '<w:right w:w="0" w:type="dxa"/></w:tblCellMar>'))
        lay = OxmlElement("w:tblLayout")
        lay.set(qn("w:type"), "fixed")
        tpr.append(lay)
        qator = t.rows[0]
        trpr = qator._tr.get_or_add_trPr()
        trpr.append(OxmlElement("w:cantSplit"))
        for k, kat in enumerate(qator.cells):
            kat.width = Cm(eni[k])
            kat.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            pf = kat.paragraphs[0].paragraph_format
            pf.first_line_indent = Cm(0)
            pf.space_before, pf.space_after = Pt(0), Pt(0)
            pf.keep_together = True
        kat = qator.cells[1].paragraphs[0]
        kat.alignment = WD_ALIGN_PARAGRAPH.CENTER
        kat._p.append(self.f.displey(lat))
        kat = qator.cells[2].paragraphs[0]
        kat.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        if n is not None:
            kat.add_run(f"({n})")

    def saqla(self, yol):
        self.doc.save(yol)


# ----------------------------------------------------------------------------- PDF tekshiruvi
def soffice_yoli():
    """Windows'da soffice.exe PDF tayyor bo'lmasdan qaytadi — konsol varianti soffice.com ishlatiladi."""
    if os.name == "nt":
        for yol in (shutil.which("soffice.com"),
                    r"C:\Program Files\LibreOffice\program\soffice.com"):
            if yol and os.path.exists(yol):
                return yol
    return "soffice"


def pdfga(docx, papka):
    os.makedirs(papka, exist_ok=True)
    subprocess.run([soffice_yoli(), "--headless", "--convert-to", "pdf", "--outdir", papka, docx],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return os.path.join(papka, os.path.splitext(os.path.basename(docx))[0] + ".pdf")


def norm(s):
    return re.sub(r"[^0-9a-zа-я]", "", uz(s).lower().replace("\u2018", "").replace("\u2019", ""))


def tahlil(pdf, bloklar):
    import pdfplumber
    natija = {"betlar": 0, "sarlavhalar": {}, "bosh_joy": []}
    with pdfplumber.open(pdf) as d:
        natija["betlar"] = len(d.pages)
        matnlar = [norm(p.extract_text() or "") for p in d.pages]
        boshla = 2
        for b in bloklar:
            if b[0] not in ("bob", "bolim"):
                continue
            k = norm(b[1])
            for i in range(boshla, len(matnlar)):
                if k in matnlar[i]:
                    natija["sarlavhalar"][b[1]] = i + 1
                    boshla = i
                    break
        pastki = d.pages[0].height - 2.0 / 2.54 * 72
        for i, p in enumerate(d.pages):
            obj = [o["bottom"] for o in p.chars + p.images + p.rects + p.lines + p.curves
                   if o["bottom"] < pastki + 3]
            eng = max(obj) if obj else 0
            natija["bosh_joy"].append(round(pastki - eng, 1))
    return natija


# ----------------------------------------------------------------------------- asosiy
def yigish(papka, toc_betlar):
    info = malumot_oqi(papka)
    bloklar = bloklar_oqi(papka)
    tekshir = os.path.join(papka, "manba", "tekshiruv")
    os.makedirs(tekshir, exist_ok=True)
    f = Formulalar(os.path.join(tekshir, "formulalar_kesh.json"))
    lat = [b[1] for b in bloklar if b[0] == "formula"]
    for b in bloklar:
        if b[0] in ("matn", "xatboshisiz", "rasm"):
            lat += [m[1:-1] for m in re.findall(r"\$[^$]+\$", b[-1])]
        elif b[0] == "jadval":
            for matn in [b[2]] + [k for q in b[3] for k in q]:
                lat += [m[1:-1] for m in re.findall(r"\$[^$]+\$", matn)]
    f.tayyorla(lat)
    q = Quruvchi(papka, info, f, toc_betlar)
    cp = q.doc.core_properties
    cp.author = info["Talaba"]
    cp.last_modified_by = info["Talaba"]
    cp.title = info["Mavzu"]
    cp.comments = ""
    q.muqova()
    q.mundarija(bloklar)
    q.asosiy(bloklar)
    nom = re.sub(r"\s+", "_", info["Talaba"].strip()).replace("'", "")
    yol = os.path.join(papka, nom + ".docx")
    q.saqla(yol)
    return yol, bloklar, tekshir


def shrift_tekshir(nom):
    """Windows'da formulalar shrifti o'rnatilganini tekshiradi (o'rnatilmagan bo'lsa Word boshqa shrift qo'yadi)."""
    if os.name != "nt" or nom == ESKI_SHRIFT:
        return
    kalit = nom.replace(" ", "").lower()
    papkalar = [os.path.join(os.environ.get("WINDIR", r"C:\Windows"), "Fonts"),
                os.path.join(os.environ.get("LOCALAPPDATA", ""), "Microsoft", "Windows", "Fonts")]
    for pk in papkalar:
        if os.path.isdir(pk) and any(f.lower().startswith(kalit) for f in os.listdir(pk)):
            return
    print(f"DIQQAT: '{nom}' shrifti bu kompyuterda topilmadi — Word formulalarni boshqa shriftda ko'rsatadi.\n"
          "  O'rnatish: kurs_ishi/word/shrift/shrift-ornatish.ps1   yoki eski uslub: --eski")


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    papka = os.path.abspath(sys.argv[1])
    tez = "--tez" in sys.argv
    global MATEMATIK_SHRIFT, DISPLEY
    if "--eski" in sys.argv:
        MATEMATIK_SHRIFT, DISPLEY = ESKI_SHRIFT, False
    for a in sys.argv[2:]:
        if a.startswith("--matshrift="):
            MATEMATIK_SHRIFT = a.split("=", 1)[1].strip('"')
    shrift_tekshir(MATEMATIK_SHRIFT)
    print(f"Formulalar: {MATEMATIK_SHRIFT}, " + ("jadval (yangi uslub)" if DISPLEY else "tab (eski uslub)"))
    toc_yol = os.path.join(papka, "manba", "tekshiruv", "mundarija.json")
    toc = json.load(open(toc_yol, encoding="utf-8")) if os.path.exists(toc_yol) else {}
    yol, bloklar, tekshir = yigish(papka, toc)
    if tez:
        print("Yig'ildi:", yol)
        return
    for urinish in range(5):
        nat = tahlil(pdfga(yol, tekshir), bloklar)
        muq = toc.get("_muqova", 60)
        yangi_muq = max(0, round(muq + nat["bosh_joy"][0] - 4))
        if all(toc.get(k) == v for k, v in nat["sarlavhalar"].items()) and abs(yangi_muq - muq) <= 3:
            break
        toc = dict(nat["sarlavhalar"], _muqova=yangi_muq)
        json.dump(toc, open(toc_yol, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        yol, bloklar, tekshir = yigish(papka, toc)
    print("Yig'ildi:", yol)
    print("Betlar soni:", nat["betlar"])
    print("Mundarija:")
    for k, v in nat["sarlavhalar"].items():
        print(f"   {v:>3}  {k}")
    bob_bet = {v for k, v in nat["sarlavhalar"].items() if re.match(r"^[IVX]+\.", k)}
    print("Bet oxiridagi bo'sh joy (pt; >30 bo'lsa bet to'lmagan):")
    for i, g in enumerate(nat["bosh_joy"], 1):
        belgi = ""
        if g > 30 and i not in (1, 2, nat["betlar"]):
            belgi = "  <-- TO'LMAGAN" + ("  (keyingi bet yangi bob)" if (i + 1) in bob_bet else "")
        print(f"   {i:>3}: {g:6.1f}{belgi}")


if __name__ == "__main__":
    main()
