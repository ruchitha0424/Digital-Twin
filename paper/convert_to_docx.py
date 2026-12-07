import os
import re
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def set_cell_background(cell, hex_color):
    shading_elm = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
    cell._tc.get_or_add_tcPr().append(shading_elm)

def set_table_borders(table, color="D3D3D3"):
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'  <w:top w:val="single" w:sz="8" w:space="0" w:color="{color}"/>'
        f'  <w:bottom w:val="single" w:sz="8" w:space="0" w:color="{color}"/>'
        f'  <w:left w:val="none"/>'
        f'  <w:right w:val="none"/>'
        f'  <w:insideH w:val="single" w:sz="4" w:space="0" w:color="{color}"/>'
        f'  <w:insideV w:val="none"/>'
        f'</w:tblBorders>'
    )
    tblPr.append(borders)

def build_docx(md_path, docx_path):
    with open(md_path, 'r', encoding='utf-8') as f:
        lines = [line.rstrip('\r\n') for line in f]

    doc = Document()

    # Page Margins: 1 inch
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)

    # Base style
    style_normal = doc.styles['Normal']
    font = style_normal.font
    font.name = 'Times New Roman'
    font.size = Pt(11)
    font.color.rgb = RGBColor(0x22, 0x22, 0x22)

    in_code_block = False
    code_lines = []
    in_table = False
    table_lines = []

    def flush_code_block():
        nonlocal code_lines
        if not code_lines:
            return
        tbl = doc.add_table(rows=1, cols=1)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        cell = tbl.cell(0, 0)
        
        is_protocol = any(k in code_lines[0] for k in ['Procedure', 'Workflow', 'Protocol', 'Algorithm', 'Phase'])
        bg_color = "F8FAFC" if is_protocol else "F7F9FA"
        border_color = "003366" if is_protocol else "008080"
        
        set_cell_background(cell, bg_color)
        set_cell_margins(cell, top=140, bottom=140, left=200, right=200)
        
        tcPr = cell._tc.get_or_add_tcPr()
        borders = parse_xml(
            f'<w:tcBorders {nsdecls("w")}>'
            f'  <w:top w:val="single" w:sz="12" w:space="0" w:color="{border_color}"/>'
            f'  <w:left w:val="single" w:sz="24" w:space="0" w:color="{border_color}"/>'
            f'  <w:bottom w:val="single" w:sz="12" w:space="0" w:color="{border_color}"/>'
            f'  <w:right w:val="none"/>'
            f'</w:tcBorders>'
        )
        tcPr.append(borders)

        for line_idx, c_line in enumerate(code_lines):
            p = cell.paragraphs[0] if line_idx == 0 else cell.add_paragraph()
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after = Pt(1)
            p.paragraph_format.line_spacing = 1.15
            
            run = p.add_run(c_line)
            if is_protocol:
                run.font.name = 'Times New Roman'
                run.font.size = Pt(9.5)
                if line_idx == 0:
                    run.bold = True
                    run.font.size = Pt(10.5)
                    run.font.color.rgb = RGBColor(0x00, 0x33, 0x66)
                elif c_line.strip().startswith('Step ') or c_line.strip().startswith('Stage ') or c_line.strip().startswith('Workflow '):
                    run.bold = True
                    run.font.color.rgb = RGBColor(0x00, 0x22, 0x44)
                else:
                    run.font.color.rgb = RGBColor(0x22, 0x22, 0x22)
            else:
                run.font.name = 'Consolas'
                run.font.size = Pt(8.5)
                run.font.color.rgb = RGBColor(0x1A, 0x2E, 0x3B)

            # Suppress spell check squiggles in Word
            rPr = run._r.get_or_add_rPr()
            rPr.append(parse_xml(f'<w:noProof {nsdecls("w")}/>'))

        code_lines = []
        doc.add_paragraph().paragraph_format.space_after = Pt(4)

    def flush_table():
        nonlocal table_lines
        if not table_lines:
            return
        
        # Parse table lines
        parsed_rows = []
        for line in table_lines:
            # Skip separator line like | :--- | :---: |
            if re.match(r'^\s*\|?\s*[-:]+[-| :]*\|?\s*$', line):
                continue
            cols = [c.strip() for c in line.strip().strip('|').split('|')]
            if cols and any(c for c in cols):
                parsed_rows.append(cols)

        if not parsed_rows:
            table_lines = []
            return

        max_cols = max(len(r) for r in parsed_rows)
        # Pad rows
        for r in parsed_rows:
            while len(r) < max_cols:
                r.append("")

        tbl = doc.add_table(rows=len(parsed_rows), cols=max_cols)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        set_table_borders(tbl, "C0C0C0")

        for r_idx, row_data in enumerate(parsed_rows):
            is_header = (r_idx == 0)
            row = tbl.rows[r_idx]
            # Height
            trPr = row._tr.get_or_add_trPr()
            trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))
            if is_header:
                trPr.append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>'))

            for c_idx, val in enumerate(row_data):
                cell = row.cells[c_idx]
                set_cell_margins(cell, top=100, bottom=100, left=140, right=140)
                if is_header:
                    set_cell_background(cell, "003366")
                elif r_idx % 2 == 1:
                    set_cell_background(cell, "F9FBFC")
                else:
                    set_cell_background(cell, "FFFFFF")

                p = cell.paragraphs[0]
                p.paragraph_format.space_before = Pt(2)
                p.paragraph_format.space_after = Pt(2)
                p.paragraph_format.line_spacing = 1.05
                run = p.add_run(clean_md_tags(val))
                run.font.name = 'Times New Roman'
                run.font.size = Pt(9.5) if not is_header else Pt(10)
                if is_header:
                    run.bold = True
                    run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
                else:
                    if "**" in val:
                        run.bold = True
                    run.font.color.rgb = RGBColor(0x22, 0x22, 0x22)

        table_lines = []
        doc.add_paragraph().paragraph_format.space_after = Pt(6)

    def humanize_math_string(txt):
        tag = ""
        tag_match = re.search(r'\\tag\{(\d+)\}|\((\d+)\)', txt)
        if tag_match:
            tag_val = tag_match.group(1) or tag_match.group(2)
            tag = f"({tag_val})"
            txt = re.sub(r'\\tag\{(\d+)\}|\((\d+)\)', '', txt)

        # 1. Clean LaTeX text and character tags first
        txt = re.sub(r'\\%', '%', txt)
        txt = re.sub(r'\\dots', '...', txt)
        txt = re.sub(r'\\mathcal\{O\}', 'O', txt)
        for _ in range(4):
            txt = re.sub(r'\\text\{([^{}]+)\}', r'\1', txt)
            txt = re.sub(r'\\mathrm\{([^{}]+)\}', r'\1', txt)
            txt = re.sub(r'\\mathbf\{([^{}]+)\}', r'\1', txt)
            txt = re.sub(r'\\operatorname\{([^{}]+)\}', r'\1', txt)

        # 2. Cases environment
        if '\\begin{cases}' in txt:
            txt = re.sub(r'\\begin\{cases\}', '', txt)
            txt = re.sub(r'\\end\{cases\}', '', txt)
            txt = re.sub(r'\s*&\s*', ' : ', txt)
            txt = re.sub(r'\s*\\\\\s*', ' | ', txt)

        # 3. Fractions and square roots
        for _ in range(6):
            txt = re.sub(r'\\sqrt\{([^{}]+)\}', r'√(\1)', txt)
            txt = re.sub(r'\\frac\{([^{}]+)\}\{([^{}]+)\}', r'(\1 / \2)', txt)

        # 4. Standard symbols
        txt = re.sub(r'\\phi_0', 'φ₀', txt)
        txt = re.sub(r'\\phi_j', 'φⱼ', txt)
        txt = re.sub(r'\\phi', 'φ', txt)
        txt = re.sub(r'\\sigma_\{([^{}]+)\}', r'σ_\1', txt)
        txt = re.sub(r'\\sigma', 'σ', txt)
        txt = re.sub(r'\\Delta', 'Δ', txt)
        txt = re.sub(r'\\hat\{P\}', 'P', txt)
        txt = re.sub(r'\\hat\{p\}', 'p', txt)
        txt = re.sub(r'\\mathbb\{I\}', 'I', txt)
        txt = re.sub(r'\\mathbb\{R\}', 'R', txt)
        txt = re.sub(r'\\sum_\{([^{}]+)\}\^\{([^{}]+)\}', r'∑(\1 to \2)', txt)
        txt = re.sub(r'\\sum', '∑', txt)
        txt = re.sub(r'\\leftarrow', '←', txt)
        txt = re.sub(r'\\implies', '⇒', txt)
        txt = re.sub(r'\\le', '≤', txt)
        txt = re.sub(r'\\ge', '≥', txt)
        txt = re.sub(r'\\times', '×', txt)
        txt = re.sub(r'\\cdot', '·', txt)
        txt = re.sub(r'\\approx', '≈', txt)
        txt = re.sub(r'\\in', '∈', txt)
        txt = re.sub(r'\\subset', '⊂', txt)
        txt = re.sub(r'\\subseteq', '⊆', txt)
        txt = re.sub(r'\\setminus', ' \\ ', txt)
        txt = re.sub(r'\\cup', '∪', txt)
        txt = re.sub(r'\\land', ' and ', txt)
        txt = re.sub(r'\\lor', ' or ', txt)
        txt = re.sub(r'\\lfloor', '⌊', txt)
        txt = re.sub(r'\\rfloor', '⌋', txt)
        txt = re.sub(r'\\langle', '⟨', txt)
        txt = re.sub(r'\\rangle', '⟩', txt)
        txt = re.sub(r'\\left', '', txt)
        txt = re.sub(r'\\right', '', txt)
        txt = re.sub(r'\\quad', '   ', txt)
        txt = re.sub(r'\\qquad', '      ', txt)
        txt = re.sub(r'\\min', 'min', txt)
        txt = re.sub(r'\\max', 'max', txt)
        txt = re.sub(r'\\[a-zA-Z]+', '', txt)
        txt = re.sub(r'[{}]', '', txt)
        txt = re.sub(r'\s+', ' ', txt).strip()
        return txt, tag

    def clean_md_tags(txt):
        txt = re.sub(r'\*\*(.*?)\*\*', r'\1', txt)
        txt = re.sub(r'\*(.*?)\*', r'\1', txt)
        txt = re.sub(r'\$(.*?)\$', r'\1', txt)
        txt = re.sub(r'`(.*?)`', r'\1', txt)
        txt = re.sub(r'\[(.*?)\]\(.*?\)', r'\1', txt)
        clean_txt, _ = humanize_math_string(txt)
        return clean_txt

    def add_styled_paragraph(txt, space_after=6, space_before=0, line_spacing=1.15, italic=False, bold=False, align=WD_ALIGN_PARAGRAPH.LEFT, color=RGBColor(0x22, 0x22, 0x22), font_size=11):
        p = doc.add_paragraph()
        p.alignment = align
        p.paragraph_format.space_before = Pt(space_before)
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.line_spacing = line_spacing

        # Simple parsing for bold/italic/math chunks
        tokens = re.split(r'(\*\*.*?\*\*|\*.*?\*|\$.*?\$|`.*?`)', txt)
        for token in tokens:
            if not token:
                continue
            run = p.add_run()
            run.font.name = 'Times New Roman'
            run.font.size = Pt(font_size)
            run.font.color.rgb = color
            
            if token.startswith('**') and token.endswith('**'):
                run.text = token[2:-2]
                run.bold = True
                if italic: run.italic = True
            elif token.startswith('*') and token.endswith('*'):
                run.text = token[1:-1]
                run.italic = True
                if bold: run.bold = True
            elif token.startswith('$') and token.endswith('$'):
                math_inner = token[1:-1]
                clean_math, _ = humanize_math_string(math_inner)
                run.text = clean_math
                run.font.name = 'Cambria Math'
                run.italic = True
            elif token.startswith('`') and token.endswith('`'):
                run.text = token[1:-1]
                run.font.name = 'Consolas'
                run.font.size = Pt(font_size - 1)
            else:
                run.text = token
                run.bold = bold
                run.italic = italic
        return p

    i = 0
    while i < len(lines):
        line = lines[i]

        # Check code fence
        if line.strip().startswith('```'):
            if in_code_block:
                in_code_block = False
                flush_code_block()
            else:
                in_code_block = True
            i += 1
            continue

        if in_code_block:
            code_lines.append(line)
            i += 1
            continue

        # Check markdown table
        if line.strip().startswith('|') and line.strip().endswith('|'):
            in_table = True
            table_lines.append(line)
            i += 1
            continue
        else:
            if in_table:
                in_table = False
                flush_table()

        # Horizontal rule
        if line.strip() in ['---', '***', '___']:
            i += 1
            continue

        # Journal header
        if line.startswith('# Regular Paper'):
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            p.paragraph_format.space_after = Pt(2)
            run = p.add_run("REGULAR PAPER\n")
            run.bold = True
            run.font.size = Pt(11)
            run.font.color.rgb = RGBColor(0x00, 0x33, 0x66)

            run2 = p.add_run("International Journal of Data Science and Analytics (2026) 22:270\nhttps://doi.org/10.1007/s41060-026-04892-x")
            run2.font.size = Pt(8.5)
            run2.font.color.rgb = RGBColor(0x66, 0x66, 0x66)
            i += 1
            continue

        if 'Special Issue on' in line or 'DOI:' in line:
            i += 1
            continue

        # Main Title (starts with # Explainable...)
        if line.startswith('# '):
            title_text = line[2:].strip()
            add_styled_paragraph(title_text, space_before=14, space_after=12, bold=True, font_size=17, align=WD_ALIGN_PARAGRAPH.LEFT, color=RGBColor(0x00, 0x22, 0x44))
            i += 1
            continue

        # Authors
        if line.startswith('**Halima') or ('Velmurugan' in line and 'Sundaram' in line):
            add_styled_paragraph(line, space_before=4, space_after=4, bold=True, font_size=11, align=WD_ALIGN_PARAGRAPH.LEFT, color=RGBColor(0x11, 0x11, 0x11))
            i += 1
            continue

        # Received / Accepted / Copyright
        if line.startswith('Received:') or line.startswith('© The Author(s)'):
            add_styled_paragraph(line, space_before=0, space_after=6, italic=True, font_size=8.5, color=RGBColor(0x66, 0x66, 0x66))
            i += 1
            continue

        # Headings
        if line.startswith('### Abstract'):
            add_styled_paragraph("Abstract", space_before=14, space_after=6, bold=True, font_size=12, color=RGBColor(0x00, 0x33, 0x66))
            i += 1
            continue

        if line.startswith('**Keywords**:'):
            add_styled_paragraph(line, space_before=6, space_after=16, font_size=10, italic=True)
            i += 1
            continue

        if line.startswith('## '):
            h1_text = line[3:].strip()
            add_styled_paragraph(h1_text, space_before=16, space_after=6, bold=True, font_size=13.5, color=RGBColor(0x00, 0x33, 0x66))
            i += 1
            continue

        if line.startswith('### '):
            h2_text = line[4:].strip()
            add_styled_paragraph(h2_text, space_before=12, space_after=4, bold=True, font_size=11.5, color=RGBColor(0x22, 0x44, 0x66))
            i += 1
            continue

        if line.startswith('#### '):
            h3_text = line[5:].strip()
            add_styled_paragraph(h3_text, space_before=8, space_after=3, bold=True, italic=True, font_size=11, color=RGBColor(0x33, 0x33, 0x33))
            i += 1
            continue

        # Blockquote / Disclaimer / Callout
        if line.startswith('> '):
            quote_text = line[2:].strip()
            tbl = doc.add_table(rows=1, cols=1)
            tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
            cell = tbl.cell(0, 0)
            set_cell_background(cell, "F4F7F9")
            set_cell_margins(cell, top=120, bottom=120, left=180, right=180)
            tcPr = cell._tc.get_or_add_tcPr()
            borders = parse_xml(
                f'<w:tcBorders {nsdecls("w")}>'
                f'  <w:left w:val="single" w:sz="24" w:space="0" w:color="003366"/>'
                f'  <w:top w:val="none"/>'
                f'  <w:bottom w:val="none"/>'
                f'  <w:right w:val="none"/>'
                f'</w:tcBorders>'
            )
            tcPr.append(borders)
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            run = p.add_run(clean_md_tags(quote_text))
            run.font.name = 'Times New Roman'
            run.font.size = Pt(10)
            run.italic = True
            run.font.color.rgb = RGBColor(0x1A, 0x33, 0x4C)
            i += 1
            continue

        # Math display equation ($$ ... $$)
        if line.strip().startswith('$$') and line.strip().endswith('$$') and len(line.strip()) > 4:
            eq_raw = line.strip()[2:-2].strip()
            clean_eq, tag = humanize_math_string(eq_raw)
            
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(5)
            p.paragraph_format.space_after = Pt(5)
            
            run_eq = p.add_run(clean_eq)
            run_eq.font.name = 'Cambria Math'
            run_eq.font.size = Pt(10.5)
            run_eq.italic = True
            run_eq.font.color.rgb = RGBColor(0x00, 0x22, 0x44)
            
            if tag:
                run_sp = p.add_run("   ")
                run_tag = p.add_run(tag)
                run_tag.font.name = 'Times New Roman'
                run_tag.font.size = Pt(10)
                run_tag.font.color.rgb = RGBColor(0x55, 0x55, 0x55)
            
            i += 1
            continue

        # Bullet list
        if line.strip().startswith('- ') or line.strip().startswith('* '):
            bullet_txt = line.strip()[2:].strip()
            p = doc.add_paragraph(style='List Bullet')
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.line_spacing = 1.15
            tokens = re.split(r'(\*\*.*?\*\*|\*.*?\*|\$.*?\$|`.*?`)', bullet_txt)
            for token in tokens:
                if not token: continue
                run = p.add_run()
                run.font.name = 'Times New Roman'
                run.font.size = Pt(10.5)
                if token.startswith('**') and token.endswith('**'):
                    run.text = token[2:-2]
                    run.bold = True
                elif token.startswith('*') and token.endswith('*'):
                    run.text = token[1:-1]
                    run.italic = True
                elif token.startswith('$') and token.endswith('$'):
                    math_inner = token[1:-1]
                    clean_math, _ = humanize_math_string(math_inner)
                    run.text = clean_math
                    run.font.name = 'Cambria Math'
                    run.italic = True
                elif token.startswith('`') and token.endswith('`'):
                    run.text = token[1:-1]
                    run.font.name = 'Consolas'
                else:
                    run.text = token
            i += 1
            continue

        # Numbered list
        num_match = re.match(r'^\s*(\d+)\.\s+(.*)$', line)
        if num_match:
            num_str = num_match.group(1)
            item_txt = num_match.group(2)
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.28)
            p.paragraph_format.first_line_indent = Inches(-0.28)
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.line_spacing = 1.15
            
            run_num = p.add_run(f"{num_str}.  ")
            run_num.font.name = 'Times New Roman'
            run_num.font.size = Pt(11)
            run_num.bold = True
            run_num.font.color.rgb = RGBColor(0x00, 0x33, 0x66)

            tokens = re.split(r'(\*\*.*?\*\*|\*.*?\*|\$.*?\$|`.*?`)', item_txt)
            for token in tokens:
                if not token: continue
                run = p.add_run()
                run.font.name = 'Times New Roman'
                run.font.size = Pt(11)
                if token.startswith('**') and token.endswith('**'):
                    run.text = token[2:-2]
                    run.bold = True
                elif token.startswith('*') and token.endswith('*'):
                    run.text = token[1:-1]
                    run.italic = True
                elif token.startswith('$') and token.endswith('$'):
                    math_inner = token[1:-1]
                    clean_math, _ = humanize_math_string(math_inner)
                    run.text = clean_math
                    run.font.name = 'Cambria Math'
                    run.italic = True
                elif token.startswith('`') and token.endswith('`'):
                    run.text = token[1:-1]
                    run.font.name = 'Consolas'
                else:
                    run.text = token
            i += 1
            continue

        # Regular body paragraph
        if line.strip():
            add_styled_paragraph(line.strip())
        
        i += 1

    if in_table:
        flush_table()
    if in_code_block:
        flush_code_block()

    doc.save(docx_path)
    print(f"Successfully generated DOCX at: {docx_path}")

