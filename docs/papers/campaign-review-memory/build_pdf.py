"""Render the adjacent manuscript to a single-column research-paper PDF."""
from pathlib import Path
import re,html
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
ROOT=Path(__file__).resolve().parents[3]
SRC=Path(__file__).with_name('paper.md')
OUT=ROOT/'output/pdf/campaign-review-memory-paper.pdf'
for name,file in [('Serif','LiberationSerif-Regular.ttf'),('SerifBold','LiberationSerif-Bold.ttf'),('SerifItalic','LiberationSerif-Italic.ttf')]:
 pdfmetrics.registerFont(TTFont(name,'/usr/share/fonts/truetype/liberation/'+file))
pdfmetrics.registerFontFamily('Serif',normal='Serif',bold='SerifBold',italic='SerifItalic',boldItalic='SerifBold')
styles={
 'body':ParagraphStyle('body',fontName='Serif',fontSize=9.5,leading=13.5,spaceAfter=7,alignment=TA_JUSTIFY),
 'title':ParagraphStyle('title',fontName='SerifBold',fontSize=19,leading=24,alignment=TA_CENTER,spaceAfter=15),
 'meta':ParagraphStyle('meta',fontName='Serif',fontSize=9,leading=13,alignment=TA_CENTER,spaceAfter=8),
 'h1':ParagraphStyle('h1',fontName='SerifBold',fontSize=13,leading=17,spaceBefore=15,spaceAfter=8,keepWithNext=True),
 'h2':ParagraphStyle('h2',fontName='SerifBold',fontSize=10.5,leading=14,spaceBefore=10,spaceAfter=6,keepWithNext=True),
 'cell':ParagraphStyle('cell',fontName='Serif',fontSize=7.1,leading=10,wordWrap='CJK'),
 'caption':ParagraphStyle('caption',fontName='Serif',fontSize=8,leading=11,spaceAfter=10),
}
def inline(s):
 s=s.replace('\u2011','-').replace('\u2013','-').replace('\u2014',' - ')
 s=html.escape(s)
 s=re.sub(r'\[([^\]]+)\]\((https?://[^)]+)\)',r'<link href="\2" color="#234a70">\1</link>',s)
 s=re.sub(r'`([^`]+)`',r'<font size="8">\1</font>',s)
 s=re.sub(r'\*\*([^*]+)\*\*',r'<b>\1</b>',s)
 s=re.sub(r'\*([^*]+)\*',r'<i>\1</i>',s)
 return s
lines=SRC.read_text().splitlines();story=[];i=0
while i<len(lines):
 line=lines[i].strip()
 if not line:i+=1;continue
 if line.startswith('|'):
  rows=[]
  while i<len(lines) and lines[i].strip().startswith('|'):
   cells=[x.strip() for x in lines[i].strip().strip('|').split('|')]
   if not all(re.fullmatch(r'[:\- ]+',x) for x in cells):rows.append(cells)
   i+=1
  n=len(rows[0]);width=491
  if n==2: widths=[width*.57,width*.43]
  elif n==3:widths=[width*.11,width*.33,width*.56] if rows[0][0]=='ID' else [width*.62,width*.19,width*.19]
  else:widths=[width*.35]+[width*.65/(n-1)]*(n-1)
  data=[[Paragraph(('<b>'+inline(x)+'</b>') if j==0 else inline(x),styles['cell']) for x in row] for j,row in enumerate(rows)]
  table=Table(data,colWidths=widths,repeatRows=1,hAlign='LEFT')
  table.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#edf0f3')),('LINEABOVE',(0,0),(-1,0),.6,colors.black),('LINEBELOW',(0,0),(-1,0),.4,colors.black),('LINEBELOW',(0,-1),(-1,-1),.5,colors.black),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),5),('RIGHTPADDING',(0,0),(-1,-1),5),('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5)]))
  story.extend([Spacer(1,4),table,Spacer(1,6)]);continue
 if line.startswith('# '):text=line[2:];style='title'
 elif line.startswith('### '):text=line[4:];style='h2'
 elif line.startswith('## '):text=line[3:];style='h1'
 else:
  text=line;style='caption' if line.startswith('**Table ') else ('meta' if i<7 else 'body')
  while i+1<len(lines) and lines[i+1].strip() and not lines[i+1].startswith(('#','|')):
   i+=1;text+=' '+lines[i].strip()
 story.append(Paragraph(inline(text),styles[style]));i+=1

def footer(c,doc):
 c.saveState();c.setFont('Serif',7);c.setFillColor(colors.HexColor('#555555'))
 c.drawString(52,28,'Campaign review and memory | Research draft | 3 December 2026')
 c.drawRightString(543,28,str(doc.page));c.restoreState()
doc=SimpleDocTemplate(str(OUT),pagesize=(595,842),rightMargin=52,leftMargin=52,topMargin=45,bottomMargin=48,title='When Memory Does Not Improve Review',author='')
doc.build(story,onFirstPage=footer,onLaterPages=footer)
print(OUT)
