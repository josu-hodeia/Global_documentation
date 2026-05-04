import re
import os
import sys
import argparse
from pathlib import Path
from datetime import datetime
import docx
from docx import Document
from docx.shared import Pt, RGBColor, Inches, Mm
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.enum.table import WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, ns
from docx.enum.section import WD_SECTION

# --- CONFIGURATION MODEL ---

SHAREPOINT_LINKS = {
    "Handover_Details_Bridgestone.md": "https://salesbridge.sharepoint.com/Handover_Placeholder",
    "Estrategia_Gestion_DevOps.md": "https://salesbridge.sharepoint.com/DevOps_Placeholder",
    "Training_Reporte_Horas.md": "https://salesbridge.sharepoint.com/Training_Placeholder",
    "./Handover_Details_Bridgestone.md": "https://salesbridge.sharepoint.com/Handover_Placeholder",
    "./Estrategia_Gestion_DevOps.md": "https://salesbridge.sharepoint.com/DevOps_Placeholder",
    "./Training_Reporte_Horas.md": "https://salesbridge.sharepoint.com/Training_Placeholder"
}

class GovernanceConfig:
    def __init__(self):
        self.title = "Project Analysis"
        self.author = "David Betancourth"
        self.status = "Draft"
        self.version = "V1.0"
        self.brand_color = RGBColor(0xE3, 0x06, 0x13) # Default Sovereign Red
        self.header_ref = "Análisis Técnico"
        self.footer_title = "Documentación de Proyecto"

    def parse_md(self, lines):
        for line in lines:
            rl = line.strip()
            if rl.startswith('# '):
                self.title = rl.lstrip('#').strip()
                self.footer_title = self.title
            
            # Simple metadata parser: [KEY]: VALUE
            m = re.match(r'^\[(Header Ref|Version|Author|Status)\]:\s*(.*)', rl, re.I)
            if m:
                key = m.group(1).lower()
                val = m.group(2).strip()
                if key == "header ref": self.header_ref = val
                elif key == "version": self.version = val
                elif key == "author": self.author = val
                elif key == "status": self.status = val

# --- CORE UTILITIES ---

def set_cell_background(cell, fill):
    shm = OxmlElement('w:shd'); shm.set(ns.qn('w:fill'), fill)
    cell._tc.get_or_add_tcPr().append(shm)

def set_paragraph_border(paragraph, **kwargs):
    pPr = paragraph._p.get_or_add_pPr()
    pBdr = OxmlElement('w:pBdr')
    for side in ['top', 'left', 'bottom', 'right']:
        if side in kwargs:
            opt = kwargs[side]
            edge = OxmlElement(f'w:{side}')
            edge.set(ns.qn('w:val'), opt.get('val', 'single'))
            edge.set(ns.qn('w:sz'), str(opt.get('sz', 4)))
            edge.set(ns.qn('w:space'), str(opt.get('space', 0)))
            edge.set(ns.qn('w:color'), opt.get('color', 'auto'))
            pBdr.append(edge)
    pPr.append(pBdr)

def create_header(paragraph, config):
    # Clear existing runs to prevent duplication in inherited headers
    for run in paragraph.runs:
        run._element.getparent().remove(run._element)
        
    set_paragraph_border(paragraph, bottom={'color': 'CBD5E1', 'space': 4})
    c = RGBColor(0x94, 0xA3, 0xB8)
    r_l = paragraph.add_run(config.header_ref); r_l.font.name = 'Outfit'; r_l.font.size = Pt(7); r_l.font.color.rgb = c
    paragraph.paragraph_format.tab_stops.add_tab_stop(Inches(6.85), WD_TAB_ALIGNMENT.RIGHT)
    paragraph.add_run("\t")
    r_r = paragraph.add_run(f"REF: {config.version}"); r_r.font.name = 'Outfit'; r_r.font.size = Pt(7); r_r.font.bold = True; r_r.font.color.rgb = c