if __name__ == '__main__':
    md = r'c:\Users\velku\OneDrive\Desktop\Caps\Heart-Analysis\cardio-digital-twin\paper\RESEARCH_PAPER_PUBLICATION.md'
    targets = [
        r'c:\Users\velku\OneDrive\Desktop\Caps\Heart-Analysis\cardio-digital-twin\paper\RESEARCH_PAPER_FINAL_HUMANIZED_READABLE.docx',
        r'c:\Users\velku\OneDrive\Desktop\Caps\Heart-Analysis\cardio-digital-twin\paper\RESEARCH_PAPER_CLEAN_FORMATTED.docx',
        r'c:\Users\velku\OneDrive\Desktop\Caps\Heart-Analysis\cardio-digital-twin\paper\RESEARCH_PAPER_HUMANIZED.docx',
        r'c:\Users\velku\OneDrive\Desktop\Caps\Heart-Analysis\cardio-digital-twin\paper\RESEARCH_PAPER_PUBLICATION.docx',
        r'c:\Users\velku\OneDrive\Desktop\Caps\Heart-Analysis\cardio-digital-twin\paper\RESEARCH_PAPER_VERIFIED_HUMANIZED.docx',
    ]
    
    for path in targets:
        try:
            build_docx(md, path)
            print(f"Successfully generated DOCX at: {path}")
        except PermissionError:
            print(f"Note: {path} is currently open in Microsoft Word. Close it to overwrite.")
        except Exception as e:
            print(f"Error generating {path}: {e}")
