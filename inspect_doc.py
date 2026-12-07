import docx
import re
import os

doc = docx.Document('CAPSTONE_PROJECT_REPORT_CARDIO_DIGITAL_TWIN_NO_BIODATA.docx')
for i, p in enumerate(doc.paragraphs):
    if 'graphic' in p._p.xml:
        blips = re.findall(r'r:embed="([^"]+)"', p._p.xml)
        target = ""
        for b in blips:
            rel = doc.part.rels[b]
            target = rel.target_ref
        next_text = doc.paragraphs[i+1].text if i+1 < len(doc.paragraphs) else ''
        prev_text = doc.paragraphs[i-1].text if i > 0 else ''
        print(f"P{i} | Target: {target} | Next: {next_text[:70]} | Prev: {prev_text[:70]}")
