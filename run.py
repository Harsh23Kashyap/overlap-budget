"""Exact finite event-overlap audit of the pinned risk-budget formula."""
from fractions import Fraction as F
from pathlib import Path
import json,hashlib,time,platform
P=Path(__file__).resolve().parent
RULES=['eq26','uncorrected','union']
def q(v):return [v.numerator,v.denominator]
def evaluate(c):
    alpha=F(*c['alpha']);eps=F(*c['component_epsilon']);m=c['components'];e=m*eps
    out=dict(**c,epsilon_total=q(e),feasible=e<=alpha,rules={})
    if e>alpha:return out
    for name,a in [('eq26',(alpha-e)/(1-e)),('uncorrected',alpha),('union',alpha-e)]:
        lower=max(F(0),a+e-1);upper=min(a,e)
        candidates={lower+(upper-lower)*F(k,16) for k in range(17)}|{a*e}
        laws=[]
        for i,cross in enumerate(sorted(candidates)):
            mass=[1-a-e+cross,a-cross,e-cross,cross];risk=sum(mass[1:])
            laws.append(dict(id=i+1,overlap=q(cross),masses=list(map(q,mass)),risk=q(risk),excess=q(risk-alpha),above=risk>alpha,conditional=q((e-cross)/(1-a)),conditional_budget_holds=(e-cross)/(1-a)<=e,independent=cross==a*e))
        out['rules'][name]=dict(a=q(a),overlap_interval=[q(lower),q(upper)],worst_risk=q(a+e-lower),laws=laws)
    return out

def run():return dict(schema=1,title='Overlap Budget',cells=[evaluate(c) for c in json.loads((P/'inputs.json').read_text())],scope='48 authored event-budget cells; isolated formula audit, not SafeOpt-CPC execution')
if __name__=='__main__':
 t=time.perf_counter();d=run();raw=(json.dumps(d,separators=(',',':'))+'\n').encode();(P/'results/study.json').write_bytes(raw);feasible=[c for c in d['cells'] if c['feasible']]
 byrule={}
 for rule in RULES:
  laws=[row for c in feasible for row in c['rules'][rule]['laws']]
  byrule[rule]=dict(laws=len(laws),above=sum(r['above'] for r in laws),cells_with_any_above=sum(any(r['above'] for r in c['rules'][rule]['laws']) for c in feasible),maximum_excess=q(max(F(*r['excess']) for r in laws)),independent_above=sum(r['above'] and r['independent'] for r in laws))
 summary=dict(cells=len(d['cells']),feasible=len(feasible),infeasible=len(d['cells'])-len(feasible),zero_component_epsilon=sum(c['component_epsilon'][0]==0 for c in d['cells']),rules=byrule,raw_sha256=hashlib.sha256(raw).hexdigest());(P/'results/summary.json').write_text(json.dumps(summary,indent=2)+'\n');(P/'analysis/run.json').write_text(json.dumps(dict(command='python3 run.py',seconds=time.perf_counter()-t,python=platform.python_version(),platform=platform.platform()),indent=2)+'\n');print(json.dumps(summary,indent=2))
