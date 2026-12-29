#!/usr/bin/env python3
# จัดหน้าเอกสาร Word ตามมาตรฐานของป่าน
# TH Sarabun New 16 / กระจายแบบไทย / ย่อหน้า 1.27 ซม. / หัวบทแรเงาหนาขีดเส้นใต้ / ตารางหัวน้ำเงิน / แยกภาษาตามช่วงข้อความ / เลขหน้ามุมขวาบน
# usage: python3 paan_word_format.py INPUT.docx [-o OUTPUT.docx] [--no-heading-guess] [--skip-first-page]
import argparse
import copy
import re

from docx import Document
from docx.enum.table import WD_ALIGN_VERTICAL
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt

FONT, HALF_PT = 'TH Sarabun New', '32'  # 16 pt
NAVY, LINE_GRAY, FILL_GRAY = '1F3864', 'A6A6A6', 'D9D9D9'
THAI = re.compile(r'[฀-๿]')
CHAPTER = re.compile(r'^(บทที่|บท|ภาคผนวก)\s')

RPR_ORDER = ['rStyle', 'rFonts', 'b', 'bCs', 'i', 'iCs', 'caps', 'smallCaps', 'strike', 'dstrike',
             'outline', 'shadow', 'emboss', 'imprint', 'noProof', 'snapToGrid', 'vanish', 'webHidden',
             'color', 'spacing', 'w', 'kern', 'position', 'sz', 'szCs', 'highlight', 'u', 'effect',
             'bdr', 'shd', 'fitText', 'vertAlign', 'rtl', 'cs', 'em', 'lang', 'eastAsianLayout',
             'specVanish', 'oMath', 'rPrChange']
PPR_AFTER_SHD = ['w:tabs', 'w:suppressAutoHyphens', 'w:kinsoku', 'w:wordWrap', 'w:overflowPunct',
                 'w:topLinePunct', 'w:autoSpaceDE', 'w:autoSpaceDN', 'w:bidi', 'w:adjustRightInd',
                 'w:snapToGrid', 'w:spacing', 'w:ind', 'w:contextualSpacing', 'w:mirrorIndents',
                 'w:suppressOverlap', 'w:jc', 'w:textDirection', 'w:textAlignment', 'w:textboxTightWrap',
                 'w:outlineLvl', 'w:divId', 'w:cnfStyle', 'w:rPr', 'w:sectPr', 'w:pPrChange']


def child(parent, tag, first=False):
    el = parent.find(qn(tag))
    if el is None:
        el = OxmlElement(tag)
        if first:
            parent.insert(0, el)
        else:
            parent.append(el)
    return el


def insert_before(parent, el, names):
    for n in names:
        anchor = parent.find(qn(n))
        if anchor is not None:
            anchor.addprevious(el)
            return
    parent.append(el)


def reorder(rpr):  # Word ต้องการลำดับ element ตาม schema มิฉะนั้นอาจแจ้งว่าไฟล์เสีย
    rank = {qn('w:' + t): i for i, t in enumerate(RPR_ORDER)}
    kids = sorted(list(rpr), key=lambda e: rank.get(e.tag, len(RPR_ORDER)))
    for k in kids:
        rpr.remove(k)
    rpr.extend(kids)


def set_color(c, hex_val):
    c.set(qn('w:val'), hex_val)
    for a in ('w:themeColor', 'w:themeShade', 'w:themeTint'):
        c.attrib.pop(qn(a), None)


