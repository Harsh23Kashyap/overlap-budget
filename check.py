"""Independent exact atom-table verification; does not import the runner."""
from pathlib import Path
from fractions import Fraction as R
import json,hashlib,copy
P=Path(__file__).resolve().parent

def verify(data):
    inputs=json.loads((P/'inputs.json').read_text());cells=data['cells'];assert len(cells)==len(inputs)==48;law_count=0;atom_count=0
    for src,c in zip(inputs,cells):
        assert all(c[k]==v for k,v in src.items());alpha=R(*src['alpha']);eps=R(*src['component_epsilon']);m=src['components'];e=eps*m;assert R(*c['epsilon_total'])==e
        assert c['feasible']==(e<=alpha)
        if e>alpha:assert c['rules']=={};continue
        assert set(c['rules'])=={'eq26','uncorrected','union'}
        for rule,d in c['rules'].items():
            a=R(*d['a'])
            if rule=='eq26':assert a+(1-a)*e==alpha
            elif rule=='uncorrected':assert a==alpha
            else:assert a+e==alpha
            # Four atomic nonnegativity inequalities constrain the single free overlap.
            lo=max(R(0),a+e-1);hi=min(a,e);assert [R(*v) for v in d['overlap_interval']]==[lo,hi]
            expected={lo+R(k,16)*(hi-lo) for k in range(17)};expected.add(a*e)
            assert len(d['laws'])==len(expected);assert [R(*r['overlap']) for r in d['laws']]==sorted(expected)
            risks=[]
            for idx,row in enumerate(d['laws']):
                assert row['id']==idx+1;cros=R(*row['overlap']);saved=[R(*v) for v in row['masses']]
                # Build a 2×(m+1) law: no component fails, or exactly one B_i fails.
                table=[[R(0) for _ in range(m+1)] for _ in range(2)]
                table[1][0]=a-cros;table[0][0]=1-a-e+cros
                for j in range(1,m+1):table[1][j]=cros/m;table[0][j]=(e-cros)/m
                assert all(v>=0 for line in table for v in line);assert sum(map(sum,table))==1
                assert sum(table[1])==a
                for j in range(1,m+1):assert table[0][j]+table[1][j]==eps
                compressed=[table[0][0],table[1][0],sum(table[0][1:]),sum(table[1][1:])];assert saved==compressed
                risk=1-table[0][0];assert R(*row['risk'])==risk;assert R(*row['excess'])+alpha==risk;assert row['above']==(risk>alpha)
                conditional=sum(table[0][1:])/sum(table[0]);assert R(*row['conditional'])==conditional;assert row['conditional_budget_holds']==(conditional<=e);assert row['independent']==(cros==a*e)
                if conditional<=e:assert risk<=a+(1-a)*e
                if rule=='union':assert risk<=alpha
                if rule=='eq26' and row['independent']:assert risk==alpha
                if eps==0:assert risk==alpha
                law_count+=1;atom_count+=2*(m+1);risks.append(risk)
            assert R(*d['worst_risk'])==max(risks)==min(R(1),a+e)
    return dict(cells=len(cells),joint_laws=law_count,component_atom_entries=atom_count)
if __name__=='__main__':
 raw=(P/'results/study.json').read_bytes();d=json.loads(raw);out=verify(d);mutants=[]
 for kind in ['joint_mass','budget','input','missing_law']:
  x=copy.deepcopy(d);cell=next(c for c in x['cells'] if c['feasible'] and c['component_epsilon'][0]>0);rule=cell['rules']['eq26']
  if kind=='joint_mass':rule['laws'][0]['masses'][0]=[99,1]
  elif kind=='budget':rule['a']=[99,1]
  elif kind=='input':cell['components']=9
  else:rule['laws'].pop()
  try:verify(x)
  except (AssertionError,KeyError,ZeroDivisionError):mutants.append(kind)
  else:raise AssertionError('Accepted corruption '+kind)
 out.update(mutants_rejected=mutants,raw_sha256=hashlib.sha256(raw).hexdigest(),independent=True);(P/'results/independent-check.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