def create_footer(paragraph, config):
    # Clear existing runs
    for run in paragraph.runs:
        run._element.getparent().remove(run._element)
        
    set_paragraph_border(paragraph, top={'color': 'CBD5E1', 'space': 4})
    c = RGBColor(0x47, 0x55, 0x69)
    r = paragraph.add_run(f"{config.footer_title} | "); r.font.name = 'Outfit'; r.font.size = Pt(8); r.font.color.rgb = c
    paragraph.paragraph_format.tab_stops.add_tab_stop(Inches(6.85), WD_TAB_ALIGNMENT.RIGHT)
    paragraph.add_run("\t")
    r_p = paragraph.add_run("PÁGINA "); r_p.font.name = 'Outfit'; r_p.font.size = Pt(8); r_p.font.color.rgb = c
    for f in ['begin', 'separate', 'end']:
        el = OxmlElement('w:fldChar'); el.set(ns.qn('w:fldCharType'), f)
        if f == 'separate':
            it = OxmlElement('w:instrText'); it.set(ns.qn('xml:space'), 'preserve'); it.text = " PAGE "
            r_p._r.append(it)
        r_p._r.append(el)
    s = paragraph.add_run(" DE "); s.font.name = 'Outfit'; s.font.size = Pt(8); s.font.color.rgb = c
    r_t = paragraph.add_run(); r_t.font.name = 'Outfit'; r_t.font.size = Pt(8); r_t.font.color.rgb = c
    for f in ['begin', 'separate', 'end']:
        el = OxmlElement('w:fldChar'); el.set(ns.qn('w:fldCharType'), f)
        if f == 'separate':
            it = OxmlElement('w:instrText'); it.set(ns.qn('xml:space'), 'preserve'); it.text = " PAGEREF REF_EndOfDoc \\h "
            r_t._r.append(it)
        r_t._r.append(el)

def add_pageref(paragraph, target_id):
    run = paragraph.add_run()
    f1 = OxmlElement('w:fldChar'); f1.set(ns.qn('w:fldCharType'), 'begin'); run._r.append(f1)
    it = OxmlElement('w:instrText'); it.set(ns.qn('xml:space'), 'preserve'); it.text = f' PAGEREF {target_id} \\h '; run._r.append(it)
    f2 = OxmlElement('w:fldChar'); f2.set(ns.qn('w:fldCharType'), 'separate'); run._r.append(f2)
    t = OxmlElement('w:t'); t.text = "?"; run._r.append(t)
    f3 = OxmlElement('w:fldChar'); f3.set(ns.qn('w:fldCharType'), 'end'); run._r.append(f3)

def add_hyperlink(paragraph, text, url):
    part = paragraph.part
    r_id = part.relate_to(url, docx.opc.constants.RELATIONSHIP_TYPE.HYPERLINK, is_external=True)
    hyperlink = OxmlElement('w:hyperlink')
    hyperlink.set(ns.qn('r:id'), r_id)
    new_run = OxmlElement('w:r')
    rPr = OxmlElement('w:rPr')
    color = OxmlElement('w:color')
    color.set(ns.qn('w:val'), '0563C1') # Blue
    u = OxmlElement('w:u')
    u.set(ns.qn('w:val'), 'single')
    rPr.append(color)
    rPr.append(u)
    new_run.append(rPr)
    t = OxmlElement('w:t')
    t.text = text
    new_run.append(t)
    hyperlink.append(new_run)
    paragraph._p.append(hyperlink)

def add_bookmark(paragraph, name):
    bs = OxmlElement('w:bookmarkStart'); bs.set(ns.qn('w:id'), '0'); bs.set(ns.qn('w:name'), name)
    be = OxmlElement('w:bookmarkEnd'); be.set(ns.qn('w:id'), '0')
    paragraph._p.insert(0, bs); paragraph._p.append(be)

def get_id(text):
    clean = "".join(filter(str.isalnum, text))
    return f"REF_{clean}" if clean else "REF_AUTO"

def process_text(paragraph, text, base_path, is_cell=False, config=None):
    if is_cell:
        paragraph.paragraph_format.space_before = Pt(0); paragraph.paragraph_format.space_after = Pt(0)
    
    # Image Ingestion (MD & img-container & HTML img)
    img_m = re.search(r'!\[(.*?)\]\((.*?)\)', text)
    html_img_m = re.search(r'<img\s+[^>]*src="([^"]+)"', text)
    
    src = None; cap = None
    if html_img_m:
        src = html_img_m.group(1); cap = ""
        text = re.sub(r'<img\s+[^>]*>', '', text)
    elif img_m:
        src = img_m.group(2); cap = img_m.group(1)
        text = re.sub(r'!\[.*?\]\(.*?\)', '', text)
        
    if src:
        p = base_path / src
        if p.exists():
            paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
            if not is_cell: paragraph.paragraph_format.keep_with_next = True
            paragraph.add_run().add_picture(str(p), width=Inches(2.2 if is_cell else 4.8))
            if cap and not is_cell:
                ncp = paragraph._parent.add_paragraph()
                ncp.alignment = WD_ALIGN_PARAGRAPH.CENTER
                ncp.paragraph_format.space_after = Pt(18); ncp.paragraph_format.keep_with_previous = True
                r = ncp.add_run(cap); r.font.size = Pt(8); r.font.italic = True; r.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)

    # MD Inline Styles & Links
    parts = re.split(r'(\[.*?\]\(.*?\)|\*\*.*?\*\*|\*.*?\*|`.*?`)', text)
    for part in parts:
        if part.startswith('**'): paragraph.add_run(part[2:-2]).bold = True
        elif part.startswith('*'): paragraph.add_run(part[1:-1]).italic = True
        elif part.startswith('`'): r = paragraph.add_run(part[1:-1]); r.font.name = 'Courier New'
        elif part.startswith('[') and '](' in part and part.endswith(')'):
            m = re.match(r'\[(.*?)\]\((.*?)\)', part)
            if m:
                txt = m.group(1); url = m.group(2)
                if url in SHAREPOINT_LINKS: url = SHAREPOINT_LINKS[url]
                add_hyperlink(paragraph, txt, url)
        else:
            # Clean residual HTML tags like <div...>, </div>, <br>
            cleaned_part = re.sub(r'<div[^>]*>|</div>|<br\s*/?>', '', part)
            if cleaned_part: paragraph.add_run(cleaned_part)