def set_rpr(rpr, heading=False, bold=False, white=False, thai=True):
    f = child(rpr, 'w:rFonts', first=True)
    for a in ('w:ascii', 'w:hAnsi', 'w:cs', 'w:eastAsia'):
        f.set(qn(a), FONT)
    for a in ('w:asciiTheme', 'w:hAnsiTheme', 'w:cstheme', 'w:eastAsiaTheme'):
        f.attrib.pop(qn(a), None)
    if thai:
        f.set(qn('w:hint'), 'cs')
    else:
        f.attrib.pop(qn('w:hint'), None)
    child(rpr, 'w:sz').set(qn('w:val'), HALF_PT)
    child(rpr, 'w:szCs').set(qn('w:val'), HALF_PT)
    nop = rpr.find(qn('w:noProof'))
    if nop is not None:
        rpr.remove(nop)
    if heading or bold:
        for t in ('w:b', 'w:bCs'):
            child(rpr, t).attrib.pop(qn('w:val'), None)
    else:
        b = rpr.find(qn('w:b'))
        if b is not None and b.get(qn('w:val')) not in ('0', 'false'):
            child(rpr, 'w:bCs').attrib.pop(qn('w:val'), None)
    if heading:
        child(rpr, 'w:u').set(qn('w:val'), 'single')
        set_color(child(rpr, 'w:color'), '000000')
    if white:
        set_color(child(rpr, 'w:color'), 'FFFFFF')
    cs_el = rpr.find(qn('w:cs'))  # ช่วงไทยต้องมี <w:cs/> เพื่อให้ Word ตัดคำไทยได้ มิฉะนั้นกระจายแบบไทยจะยืดตัวอักษร
    if thai and cs_el is None:
        rpr.append(OxmlElement('w:cs'))
    elif not thai and cs_el is not None:
        rpr.remove(cs_el)
    lang = child(rpr, 'w:lang')
    lang.set(qn('w:val'), 'th-TH' if thai else 'en-US')
    if thai:
        lang.set(qn('w:bidi'), 'th-TH')
    else:
        lang.attrib.pop(qn('w:bidi'), None)
    reorder(rpr)


def split_segments(text):  # แบ่งข้อความเป็นช่วงไทยกับช่วงไม่ใช่ไทย ตัวเว้นวรรคและเครื่องหมายตามช่วงก่อนหน้า
    segs = []
    for ch in text:
        if THAI.match(ch):
            kind = True
        elif ch.isalnum():
            kind = False
        else:
            kind = segs[-1][1] if segs else False
        if segs and segs[-1][1] == kind:
            segs[-1][0] += ch
        else:
            segs.append([ch, kind])
    return [(s, k) for s, k in segs]


def split_run(r):  # ตัด run ที่มีทั้งไทยและอังกฤษให้เป็น run ย่อย
    kids = [c for c in r if c.tag != qn('w:rPr')]
    if len(kids) != 1 or kids[0].tag != qn('w:t'):
        return
    segs = split_segments(kids[0].text or '')
    if len(segs) < 2:
        return
    parent = r.getparent()
    idx = parent.index(r)
    for i, (seg, _) in enumerate(segs):
        nr = copy.deepcopy(r)
        t = nr.find(qn('w:t'))
        t.text = seg
        t.set(qn('xml:space'), 'preserve')
        parent.insert(idx + i, nr)
    parent.remove(r)


def tag_runs(p, **kw):
    for r in list(p._p.iter(qn('w:r'))):
        split_run(r)
    for r in list(p._p.iter(qn('w:r'))):
        text = ''.join(t.text or '' for t in r.iter(qn('w:t')))
        set_rpr(r.get_or_add_rPr(), thai=bool(THAI.search(text)), **kw)


def is_list(p):  # เลขข้อ/บุลเล็ต ทั้งที่ตั้งในย่อหน้าและในสไตล์ คงระยะเยื้องเดิมไว้
    if p._p.pPr is not None and p._p.pPr.find(qn('w:numPr')) is not None:
        return True
    st = p.style
    while st is not None:
        if (st.name or '').lower().startswith(('list', 'รายการ')):
            return True
        sp = st.element.find(qn('w:pPr'))
        if sp is not None and sp.find(qn('w:numPr')) is not None:
            return True
        st = st.base_style
    return False


def heading_level(p, guess):  # 1 = หัวบท, 2 = หัวข้อย่อย, 0 = เนื้อความ
    name = (p.style.name or '').lower() if p.style is not None else ''
    if name in ('heading 1', 'title', 'ชื่อเรื่อง'):
        return 1
    if name.startswith(('heading', 'หัวเรื่อง')):
        return 2
    if not guess:
        return 0
    text = p.text.strip()
    runs = [r for r in p.runs if r.text.strip()]
    if not runs or len(text) > 150 or not all(r.bold for r in runs):
        return 0
    return 1 if CHAPTER.match(text) else 2


def shade_para(ppr, fill):
    old = ppr.find(qn('w:shd'))
    if old is not None:
        ppr.remove(old)
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), fill)
    insert_before(ppr, shd, PPR_AFTER_SHD)


def bottom_border(ppr, color):
    bdr = OxmlElement('w:pBdr')
    b = OxmlElement('w:bottom')
    b.set(qn('w:val'), 'single')
    b.set(qn('w:sz'), '6')
    b.set(qn('w:space'), '1')
    b.set(qn('w:color'), color)
    bdr.append(b)
    insert_before(ppr, bdr, ['w:shd'] + PPR_AFTER_SHD)


