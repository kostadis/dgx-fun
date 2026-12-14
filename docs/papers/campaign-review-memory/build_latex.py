"""Generate an editable LaTeX manuscript from the canonical Markdown."""
from pathlib import Path
import re
root=Path(__file__).parent
text=(root/'paper.md').read_text()
def esc(s):
 return ''.join({'\\':r'\textbackslash{}','&':r'\&','%':r'\%','$':r'\$','#':r'\#','_':r'\_','{':r'\{','}':r'\}','~':r'\textasciitilde{}','^':r'\textasciicircum{}'}.get(c,c) for c in s)
def inline(s):
 pat=r'(`[^`]+`|\[[^\]]+\]\(https?://[^)]+\)|\*\*[^*]+\*\*|\*[^*]+\*)'
 parts=re.split(pat,s);out=[]
 for p in parts:
  if p.startswith('`'):out.append(r'\path{'+p[1:-1]+'}')
  elif p.startswith('[') and '](' in p:
   m=re.fullmatch(r'\[([^\]]+)\]\(([^)]+)\)',p);out.append(r'\href{'+m[2]+'}{'+esc(m[1])+'}')
  elif p.startswith('**'):out.append(r'\textbf{'+esc(p[2:-2])+'}')
  elif p.startswith('*'):out.append(r'\emph{'+esc(p[1:-1])+'}')
  else:out.append(esc(p))
 return ''.join(out)
pre=r'''\documentclass[10pt,a4paper]{article}
\usepackage[margin=25mm]{geometry}
\usepackage{fontspec}
\setmainfont{Latin Modern Roman}
\usepackage{microtype,booktabs,longtable,array,xurl}
\usepackage[colorlinks=true,linkcolor=black,urlcolor=blue]{hyperref}
\usepackage{fancyhdr}
\pagestyle{fancy}
\fancyhf{}
\fancyfoot[L]{\footnotesize Campaign review and memory -- Research draft}
\fancyfoot[R]{\thepage}
\renewcommand{\headrulewidth}{0pt}
\setlength{\parskip}{4pt}
\setlength{\parindent}{0pt}
\setlength{\emergencystretch}{3em}
\setlength{\tabcolsep}{4pt}
\renewcommand{\arraystretch}{1.15}
\title{When Memory Does Not Improve Review:\\Decision Models, Retrieval, and Scoped Verification\\in Long-Running Campaign Documents}
\author{DGX Fun experiment series\\\small Empirical case study}
\date{Draft manuscript -- 3 December 2026\\\small Not submitted to arXiv}
\begin{document}
\maketitle
'''
lines=text.splitlines();out=[pre];i=6;abstract=False
while i<len(lines):
 s=lines[i].strip()
 if not s:i+=1;continue
 if s.startswith('|'):
  rows=[]
  while i<len(lines) and lines[i].strip().startswith('|'):
   row=[c.strip() for c in lines[i].strip().strip('|').split('|')]
   if not all(re.fullmatch(r'[-: ]+',c) for c in row):rows.append(row)
   i+=1
  n=len(rows[0]);weights=([.57,.43] if n==2 else ([.08,.30,.62] if rows[0][0]=='ID' else ([.60,.20,.20] if n==3 else [.35]+[.65/(n-1)]*(n-1))))
  spec=''.join(r'>{\raggedright\arraybackslash}p{\dimexpr '+str(round(w,5))+r'\textwidth-'+str(8)+r'pt\relax}' for w in weights)
  header=' & '.join(r'\textbf{'+inline(c)+'}' for c in rows[0])+r' \\'
  out += [r'\begingroup\footnotesize',r'\begin{longtable}{'+spec+'}',r'\toprule',header,r'\midrule\endfirsthead',r'\toprule',header,r'\midrule\endhead',r'\bottomrule\endlastfoot']
  out += [' & '.join(inline(c) for c in row)+r' \\' for row in rows[1:]]
  out += [r'\end{longtable}',r'\endgroup'];continue
 if s=='## Abstract':out.append(r'\begin{abstract}');abstract=True
 elif s.startswith('## '):
  if abstract:out.append(r'\end{abstract}');abstract=False
  out.append(r'\section*{'+inline(s[3:])+'}')
 elif s.startswith('### '):out.append(r'\subsection*{'+inline(s[4:])+'}')
 else:out += [inline(s),'']
 i+=1
out.append(r'\end{document}')
(root/'paper.tex').write_text('\n'.join(out)+'\n')
print(root/'paper.tex')
