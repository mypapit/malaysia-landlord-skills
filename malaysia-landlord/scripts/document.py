"""Render approved wording as editable DOCX and optionally PDF. See references/documents.md."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

from docx import Document
from docx.shared import Pt, Mm, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

INK = '1C3545'
TEAL = '205E61'


def element(tag, **attrs):
    node = OxmlElement('w:' + tag)
    for k, v in attrs.items():
        node.set(qn('w:' + k), str(v))
    return node


def style(run, size, color=INK, bold=False):
    run.font.size = Pt(size)
    run.font.color.rgb = RGBColor.from_string(color)
    run.bold = bold
    return run


def table(doc, labels, rows, widths):
    t = doc.add_table(rows=0, cols=len(labels))
    t.autofit = False
    for col, width in zip(t.columns, widths):
        col.width = Mm(width)
    for i, values in enumerate([labels]+rows):
        if len(values) != len(labels):
            raise ValueError('Wrong column count')
        row = t.add_row()
        props = row._tr.get_or_add_trPr()
        props.append(element('cantSplit'))
        if not i:
            props.append(element('tblHeader'))
        for j, (c, val) in enumerate(zip(row.cells, values)):
            c.width = Mm(widths[j])
            fill = INK if not i else ('EAF1F3' if i % 2 else 'F7F9FA')
            c._tc.get_or_add_tcPr().append(element('shd', fill=fill))
            p = c.paragraphs[0]
            p.paragraph_format.space_before = Pt(5)
            p.paragraph_format.space_after = Pt(5)
            style(p.add_run(val), 10, INK if i else 'FFFFFF', not i or j == 0)


def render(data, out):
    if data['lang'] not in ('en', 'ms') or data['type'] not in ('agreement', 'letter'):
        raise ValueError('Use en or ms and agreement or letter')
    def tr(en, ms):
        return en if data['lang'] == 'en' else ms
    agreement = data['type'] == 'agreement'
    doc = Document()
    s = doc.sections[0]
    s.page_height, s.page_width = Mm(297), Mm(210)
    s.left_margin = s.right_margin = Mm(21)
    s.top_margin, s.bottom_margin = Mm(24), Mm(23)
    s.header_distance = s.footer_distance = Mm(12)
    normal = doc.styles['Normal']
    normal.font.name, normal.font.size = 'Arial', Pt(11)
    normal.paragraph_format.space_after = Pt(7)
    normal.paragraph_format.line_spacing = 1.15
    normal.paragraph_format.widow_control = True
    doc.core_properties.title = data['title']
    doc.core_properties.author = ''
    h = s.header.paragraphs[0]
    style(h.add_run(tr('DRAFT FOR REVIEW', 'DRAF UNTUK SEMAKAN')), 9, TEAL, True)
    f = s.footer.paragraphs[0]
    f.alignment = 2
    style(f.add_run(tr('Page ', 'Halaman ')), 9)
    f._p.append(element('fldSimple', instr='PAGE'))
    style(f.add_run(tr(' of ', ' daripada ')), 9)
    f._p.append(element('fldSimple', instr='NUMPAGES'))

    def line(value, size=11, color=INK, bold=False, gap=0, centre=False, new=False, keep=False):
        p = doc.add_paragraph()
        p.alignment = 1 if centre else 0
        fmt = p.paragraph_format
        fmt.space_before = Pt(gap)
        fmt.keep_with_next = keep
        fmt.page_break_before = new
        style(p.add_run(value), size, color, bold)
        return p

    if not data['body']:
        raise ValueError('Supply the full drafted wording')
    if agreement:
        if not data['schedule'] or not data['landlord'] or not data['tenant']:
            raise ValueError('Incomplete agreement data')
        line(data['date'], 11, TEAL, True, 64, True)
        line(data['title'], 23, INK, True, 34, True)
        for role, key in [(tr('LANDLORD','TUAN RUMAH'),'landlord'),(tr('TENANT','PENYEWA'),'tenant'),
                          (tr('PREMISES','PREMIS'),'property')]:
            line(role, 10, TEAL, True, 29, True, keep=True)
            line(data[key], 13, INK, key != 'property', 1, True)
        line(tr('Terms of tenancy','Terma penyewaan'), 17, INK, True, new=True, keep=True)
        line(tr('The parties named in the Schedule agree to the following terms. The Schedule forms part of this agreement.',
                'Pihak yang dinamakan dalam Jadual bersetuju dengan terma berikut. Jadual merupakan sebahagian daripada perjanjian ini.'))
        for i, (head, body) in enumerate(data['body'], 1):
            line(f'{i}.  {head}', 12, TEAL, True, 7, keep=True)
            line(body)
        line(tr('Schedule','Jadual'), 17, INK, True, new=True, keep=True)
        table(doc, [tr('No.','Bil.'),tr('Subject','Perkara'),tr('Particulars','Butiran')],
              [[str(i), k, v] for i,(k,v) in enumerate(data['schedule'],1)], [13,55,100])
        line(tr('Signatures','Tandatangan'), 17, INK, True, new=True, keep=True)
        line(data['property'])
        line(tr('Agreement dated ', 'Perjanjian bertarikh ') + data['date'])
        for role, name in [(tr('Landlord','Tuan Rumah'),data['landlord']),
                           (tr('Tenant','Penyewa'),data['tenant'])]:
            line(role, 12, TEAL, True, 13, keep=True)
            line(name, keep=True)
            line(tr('Signature ________________________     Date __________________',
                    'Tandatangan _____________________     Tarikh _________________'), gap=26)
            if data.get('witnesses', True):
                line(tr('Witness name ____________________     Signature ______________',
                        'Nama saksi ______________________     Tandatangan ___________'), gap=24)
        if data.get('inventory'):
            line(tr('Handover record','Rekod serah terima'), 17, INK, True, new=True, keep=True)
            line(data['property'])
            table(doc, [tr('Item','Butiran'),tr('Condition or reading','Keadaan atau bacaan'),
                        tr('Evidence','Bukti')], data['inventory'], [48,72,48])
            line(tr('Landlord ______________     Tenant ______________     Date ___________',
                    'Tuan Rumah ___________     Penyewa ___________     Tarikh ___________'), gap=36)
    else:
        line(data['sender'], 11, INK, True)
        line(data['date'], 10, TEAL, True, 5)
        line(data['recipient'])
        line(data['service'], 10, TEAL, True)
        line(data['title'], 15, INK, True, 8, keep=True)
        line(data['property'], 11, TEAL, True, keep=True)
        for para in data['body']:
            line(para)
        if data.get('ledger'):
            table(doc, [tr('Period','Tempoh'),tr('Due (RM)','Caj (RM)'),tr('Credits (RM)','Kredit (RM)'),
                        tr('Balance (RM)','Baki (RM)')], data['ledger'], [54,38,38,38])
        line(data['closing'], gap=10, keep=True)
        line(data['signer'], bold=True, gap=28)
    doc.save(out)


def export_pdf(out):
    office = (shutil.which('soffice') or shutil.which('libreoffice') or
              str(Path(os.getenv('ProgramFiles', 'C:/Program Files'))/'LibreOffice/program/soffice.exe'))
    if not Path(office).is_file():
        raise RuntimeError('DOCX saved. PDF needs a local office converter.')
    with tempfile.TemporaryDirectory() as temp:
        profile = (Path(temp)/'profile').as_uri()
        subprocess.run([office, '-env:UserInstallation='+profile, '--headless', '--convert-to',
                        'pdf', '--outdir', temp, str(out)], check=True, timeout=100)
        pdf = Path(temp)/out.with_suffix('.pdf').name
        if not pdf.is_file() or pdf.stat().st_size < 500:
            raise RuntimeError('DOCX saved. No PDF was produced.')
        with pdf.open('rb') as src, out.with_suffix('.pdf').open('xb') as dest:
            shutil.copyfileobj(src, dest)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    parser.add_argument('docx', type=Path)
    parser.add_argument('--pdf', action='store_true')
    a = parser.parse_args()
    path = a.docx.resolve()
    if path.suffix.lower() != '.docx' or path.exists() or (a.pdf and path.with_suffix('.pdf').exists()):
        parser.error('Use an unused .docx path and PDF name.')
    render(json.loads(a.input.read_text(encoding='utf-8-sig')), path)
    print(path)
    if a.pdf:
        export_pdf(path)
        print(path.with_suffix('.pdf'))