def clear_indent(ppr):
    ind = ppr.find(qn('w:ind'))
    if ind is not None:
        for a in ('w:firstLine', 'w:firstLineChars', 'w:hanging', 'w:hangingChars'):
            ind.attrib.pop(qn(a), None)


def format_para(p, level):
    ppr = p._p.get_or_add_pPr()
    jc = ppr.find(qn('w:jc'))
    cur = jc.get(qn('w:val')) if jc is not None else None
    centered = cur in ('center', 'right', 'end')
    tag_runs(p, heading=(level == 1), bold=(level == 2))
    if level == 1:
        shade_para(ppr, FILL_GRAY)
        if not centered:
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            clear_indent(ppr)
        return 'หัวบท'
    if level == 2:
        if not centered:
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            clear_indent(ppr)
            p.paragraph_format.first_line_indent = Cm(1.27)
        return 'หัวข้อย่อย'
    if centered:
        return 'คงเดิม'
    p.alignment = WD_ALIGN_PARAGRAPH.THAI_JUSTIFY  # = w:jc thaiDistribute
    if not is_list(p) and p.text.strip():
        clear_indent(ppr)
        p.paragraph_format.first_line_indent = Cm(1.27)  # = 720 twips
    return 'เนื้อความ'


def add_field(p, instr, placeholder):
    def add(el):
        r = p.add_run()
        set_rpr(r._r.get_or_add_rPr(), thai=False)
        r._r.append(el)
    fc = OxmlElement('w:fldChar')
    fc.set(qn('w:fldCharType'), 'begin')
    add(fc)
    it = OxmlElement('w:instrText')
    it.set(qn('xml:space'), 'preserve')
    it.text = instr
    add(it)
    fc = OxmlElement('w:fldChar')
    fc.set(qn('w:fldCharType'), 'separate')
    add(fc)
    t = OxmlElement('w:t')
    t.set(qn('xml:space'), 'preserve')
    t.text = placeholder
    add(t)
    fc = OxmlElement('w:fldChar')
    fc.set(qn('w:fldCharType'), 'end')
    add(fc)


def build_header(section, first_page):
    section.different_first_page_header_footer = not first_page
    hdr = section.header
    hdr.is_linked_to_previous = False
    p = hdr.paragraphs[0]
    for el in list(p._p):
        if el.tag != qn('w:pPr'):
            p._p.remove(el)
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    bottom_border(p._p.get_or_add_pPr(), LINE_GRAY)
    add_field(p, ' DATE ', 'วันที่')
    r = p.add_run(' Page | ')
    set_rpr(r._r.get_or_add_rPr(), thai=False)
    add_field(p, ' PAGE ', '1')


