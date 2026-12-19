from pathlib import Path
from tempfile import mkdtemp
import shutil
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image as RLImage, KeepTogether
from reportlab.lib.units import mm
from xml.sax.saxutils import escape
import re, io, cairosvg, os
root=Path(__file__).resolve().parents[1]
source=root/'content/chapters'
tmp=Path(mkdtemp(prefix='hospital-course-svg-'))
styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name='CoverTitleX',parent=styles['Title'],fontName='Helvetica-Bold',fontSize=19,leading=24,textColor=colors.HexColor('#17365D'),alignment=1,spaceAfter=12))
styles.add(ParagraphStyle(name='H1X',parent=styles['Heading1'],fontSize=16,leading=20,textColor=colors.HexColor('#17365D'),spaceBefore=12,spaceAfter=7))
styles.add(ParagraphStyle(name='H2X',parent=styles['Heading2'],fontSize=12,leading=16,textColor=colors.HexColor('#24527A'),spaceBefore=9,spaceAfter=5))
styles.add(ParagraphStyle(name='H3X',parent=styles['Heading3'],fontSize=10,leading=13,textColor=colors.HexColor('#345B75'),spaceBefore=7,spaceAfter=4))
styles.add(ParagraphStyle(name='BodyX',parent=styles['BodyText'],fontSize=9.2,leading=13,spaceAfter=5))
styles.add(ParagraphStyle(name='SmallX',parent=styles['BodyText'],fontSize=8,leading=10,textColor=colors.HexColor('#555555')))
styles.add(ParagraphStyle(name='QuoteX',parent=styles['BodyText'],fontSize=8.8,leading=12,leftIndent=12,rightIndent=12,borderColor=colors.HexColor('#AAB7C4'),borderWidth=0.5,borderPadding=6,backColor=colors.HexColor('#F3F6F9'),spaceBefore=5,spaceAfter=8))

def inline(s):
    s=escape(s)
    s=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',r'\1',s)
    s=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',s)
    s=re.sub(r'(?<!\*)\*([^*]+)\*(?!\*)',r'<i>\1</i>',s)
    s=re.sub(r'`(.+?)`',r'<font name="Courier">\1</font>',s)
    return s

