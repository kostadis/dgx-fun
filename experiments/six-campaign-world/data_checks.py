import difflib

def align_quote(quote,text):
 # Only typographic quotes and whitespace may differ; recover original source bytes.
 trans=str.maketrans({'’':"'",'‘':"'",'“':'"','”':'"'})
 def norm(s):
  chars=[];indices=[]
  for i,ch in enumerate(s):
   ch=ch.translate(trans)
   if ch.isspace():
    if chars and chars[-1]==' ':continue
    ch=' '
   chars.append(ch);indices.append(i)
  return ''.join(chars),indices
 quote=quote.replace('\\n','\n').replace('\\t','\t')
 needle,_=norm(quote);hay,idx=norm(text);start=hay.find(needle)
 if start<0:
  # Recover a source span only when both endpoints match and text differs minimally.
  start=hay.find(needle[:35]);end=hay.find(needle[-35:],start+35) if start>=0 else -1
  if start<0 or end<0 or end+35-start>len(needle)*1.15:return quote
  end+=35
  if difflib.SequenceMatcher(None,needle,hay[start:end]).ratio()<.94:return quote
  return text[idx[start]:idx[end-1]+1]
 return text[idx[start]:idx[start+len(needle)-1]+1]

def compose_eval(base,extras):
 out={r['id']:r for r in base}
 for r in extras:
  if r['id'] in out and out[r['id']]!=r:raise ValueError('Conflicting evaluation ID')
  out[r['id']]=r
 return list(out.values())

def question_similarity(a,b):
 import re
 stop={'the','a','an','in','of','to','and','is','are','was','were','what','how','does','did','campaign'}
 x={w for w in re.findall(r'\w+',a.casefold()) if w not in stop}
 y={w for w in re.findall(r'\w+',b.casefold()) if w not in stop}
 return len(x&y)/max(1,len(x|y))

def remove_near_duplicates(rows,held_out=()):
 kept=[];rejected=[]
 for r in rows:
  conflict=next((e for e in list(held_out)+kept if r['campaign']==e['campaign'] and r['kind']==e['kind'] and question_similarity(r['prompt'],e['prompt'])>=.78),None)
  if conflict:rejected.append(dict(id=r['id'],similar_to=conflict['id'],reason='question token Jaccard >= .78'))
  else:kept.append(r)
 return kept,rejected

def available_slot(kind,kinds,accepted):
 return next((i for i,k in enumerate(kinds) if i not in accepted and k==kind),None)
