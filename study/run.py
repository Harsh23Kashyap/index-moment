"""Paired native/model list subscriptions using authored local index objects."""
from pathlib import Path
import argparse,hashlib,json,operator,platform,time
ROOT=Path(__file__).resolve().parents[1]
ARMS=['native','temporal','earlier-length','double-conversion']
FAMILIES=['int','int-subclass','stable','append','pop','clear','alternate','append-alternate','raise','bad-return','bool-false','bool-true','float','text','none']
def save(p,v):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(v,sort_keys=True,separators=(',',':'))+'\n')
def validate(row):
    if type(row.get('length')) is not int or not 0<=row['length']<=8:raise ValueError('Invalid authored list length')
    if not isinstance(row.get('initial_list'),list) or any(type(v) is not int for v in row['initial_list']) or row['initial_list']!=list(range(row['length'])):raise ValueError('Initial list does not match fixture')
    if row.get('family') not in FAMILIES:raise ValueError('Unknown key family')
    value=row.get('index_decimal')
    if row['family'] in ['float','text','none']:
        if value is not None:raise ValueError('Invalid scalar fixture')
    else:
        if not isinstance(value,str):raise ValueError('Index must be an exact decimal string')
        try:i=int(value)
        except (ValueError,TypeError):raise ValueError('Invalid decimal index')
        if str(i)!=value or i not in [*range(-10,11),-2**100,2**100]:raise ValueError('Index outside frozen fixture domain')
        if row['family']=='bool-false' and i!=0 or row['family']=='bool-true' and i!=1:raise ValueError('Invalid boolean fixture')
class Context:
    def __init__(self,row):
        self.values=list(row['initial_list']);self.row=row;self.calls=0;self.events=[];self.returned=[]
    def event(self,event_kind,**fields):self.events.append({'step':len(self.events)+1,'kind':event_kind,'list':list(self.values),'calls':self.calls,**fields})
    def convert(self):
        self.calls+=1;family=self.row['family'];self.event('index-enter')
        if family in ['append','append-alternate','raise','bad-return']:self.values.append(100+self.calls);self.event('index-mutation',operation='append')
        elif family=='pop':
            if self.values:self.values.pop()
            self.event('index-mutation',operation='pop-if-any')
        elif family in ['clear','int-subclass']:self.values.clear();self.event('index-mutation',operation='clear')
        if family=='raise':self.event('index-raise',exception='ValueError');raise ValueError('Authored index exception')
        if family=='bad-return':self.event('index-return',returned_type='str',returned_text='not-an-index');return 'not-an-index'
        i=int(self.row['index_decimal'])+(self.calls-1 if family in ['alternate','append-alternate'] else 0);self.returned.append(str(i));self.event('index-return',returned_type='int',index_decimal=str(i));return i
    def key(self):
        family=self.row['family'];ctx=self
        if family=='int':return int(self.row['index_decimal'])
        if family=='bool-false':return False
        if family=='bool-true':return True
        if family=='float':return 1.5
        if family=='text':return '1'
        if family=='none':return None
        if family=='int-subclass':
            class IntKey(int):
                def __index__(self):return ctx.convert()
            return IntKey(int(self.row['index_decimal']))
        class ObjectKey:
            def __index__(self):return ctx.convert()
        return ObjectKey()
def execute(row,arm):
    if arm not in ARMS:raise ValueError('Unknown arm')
    ctx=Context(row);key=ctx.key();ctx.event('begin',arm=arm);normalized=None;guard=None;length_read=None;retrievals=0
    try:
        if arm=='native':
            ctx.event('native-subscription');retrievals+=1;value=ctx.values[key]
            if row['family'] in ['int','int-subclass','bool-false','bool-true']:normalized=row['index_decimal']
            elif ctx.returned:normalized=ctx.returned[0]
        else:
            if arm=='earlier-length':length_read=len(ctx.values);ctx.event('length-read',length=length_read,when='before-conversion')
            ctx.event('normalize-request');index=operator.index(key);normalized=str(index);ctx.event('normalized',index_decimal=normalized)
            if arm!='earlier-length':length_read=len(ctx.values);ctx.event('length-read',length=length_read,when='after-conversion')
            guard=-length_read<=index<length_read;ctx.event('bounds-guard',length=length_read,index_decimal=normalized,admitted=guard)
            if not guard:raise IndexError('Modeled bounds reject this index')
            ctx.event('retrieve',using='original-key' if arm=='double-conversion' else 'normalized-int');retrievals+=1;value=ctx.values[key if arm=='double-conversion' else index]
        outcome={'kind':'value','value':value};ctx.event('outcome',outcome=outcome)
    except Exception as error:
        outcome={'kind':'exception','exception':type(error).__name__};ctx.event('outcome',outcome=outcome)
        if arm=='native':
            if row['family'] in ['int','int-subclass','bool-false','bool-true']:normalized=row['index_decimal']
            elif ctx.returned:normalized=ctx.returned[0]
    signature={'outcome':outcome,'final_list':list(ctx.values),'index_calls':ctx.calls}
    return {'signature':signature,'normalized_decimal':normalized,'length_used_for_guard':length_read,'guard_admitted':guard,'retrieval_attempts':retrievals,'events':ctx.events}