def render_md(md, md_path):
    lines=md.splitlines(); story=[]; i=0; first_heading=True
    while i<len(lines):
        line=lines[i].rstrip()
        if not line.strip(): i+=1; continue
        if line.strip() in ('---','***','___'):
            story.append(Spacer(1,5)); i+=1; continue
        if line.startswith('!['):
            m=re.match(r'!\[(.*?)\]\((.*?)\)',line)
            if m:
                alt,rel=m.groups(); imgpath=(md_path.parent/rel).resolve()
                story.append(Paragraph(f'<i>Figure: {inline(alt)}</i>',styles['SmallX']))
                if imgpath.exists() and imgpath.suffix.lower()=='.svg':
                    try:
                        png=tmp/(imgpath.stem+'.png')
                        cairosvg.svg2png(url=str(imgpath),write_to=str(png),output_width=1000)
                        img=RLImage(str(png),width=150*mm,height=70*mm,kind='proportional')
                        story.extend([Spacer(1,3),img,Spacer(1,7)])
                    except Exception as e:
                        story.append(Paragraph(f'[Diagram conversion pending: {escape(str(e))}]',styles['SmallX']))
                elif imgpath.exists():
                    story.append(RLImage(str(imgpath),width=150*mm,height=70*mm,kind='proportional'))
                else:
                    story.append(Paragraph('[Local illustration file not found in PDF build]',styles['SmallX']))
            i+=1; continue
        if line.startswith('# '):
            st=styles['CoverTitleX'] if first_heading else styles['H1X']; first_heading=False
            story.append(Paragraph(inline(line[2:]),st)); i+=1; continue
        if line.startswith('## '): story.append(Paragraph(inline(line[3:]),styles['H2X'])); i+=1; continue
        if line.startswith('### '): story.append(Paragraph(inline(line[4:]),styles['H3X'])); i+=1; continue
        if line.startswith('> '): story.append(Paragraph(inline(line[2:]),styles['QuoteX'])); i+=1; continue
        if line.startswith('|'):
            rows=[]
            while i<len(lines) and lines[i].strip().startswith('|'):
                cells=[c.strip() for c in lines[i].strip().strip('|').split('|')]
                if all(re.fullmatch(r':?-{2,}:?',c or '-') for c in cells): i+=1; continue
                rows.append([Paragraph(inline(c),styles['SmallX']) for c in cells]); i+=1
            if rows:
                n=max(map(len,rows)); rows=[r+[Paragraph('',styles['SmallX'])]*(n-len(r)) for r in rows]
                widths=[(A4[0]-38*mm)/n]*n
                t=Table(rows,colWidths=widths,repeatRows=1,hAlign='LEFT')
                t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#DCE6F1')),('TEXTCOLOR',(0,0),(-1,0),colors.HexColor('#17365D')),('GRID',(0,0),(-1,-1),0.35,colors.HexColor('#AAB7C4')),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),5),('RIGHTPADDING',(0,0),(-1,-1),5),('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4)]))
                story.extend([t,Spacer(1,6)])
            continue
        if re.match(r'^\s*[-*] ',line):
            while i<len(lines) and re.match(r'^\s*[-*] ',lines[i]):
                story.append(Paragraph('&bull;&nbsp; '+inline(re.sub(r'^\s*[-*] ','',lines[i])),styles['BodyX'])); i+=1
            continue
        if re.match(r'^\s*\d+\. ',line):
            while i<len(lines) and re.match(r'^\s*\d+\. ',lines[i]):
                m=re.match(r'^\s*(\d+)\. (.*)',lines[i]); story.append(Paragraph(f'{m.group(1)}.&nbsp; {inline(m.group(2))}',styles['BodyX'])); i+=1
            continue
        para=[line]; i+=1
        while i<len(lines) and lines[i].strip() and not lines[i].startswith(('#','> ','|','![','---')) and not re.match(r'^\s*(?:[-*]|\d+\.) ',lines[i]):
            para.append(lines[i].strip()); i+=1
        story.append(Paragraph(inline(' '.join(para)),styles['BodyX']))
    return story

candidate_pattern = re.compile(r"(?:chapter-[0-9]{2}|[0-9]{2}-.+)[.]md")
candidates = sorted(p for p in source.glob("*.md") if candidate_pattern.fullmatch(p.name))

selection_is_set = "CHAPTERS_TO_BUILD" in os.environ
selected_paths = {item.strip() for item in os.environ.get("CHAPTERS_TO_BUILD", "").splitlines() if item.strip()}
if selection_is_set:
    files = [p for p in candidates if p.relative_to(root).as_posix() in selected_paths]
else:
    files = candidates

def pdf_path_for(markdown_path):
    return markdown_path.with_suffix('.pdf')

for p in files:
    pdf = pdf_path_for(p)
    md = p.read_text(encoding='utf-8'); story = render_md(md, p)
    doc = SimpleDocTemplate(str(pdf), pagesize=A4, rightMargin=19*mm, leftMargin=19*mm, topMargin=17*mm, bottomMargin=17*mm, title=p.stem, author='Hospital Front Office Executive Training Course')
    def footer(canvas, doc):
        canvas.saveState(); canvas.setFont('Helvetica',8); canvas.setFillColor(colors.HexColor('#667085'))
        canvas.drawString(19*mm,10*mm,'Hospital Front Office Executive | Interview Preparation')
        canvas.drawRightString(A4[0]-19*mm,10*mm,f'Page {doc.page}')
        canvas.restoreState()
    doc.build(story,onFirstPage=footer,onLaterPages=footer)
print('Generated',len(files),'PDFs. Total bytes',sum(pdf_path_for(p).stat().st_size for p in files))
shutil.rmtree(tmp, ignore_errors=True)
