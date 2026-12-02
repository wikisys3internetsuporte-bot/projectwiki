#!/usr/bin/env python3
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.pagesizes import A4
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.units import mm
import textwrap

INPUT_MD = 'docs/governanca/projeto-documentacao-tecnica.md'
OUTPUT_PDF = 'Documentacao-Tecnica-Projeto-Wiki-SYS3.pdf'


def md_to_flowables(md_text):
    styles = getSampleStyleSheet()
    h1 = ParagraphStyle('Heading1', parent=styles['Heading1'], fontSize=16, leading=20, spaceAfter=6)
    h2 = ParagraphStyle('Heading2', parent=styles['Heading2'], fontSize=13, leading=16, spaceAfter=4)
    normal = ParagraphStyle('Normal', parent=styles['BodyText'], fontSize=10, leading=14)
    pre = ParagraphStyle('Pre', parent=styles['Code'], fontName='Courier', fontSize=9, leading=12)

    lines = md_text.splitlines()
    flowables = []
    buffer = []
    def flush_buffer(style):
        nonlocal buffer
        if not buffer:
            return
        text = '\n'.join(buffer).strip()
        # simple replacement of markdown bold/italic
        text = text.replace('**', '<b>').replace('__','<b>')
        # revert naive replacements: replace pairs
        text = text.replace('<b>', '</b>', 1) if text.count('<b>')%2==1 else text
        p = Paragraph(text.replace('\n','<br/>'), style)
        flowables.append(p)
        flowables.append(Spacer(1,6))
        buffer = []

    for ln in lines:
        ln_strip = ln.strip()
        if ln_strip.startswith('# '):
            flush_buffer(normal)
            flowables.append(Paragraph(ln_strip[2:].strip(), h1))
            flowables.append(Spacer(1,6))
        elif ln_strip.startswith('## '):
            flush_buffer(normal)
            flowables.append(Paragraph(ln_strip[3:].strip(), h2))
            flowables.append(Spacer(1,4))
        elif ln_strip.startswith('```'):
            flush_buffer(normal)
            # start or end code block: treat following lines until closing as pre
            # toggle pre mode
            if buffer and buffer[0].startswith('<pre>'):
                # end
                buffer = [b for b in buffer if not b.startswith('<pre>')]
            else:
                buffer.append('<pre>')
        elif ln_strip.startswith('- ') or ln_strip.startswith('* '):
            flush_buffer(normal)
            item = '\u2022 ' + ln_strip[2:].strip()
            flowables.append(Paragraph(item, normal))
        elif ln_strip == '':
            flush_buffer(normal)
        else:
            buffer.append(ln)
    flush_buffer(normal)
    return flowables


def generate():
    with open(INPUT_MD, 'r', encoding='utf-8') as f:
        md_text = f.read()
    doc = SimpleDocTemplate(OUTPUT_PDF, pagesize=A4,
                            rightMargin=20*mm, leftMargin=20*mm,
                            topMargin=20*mm, bottomMargin=20*mm)
    flowables = md_to_flowables(md_text)
    doc.build(flowables)
    print('PDF generated:', OUTPUT_PDF)


if __name__ == '__main__':
    generate()
