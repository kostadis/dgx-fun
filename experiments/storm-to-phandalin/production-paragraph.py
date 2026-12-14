"""Reconstruct production context from pre-review Git files; review one paragraph."""
import hashlib,json,subprocess,sys,time
from pathlib import Path
from campaignlib import canonical_context_section,load_agent_prompt
from campaignlib.api.codex_cli import _codex_cli_generate
ROOT=Path('/tmp/phandalin-production-paragraph-v1');CAMP=Path('/home/kostadis/phandalin/Phandalin')
REV='40c318fca^'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2))
def prepare():
 ROOT.mkdir(exist_ok=True);hist=ROOT/'historical-campaign';hist.mkdir(exist_ok=True)
 invocation=json.loads((CAMP/'summaries/2026-11-10-chapter_62/staged_review/stage0_invocation.json').read_text())
 names=['config/config.yaml','docs/campaign_state.md','docs/world_state.md','docs/entity_registry.yaml']+[c['path'] for c in invocation['context']]
 provenance={}
 for name in names:
  data=subprocess.check_output(['git','-C',str(CAMP),'show',REV+':Phandalin/'+name]);p=hist/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data);provenance[name]=sha(p)
 system=load_agent_prompt('session_doc/consistency')
 parts=[canonical_context_section(hist)]
 for label,name in [('campaign_state','docs/campaign_state.md'),('world_state','docs/world_state.md')]+[(Path(c['path']).name,c['path']) for c in invocation['context']]:
  parts.append(f"## {label}\n\n{(hist/name).read_text().strip()}")
 context='## Campaign Context\n\n'+'\n\n---\n\n'.join(parts)
 units=json.loads(Path('/home/kostadis/data/decision-eval/storm-to-phandalin-clean-v1/units.json').read_text());target=next(u['text'] for u in units if u['unit_id']==11)
 request={'system':system,'user':context+'\n\n---\n\n'+'## Document to Check\n\n'+target}
 write(ROOT/'request.json',request);(ROOT/'target.md').write_text(target);(ROOT/'system.md').write_text(system)
 write(ROOT/'provenance.json',{'historical_revision':subprocess.check_output(['git','-C',str(CAMP),'rev-parse',REV],text=True).strip(),'source_hashes':provenance,'shared_context_chars':len(system)+len(context),'historical_shared_context_chars':471399,'target_words':len(target.split()),'target_chars':len(target),'context_words':len(context.split()),'request_sha256':sha(ROOT/'request.json'),'model':'gpt-6.1-sol','reasoning_effort':'medium','original_invocation':invocation})
 print('Prepared shared context chars',len(system)+len(context),'historical 471399; target',len(target),'chars',flush=True)
 return request
if __name__=='__main__':
 req=prepare()
 if '--prepare-only' not in sys.argv:
  response=ROOT/'response.md';assert not response.exists()
  start=time.time();result=_codex_cli_generate(system=req['system'],user=req['user'],model='gpt-6.1-sol',reasoning_effort='medium');response.write_text(result)
  write(ROOT/'receipt.json',{'seconds':time.time()-start,'request_sha256':sha(ROOT/'request.json'),'response_sha256':sha(response),'model':'gpt-6.1-sol','reasoning_effort':'medium'});print('COMPLETE',flush=True)