def evaluate(row):
    validate(row);arms={arm:execute(row,arm) for arm in ARMS};native=arms['native'];comparable=native['normalized_decimal'] is not None;native_valid=native['signature']['outcome']['kind']=='value'
    for arm,data in arms.items():
        data['mismatch_components']=[key for key in ['outcome','final_list','index_calls'] if data['signature'][key]!=native['signature'][key]];data['signature_matches_native']=not data['mismatch_components']
        data['guard_matches_native']=None if not comparable or data['guard_admitted'] is None else data['guard_admitted']==native_valid
    modeled=row['family']=='int' and int(row['index_decimal'])>=0
    predicted=row['length']>=int(row['index_decimal'])+1 if modeled else None
    paper={'modeled':modeled,'admitted':predicted,'matches_native':predicted==native_valid if modeled else None,'scope':'Conservative displayed-rule instantiation; all other keys are unknown/concrete fallback, not errors.'}
    return {'input':row,'arms':arms,'native_bounds_comparable':comparable,'native_value_returned':native_valid,'paper_scope_guard':paper}
def summarize(records):
    report={'cases':len(records),'native_invocations':len(records),'execution_arms':len(ARMS),'guard_comparable_cases':sum(r['native_bounds_comparable'] for r in records),'arms':{},'paper_scope':{'modeled':sum(r['paper_scope_guard']['modeled'] for r in records),'unknown':sum(not r['paper_scope_guard']['modeled'] for r in records),'modeled_mismatches':sum(r['paper_scope_guard']['matches_native'] is False for r in records)},'families':{}}
    for arm in ARMS:
        report['arms'][arm]={'signature_mismatches':sum(not r['arms'][arm]['signature_matches_native'] for r in records),'component_mismatches':{k:sum(k in r['arms'][arm]['mismatch_components'] for r in records) for k in ['outcome','final_list','index_calls']},'false_admits':sum(r['native_bounds_comparable'] and r['arms'][arm]['guard_admitted'] is True and not r['native_value_returned'] for r in records),'false_rejects':sum(r['native_bounds_comparable'] and r['arms'][arm]['guard_admitted'] is False and r['native_value_returned'] for r in records),'index_calls':sum(r['arms'][arm]['signature']['index_calls'] for r in records),'retrieval_attempts':sum(r['arms'][arm]['retrieval_attempts'] for r in records)}
    for family in FAMILIES:
        group=[r for r in records if r['input']['family']==family];report['families'][family]={'cases':len(group),'signature_mismatches':{arm:sum(not r['arms'][arm]['signature_matches_native'] for r in group) for arm in ARMS}}
    return report
def main(out):
    started=time.perf_counter();seal=json.loads((ROOT/'SEAL.json').read_text())
    for name,digest in seal['files'].items():assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==digest,name
    records=[]
    for row in json.loads((ROOT/'inputs/cases.json').read_text()):
        rec=evaluate(row);records.append(rec);save(out/'cases'/f"{row['id']:04d}.json",rec)
    report=summarize(records);save(out/'summary.json',report);save(ROOT/'analysis'/(out.name+'-environment.json'),{'python':platform.python_version(),'platform':platform.platform(),'elapsed_seconds':time.perf_counter()-started});print(json.dumps(report,indent=2))
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--out',type=Path,default=ROOT/'results');main(parser.parse_args().out)
