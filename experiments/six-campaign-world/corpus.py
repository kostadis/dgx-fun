"""Read-only, auditable selection of six campaign source snapshots."""
import json,re,hashlib,subprocess
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).parent;DATA=ROOT/'data'
CAMPAIGNS={'drow-empire':'drow-empire','todq':'todq','stormgiants':'storm-giant','Phandalin':'phandalin','out-of-the-abyss':'out-of-the-abyss','curse-of-strahd':'curse-of-strahd'}
def eligible(path):
 p=Path(path);parts=p.parts;n=p.name.lower()
 if n.startswith('zariel_'):return False # Conflicting generated canon/strategy variants quarantined.
 if p.suffix!='.md' or any(x.startswith('.') for x in parts):return False
 if any(s in n for s in ['claude','agents','candidate','draft','review','inventory','provenance','hierarchy','migration','mechanics','glossary','patches']):return False
 if parts[0]=='summaries':return len(parts)==3 and n in ['session-summary.md','session_summary.md'] and not any(x in parts for x in ['old','cleaned','source','attempts'])
 if parts[0]=='voice':return len(parts)==2 and not n.startswith('_')
 if parts[:2]==('docs','npcs'):return len(parts)==3
 if parts[0]=='docs' and len(parts)==2:return True
 if parts[:2] in [('docs','arcs'),('docs','party')]:return len(parts)==3
 if parts[0]=='notes':
  return (len(parts)==2 and any(x in n for x in ['strategy','doctrine','guardrail'])) or (len(parts)==3 and parts[1] in ['neverwinter','npcs'] and 'review' not in n)
 return False
def label(path):
 if path.startswith('summaries/'):return 'played_history_including_reports'
 if path.startswith('voice/'):return 'character_guidance'
 if path.startswith('notes/') or any(s in path.lower() for s in ['planning','strategy','master_plan','decision_ladder','risk_lever','endgame','narrative_arc']):return 'gm_plans_and_constraints'
 if path.startswith('docs/npcs/'):return 'derived_character_record_mixed_history_and_beliefs'
 return 'gm_reference_mixed_facts_secrets_plans'
def clean(s):
 s=re.sub(r'\A---\n.*?\n---\n','',s,flags=re.S)
 return re.sub(r'<!--.*?-->','',s,flags=re.S).strip()
def main():
 DATA.mkdir(exist_ok=True);records={};inventory=[];coverage={};seen={}
 for campaign,repo in CAMPAIGNS.items():
  base=Path('/home/kostadis')/repo/campaign
  counts=Counter();words=0
  for p in sorted(base.rglob('*.md')):
   rel=p.relative_to(base).as_posix();counts['markdown_seen']+=1
   if not eligible(rel):counts['excluded_path_policy']+=1;continue
   raw=p.read_bytes();text=clean(raw.decode('utf8'));digest=hashlib.sha256(raw).hexdigest();chash=hashlib.sha256(text.encode()).hexdigest()
   mirrors={}
   public=Path('/home/kostadis/src/campaigns-public')/campaign
   if rel.startswith('docs/npcs/'):
    public=public/'npcs'/p.name
   elif rel.startswith('summaries/'):
    folder=p.parent.name
    match=re.search(r'chapter_(\d+)',folder) or re.match(r'(\d{3})-',folder)
    matches=list((public/'summaries').glob(f"{int(match[1]):03}-*.md")) if match else []
    public=matches[0] if len(matches)==1 else public/'__no_unique_match__'
    if len(matches)>1:mirrors['public']='ambiguous_chapter_mapping'
   else:public=public/rel
   for name,m in [('central',Path('/home/kostadis/src/campaigns')/campaign/rel),('public',public)]:
    if m.is_file():mirrors[name]='identical' if hashlib.sha256(m.read_bytes()).hexdigest()==digest else 'different_primary_working_copy_selected'
   row=dict(campaign=campaign,path=str(p),relative_path=rel,sha256=digest,mirrors=mirrors)
   if len(text.split())<25:row['selection']='too_short';inventory.append(row);continue
   # Deduplicate inside each campaign; same words in separate campaigns keep identities.
   key=(campaign,chash)
   if key in seen:row.update(selection='exact_duplicate',duplicate_of=seen[key]);inventory.append(row);counts['duplicates']+=1;continue
   id=campaign+'/'+rel;seen[key]=id
   row.update(selection='included',label=label(rel));inventory.append(row)
   header=f'Campaign: {campaign}\nSource: {rel}\nRecord type: {label(rel)}\nStatus: Mixed documents must be interpreted section by section. Plans and reports are not completed events.\n'
   records[id]=dict(campaign=campaign,path=str(p),relative_path=rel,sha256=digest,label=label(rel),text=header+'\n'+text,split='train')
   words+=len(text.split());counts['included']+=1;counts[label(rel)]+=1
  coverage[campaign]=dict(counts=counts,words=words,primary_root=str(base),git_head=subprocess.check_output(['git','-C',str(base.parent),'rev-parse','HEAD'],text=True).strip())
 for name,obj in [('sources.json',records),('inventory.json',inventory),('coverage.json',coverage)]: (DATA/name).write_text(json.dumps(obj,indent=2,ensure_ascii=False))
 print(json.dumps(coverage,indent=2))
if __name__=='__main__':main()
