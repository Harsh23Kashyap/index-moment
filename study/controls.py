from pathlib import Path
import copy,json
from run import evaluate,validate

def row(n,family,i):return {'id':0,'length':n,'family':family,'index_decimal':str(i),'initial_list':list(range(n))}
fixtures=[row(0,'int',0),row(0,'append',0),row(1,'clear',0),row(1,'alternate',0),row(1,'int-subclass',0),row(1,'bool-true',1),row(1,'raise',0),row(1,'append',2**100)]
expected=[{'outcome':{'kind':'exception','exception':'IndexError'},'final_list':[],'index_calls':0},{'outcome':{'kind':'value','value':101},'final_list':[101],'index_calls':1},{'outcome':{'kind':'exception','exception':'IndexError'},'final_list':[],'index_calls':1},{'outcome':{'kind':'value','value':0},'final_list':[0],'index_calls':1},{'outcome':{'kind':'value','value':0},'final_list':[0],'index_calls':0},{'outcome':{'kind':'exception','exception':'IndexError'},'final_list':[0],'index_calls':0},{'outcome':{'kind':'exception','exception':'ValueError'},'final_list':[0,101],'index_calls':1},{'outcome':{'kind':'exception','exception':'IndexError'},'final_list':[0,101],'index_calls':1}]
results=[]
for fixture,truth in zip(fixtures,expected):
 r=evaluate(fixture);assert r['arms']['native']['signature']==truth;assert r['arms']['temporal']['signature']==truth;results.append(r)
assert results[1]['arms']['earlier-length']['signature']['outcome']=={'kind':'exception','exception':'IndexError'}
assert results[1]['arms']['double-conversion']['signature']=={'outcome':{'kind':'value','value':101},'final_list':[101,102],'index_calls':2}
assert results[2]['arms']['earlier-length']['guard_admitted'] is True and results[2]['arms']['earlier-length']['signature_matches_native']
assert results[3]['arms']['double-conversion']['signature']['outcome']=={'kind':'exception','exception':'IndexError'}
base=row(1,'int',0);invalid=[]
for key,value in [('length',-1),('length',9),('length',True),('length',1.0),('initial_list',[False]),('family','unknown'),('index_decimal',0),('index_decimal','00'),('index_decimal','11')]:
 r=copy.deepcopy(base);r[key]=value;invalid.append(r)
r=row(1,'bool-true',0);invalid.append(r)
r=row(1,'float',0);invalid.append(r)
r=copy.deepcopy(base);r['initial_list']=[99];invalid.append(r)
for r in invalid:
 try:validate(r)
 except ValueError:pass
 else:raise AssertionError('Invalid fixture accepted: '+str(r))
report={'analytic_fixtures':len(fixtures),'invalid_fixtures_rejected':len(invalid)};a=Path(__file__).resolve().parents[1]/'analysis';a.mkdir(exist_ok=True);(a/'controls.json').write_text(json.dumps(report,indent=2)+'\n');print(report)