# --- ALERTS ENGINE ---

def add_alert(doc, alert_type, content, base_path, config):
    # Mapping: Type -> (Icon, Color)
    alerts = {
        'TIP': ('\U0001F4A1', RGBColor(0x10, 0xB9, 0x81)),
        'IMPORTANT': ('\u26A0', config.brand_color),
        'CAUTION': ('\U0001F6D1', RGBColor(0xDC, 0x26, 0x26)),
        'WARNING': ('\u25C6', RGBColor(0xF5, 0x9E, 0x0B))
    }
    icon, color = alerts.get(alert_type.upper(), ('\U00002139', config.brand_color))
    
    p = doc.add_paragraph()
    hex_color = "%02X%02X%02X" % color
    set_paragraph_border(p, left={'color': hex_color, 'sz': 24}) # 3pt-ish
    # Background shading
    shd = OxmlElement('w:shd'); shd.set(ns.qn('w:fill'), 'F8FAFC'); p._p.get_or_add_pPr().append(shd)
    
    p.paragraph_format.left_indent = Mm(5); p.paragraph_format.space_before = Pt(12); p.paragraph_format.space_after = Pt(12)
    
    r_icon = p.add_run(f"{icon} "); r_icon.font.name = 'Segoe UI Symbol'; r_icon.font.size = Pt(12); r_icon.font.color.rgb = color
    r_type = p.add_run(f"{alert_type.upper()}: "); r_type.font.bold = True; r_type.font.color.rgb = color
    
    process_text(p, content, base_path, config=config)