def style_table(t):
    tblPr = t._tbl.tblPr
    old = tblPr.find(qn('w:tblBorders'))
    if old is not None:
        tblPr.remove(old)
    borders = OxmlElement('w:tblBorders')
    for side in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        e = OxmlElement('w:' + side)
        e.set(qn('w:val'), 'single')
        e.set(qn('w:sz'), '4')
        e.set(qn('w:space'), '0')
        e.set(qn('w:color'), LINE_GRAY)
        borders.append(e)
    insert_before(tblPr, borders, ['w:shd', 'w:tblLayout', 'w:tblCellMar', 'w:tblLook',
                                   'w:tblCaption', 'w:tblDescription'])
    for ri, row in enumerate(t.rows):
        header = ri == 0  # ถือว่าแถวแรกเป็นแถวหัว
        for cell in row.cells:
            tcPr = cell._tc.get_or_add_tcPr()
            if header:
                old = tcPr.find(qn('w:shd'))
                if old is not None:
                    tcPr.remove(old)
                shd = OxmlElement('w:shd')
                shd.set(qn('w:val'), 'clear')
                shd.set(qn('w:color'), 'auto')
                shd.set(qn('w:fill'), NAVY)
                insert_before(tcPr, shd, ['w:noWrap', 'w:tcMar', 'w:textDirection', 'w:tcFitText',
                                          'w:vAlign', 'w:hideMark'])
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            for p in cell.paragraphs:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                p.paragraph_format.first_line_indent = Cm(0)
                p.paragraph_format.space_after = Pt(0)
                p.paragraph_format.line_spacing = 1.0
                tag_runs(p, bold=header, white=header)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('input')
    ap.add_argument('-o', '--output')
    ap.add_argument('--no-heading-guess', action='store_true',
                    help='นับเป็นหัวข้อเฉพาะย่อหน้าที่ใช้สไตล์ Heading/Title')
    ap.add_argument('--skip-first-page', action='store_true', help='ไม่แสดงเลขหน้าแรก')
    a = ap.parse_args()
    out = a.output or re.sub(r'\.docx$', '', a.input) + '_จัดหน้า.docx'
    doc = Document(a.input)

    # ค่าเริ่มต้นของเอกสารและสไตล์ทั้งหมด
    defaults = doc.styles.element.find(qn('w:docDefaults'))
    if defaults is not None:
        set_rpr(child(child(defaults, 'w:rPrDefault'), 'w:rPr'))
    for st in doc.styles.element.iter(qn('w:style')):
        if st.get(qn('w:type')) not in ('paragraph', 'character'):
            continue
        sid = (st.get(qn('w:styleId')) or '').lower()
        rpr = st.find(qn('w:rPr'))
        if rpr is None:
            rpr = OxmlElement('w:rPr')
            insert_before(st, rpr, ['w:tblPr', 'w:trPr', 'w:tcPr', 'w:tblStylePr'])
        is_chapter = sid in ('heading1', 'title')
        set_rpr(rpr, heading=is_chapter,
                bold=(not is_chapter and sid.startswith(('heading', 'title'))))

    stats = {}
    headings = []
    for p in doc.paragraphs:
        level = heading_level(p, not a.no_heading_guess)
        if level == 1:
            label = format_para(p, 1)
        else:
            label = format_para(p, level)
        stats[label] = stats.get(label, 0) + 1
        if level:
            headings.append('  ' * (level - 1) + p.text.strip()[:60])
    for t in doc.tables:
        style_table(t)
    for s in doc.sections:
        build_header(s, first_page=not a.skip_first_page)

    # ลบช่องว่างแบบไม่ตัดบรรทัด ซึ่งทำให้คำไทยติดกันเป็นก้อนและตัวอักษรห่าง
    for t in doc.element.body.iter(qn('w:t')):
        if t.text and '\u00a0' in t.text:
            t.text = t.text.replace('\u00a0', ' ')

    # ระยะบรรทัด Single ก่อน-หลังย่อหน้า 0 pt ทุกย่อหน้า รวมในตาราง
    def all_paras():
        yield from doc.paragraphs
        for t in doc.tables:
            for row in t.rows:
                for cell in row.cells:
                    yield from cell.paragraphs
    for p in all_paras():
        pf = p.paragraph_format
        pf.space_before = Pt(0)
        pf.space_after = Pt(0)
        pf.line_spacing = 1.0

    # ค่าระดับเอกสาร: ภาษาไทย ไม่ใช้ค่าตะวันออกไกล ไม่บอกว่าตรวจสะกดแล้ว ไม่เปิด Compatibility Mode
    st = doc.settings.element
    for tag in ('w:useFELayout', 'w:proofState'):
        for el in list(st.iter(qn(tag))):
            el.getparent().remove(el)
    tfl = st.find(qn('w:themeFontLang'))
    if tfl is None:
        tfl = OxmlElement('w:themeFontLang')
        st.append(tfl)
    tfl.attrib.pop(qn('w:eastAsia'), None)
    tfl.set(qn('w:val'), 'th-TH')
    tfl.set(qn('w:bidi'), 'th-TH')
    compat = st.find(qn('w:compat'))
    if compat is None:
        compat = OxmlElement('w:compat')
        st.append(compat)
    for cs in list(compat.findall(qn('w:compatSetting'))):
        if cs.get(qn('w:name')) == 'compatibilityMode':
            compat.remove(cs)
    cm = OxmlElement('w:compatSetting')
    cm.set(qn('w:name'), 'compatibilityMode')
    cm.set(qn('w:uri'), 'http://schemas.microsoft.com/office/word')
    cm.set(qn('w:val'), '15')
    compat.append(cm)
    doc.save(out)
    print(f'บันทึก: {out}')
    print(' | '.join(f'{k} {v}' for k, v in stats.items()))
    for h in headings:
        print('  หัวข้อ:', h)


if __name__ == '__main__':
    main()