# --- MAIN ENGINE ---

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("source", help="Path to the MD file")
    args = parser.parse_args()
    
    md_p = Path(args.source)
    if not md_p.exists(): return
    
    content = md_p.read_text(encoding="utf-8")
    lines = content.split('\n')
    
    config = GovernanceConfig()
    config.parse_md(lines)
    
    doc = Document()
    for s in doc.sections:
        s.top_margin = Mm(25); s.bottom_margin = Mm(25); s.left_margin = Mm(18); s.right_margin = Mm(18)

    # HEADS AUDIT
    heads = []
    for l in lines:
        m = re.match(r'^(#{2,3}) ', l.strip())
        if m: 
            t = l.strip().lstrip('#').strip()
            heads.append({'level': len(m.group(1))-1, 'text': t, 'id': get_id(t)})

    # COVER PAGE
    for _ in range(7): doc.add_paragraph()
    tp = doc.add_paragraph(); tp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    tr = tp.add_run(config.title); tr.font.name = 'Outfit'; tr.font.size = Pt(32); tr.font.bold = True; tr.font.color.rgb = config.brand_color
    sp = doc.add_paragraph(); sp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    sr = sp.add_run("Documentación de Proyecto"); sr.font.name = 'Inter'; sr.font.size = Pt(14); sr.font.color.rgb = RGBColor(0x94, 0xA1, 0xB0)
    
    for _ in range(8): doc.add_paragraph()
    meta = doc.add_table(rows=2, cols=3); meta.style = 'Table Grid'
    for c, l in enumerate(["AUTOR", "FECHA", "VERSIÓN"]):
        cell = meta.cell(0, c); set_cell_background(cell, 'F1F5F9')
        r = cell.paragraphs[0].add_run(l); r.font.size = Pt(7); r.font.bold = True; r.font.color.rgb = RGBColor(0x94, 0xA3, 0xB8)
    
    today_str = datetime.now().strftime("%Y-%m-%d")
    for c, v in enumerate([config.author, today_str, config.version]):
        cell = meta.cell(1, c); r = cell.paragraphs[0].add_run(v); r.font.size = Pt(10); r.font.bold = True
        if c == 1: r.font.color.rgb = config.brand_color

    # INDEX
    idx_s = doc.add_section(WD_SECTION.NEW_PAGE)
    idx_s.header.is_linked_to_previous = False
    idx_s.footer.is_linked_to_previous = False
    create_header(idx_s.header.paragraphs[0], config)
    h_idx = doc.add_heading("Índice", level=1); h_idx.runs[0].font.color.rgb = config.brand_color
    add_bookmark(h_idx, "REF_Index")
    for h in heads:
        if h['text'].lower() in ["index", "índice"]: continue
        p = doc.add_paragraph(); p.paragraph_format.left_indent = Mm(15 if h['level'] == 1 else 25)
        p.add_run(h['text']); p.paragraph_format.tab_stops.add_tab_stop(Inches(6.85), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)
        p.add_run('\t'); add_pageref(p, h['id'])

    # BODY
    i = 0
    while i < len(lines):
        l = lines[i]
        if not l.strip() or l.strip().startswith('---'): i += 1; continue
        
        # Skip Metadata lines
        if re.match(r'^\[(Header Ref|Version|Author|Status)\]:', l.strip(), re.I): i += 1; continue
        # ALERTS (v13 - Handles optional > prefix and multiline content)
        alert_m = re.match(r'^(?:>\s*)?\[!(TIP|IMPORTANT|CAUTION|WARNING|NOTE)\]', l.strip())
        if alert_m:
            tp = alert_m.group(1); content = ""
            first_line = re.sub(r'^(?:>\s*)?\[!.*?\]', '', l.strip()).strip()
            if first_line: content = first_line + " "
            i += 1
            while i < len(lines) and (lines[i].strip().startswith('>') or lines[i].strip() == ""):
                text_part = lines[i].strip().lstrip('>').strip()
                if text_part: content += text_part + " "
                elif content: break # End of alert block if empty line and not just starting
                i += 1
            add_alert(doc, tp, content.strip(), md_p.parent, config)
            continue

        # HEADERS
        h_m = re.match(r'^(#{1,4}) ', l.strip())
        if h_m:
            lv = len(h_m.group(1)); txt = l.strip().lstrip('#').strip()
            if txt.lower() in ["index", "índice"]: i += 1; continue
            if lv == 1:
                bs = doc.add_section(WD_SECTION.NEW_PAGE)
                bs.header.is_linked_to_previous = False
                bs.footer.is_linked_to_previous = False
                create_header(bs.header.paragraphs[0], config); create_footer(bs.footer.paragraphs[0], config)
                pgNumType = OxmlElement('w:pgNumType')
                pgNumType.set(ns.qn('w:start'), '1')
                bs._sectPr.append(pgNumType)
                h = doc.add_heading(txt, level=1); h.runs[0].font.color.rgb = config.brand_color; add_bookmark(h, get_id(txt))
            elif lv == 2:
                h = doc.add_heading(txt, level=1); h.runs[0].font.color.rgb = config.brand_color; add_bookmark(h, get_id(txt))
            else:
                doc.add_heading(txt, level=lv); add_bookmark(doc.paragraphs[-1], get_id(txt))
        
        # LISTS (Improved Nesting)
        elif l.strip().startswith(('- ', '* ')):
            indent = len(re.match(r'^(\s*)', l).group(1))
            level = (indent // 2) + 1  # 0->1, 2->2, 4->3, 6->4, 8->5
            style = 'List Bullet'
            if level == 2: style = 'List Bullet 2'
            elif level >= 3: style = 'List Bullet 3'
            
            p = doc.add_paragraph(style=style)
            if level > 3:
                p.paragraph_format.left_indent = Mm(7.5 * (level - 1)) # Extra nudge for deep nesting
            process_text(p, l.strip()[2:], md_p.parent, config=config)
        
        # TABLES
        elif l.strip().startswith('|'):
            rows = []
            while i < len(lines) and l.strip().startswith('|'):
                if '| ---' not in l:
                    r_data = [c.strip() for c in l.strip().split('|') if c.strip()]
                    if r_data: rows.append(r_data)
                i += 1; l = lines[i] if i < len(lines) else ""
            if rows:
                t = doc.add_table(rows=len(rows), cols=len(rows[0])); t.style = 'Table Grid'; t.alignment = WD_ALIGN_PARAGRAPH.CENTER
                for ridx, rowdata in enumerate(rows):
                    row = t.rows[ridx]; row.height = Pt(20)
                    for cidx, celltxt in enumerate(rowdata):
                        cell = t.cell(ridx, cidx); cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
                        process_text(cell.paragraphs[0], celltxt, md_p.parent, is_cell=True, config=config)
                        if ridx == 0: set_cell_background(cell, 'F1F5F9')
            continue
        
        else:
            process_text(doc.add_paragraph(), l, md_p.parent, config=config)
        i += 1

    if doc.paragraphs: add_bookmark(doc.paragraphs[-1], "REF_EndOfDoc")
    out = md_p.parent / f"CERTIFIED_{md_p.with_suffix('.docx').name}"
    doc.save(out)
    print(f"Sovereign Engine v13: Industrial output generated at {out}")

if __name__ == "__main__":
    main()
