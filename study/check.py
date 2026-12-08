"""Independent immutable-state simulator; no producer classes or operator.index."""
from pathlib import Path
import copy,json,sys
ROOT=Path(__file__).resolve().parents[1]
ARMS=['native','temporal','earlier-length','double-conversion']
NO_CALLBACK={'int','int-subclass','bool-false','bool-true'}
INVALID={'float','text','none'}
def simulate(row,arm):
    values=tuple(row['initial_list']);family=row['family'];calls=0;events=[];returns=[];index=None;length=None;guard=None;attempts=0;error=None;result=None
    def event(label,**fields):events.append({'step':len(events)+1,'kind':label,'list':list(values),'calls':calls,**fields})
    def coerce():
        nonlocal values,calls
        if family in NO_CALLBACK:return int(row['index_decimal']),None
        if family in INVALID:return None,'TypeError'
        calls+=1;event('index-enter')
        if family in {'append','append-alternate','raise','bad-return'}:values=values+(100+calls,);event('index-mutation',operation='append')
        elif family=='pop':values=values[:-1];event('index-mutation',operation='pop-if-any')
        elif family=='clear':values=();event('index-mutation',operation='clear')
        if family=='raise':event('index-raise',exception='ValueError');return None,'ValueError'
        if family=='bad-return':event('index-return',returned_type='str',returned_text='not-an-index');return None,'TypeError'
        v=int(row['index_decimal'])+(calls-1 if family in {'alternate','append-alternate'} else 0);returns.append(str(v));event('index-return',returned_type='int',index_decimal=str(v));return v,None
    def retrieve(v):
        nonlocal error,result
        position=v if v>=0 else len(values)+v
        if position not in range(len(values)):error='IndexError'
        else:result=next(value for pos,value in enumerate(values) if pos==position)
    event('begin',arm=arm)
    if arm=='native':
        event('native-subscription');attempts=1;index,error=coerce()
        if error is None:retrieve(index)
    else:
        if arm=='earlier-length':length=len(values);event('length-read',length=length,when='before-conversion')
        event('normalize-request');index,error=coerce()
        if error is None:
            event('normalized',index_decimal=str(index))
            if arm!='earlier-length':length=len(values);event('length-read',length=length,when='after-conversion')
            # Membership in the explicit legal integer positions, rather than producer's inequality.
            guard=index in range(-length,length);event('bounds-guard',length=length,index_decimal=str(index),admitted=guard)
            if not guard:error='IndexError'
            else:
                event('retrieve',using='original-key' if arm=='double-conversion' else 'normalized-int');attempts=1
                if arm=='double-conversion':actual,error=coerce()
                else:actual=index
                if error is None:retrieve(actual)
    outcome={'kind':'exception','exception':error} if error else {'kind':'value','value':result};event('outcome',outcome=outcome)
    return {'signature':{'outcome':outcome,'final_list':list(values),'index_calls':calls},'normalized_decimal':None if index is None else str(index),'length_used_for_guard':length,'guard_admitted':guard,'retrieval_attempts':attempts,'events':events}
def check_record(rec):
    row=rec['input'];expected={arm:simulate(row,arm) for arm in ARMS};native=expected['native'];comparable=native['normalized_decimal'] is not None;valid=native['signature']['outcome']['kind']=='value'
    assert rec['native_bounds_comparable']==comparable and rec['native_value_returned']==valid
    for arm in ARMS:
        data=expected[arm];data['mismatch_components']=[key for key in ['outcome','final_list','index_calls'] if data['signature'][key]!=native['signature'][key]];data['signature_matches_native']=len(data['mismatch_components'])==0;data['guard_matches_native']=None if not comparable or data['guard_admitted'] is None else data['guard_admitted']==valid
        assert rec['arms'][arm]==data,(row['id'],arm)
    modeled=row['family']=='int' and int(row['index_decimal'])>=0
    admitted=int(row['index_decimal']) in range(row['length']) if modeled else None
    assert rec['paper_scope_guard']['modeled']==modeled and rec['paper_scope_guard']['admitted']==admitted and rec['paper_scope_guard']['matches_native']==(admitted==valid if modeled else None)
    return expected
def check_summary(s,records):
    assert s['cases']==len(records) and s['native_invocations']==len(records) and s['execution_arms']==4
    assert s['guard_comparable_cases']==sum(r['native_bounds_comparable'] for r in records)
    scope={'modeled':sum(r['paper_scope_guard']['modeled'] for r in records),'unknown':sum(not r['paper_scope_guard']['modeled'] for r in records),'modeled_mismatches':sum(r['paper_scope_guard']['matches_native'] is False for r in records)};assert s['paper_scope']==scope
    for arm in ARMS:
        expected={'signature_mismatches':sum(not r['arms'][arm]['signature_matches_native'] for r in records),'component_mismatches':{k:sum(k in r['arms'][arm]['mismatch_components'] for r in records) for k in ['outcome','final_list','index_calls']},'false_admits':sum(r['native_bounds_comparable'] and r['arms'][arm]['guard_admitted'] is True and not r['native_value_returned'] for r in records),'false_rejects':sum(r['native_bounds_comparable'] and r['arms'][arm]['guard_admitted'] is False and r['native_value_returned'] for r in records),'index_calls':sum(r['arms'][arm]['signature']['index_calls'] for r in records),'retrieval_attempts':sum(r['arms'][arm]['retrieval_attempts'] for r in records)};assert s['arms'][arm]==expected
    for family,counts in s['families'].items():
        group=[r for r in records if r['input']['family']==family];assert counts=={'cases':len(group),'signature_mismatches':{arm:sum(not r['arms'][arm]['signature_matches_native'] for r in group) for arm in ARMS}}
def main(folder):
    inputs=json.loads((ROOT/'inputs/cases.json').read_text());assert len(inputs)==1989;records=[]
    for row in inputs:
        rec=json.loads((folder/'cases'/f"{row['id']:04d}.json").read_text());assert rec['input']==row;check_record(rec);records.append(rec)
    check_summary(json.loads((folder/'summary.json').read_text()),records)
    mutations=[];base=records[103]
    def mutate(name,fn):
        rec=copy.deepcopy(base);fn(rec);mutations.append((name,rec))
    mutate('outcome',lambda r:r['arms']['temporal']['signature']['outcome'].update(value=999))
    mutate('final-list',lambda r:r['arms']['native']['signature']['final_list'].append(999))
    mutate('callback-count',lambda r:r['arms']['native']['signature'].update(index_calls=99))
    mutate('length-read',lambda r:r['arms']['temporal'].update(length_used_for_guard=99))
    mutate('guard',lambda r:r['arms']['earlier-length'].update(guard_admitted=True))
    mutate('retrieval-count',lambda r:r['arms']['temporal'].update(retrieval_attempts=99))
    mutate('normalized-index',lambda r:r['arms']['native'].update(normalized_decimal='99'))
    mutate('event-step',lambda r:r['arms']['native']['events'][0].update(step=99))
    rejected=[]
    for name,rec in mutations:
        try:check_record(rec)
        except AssertionError:rejected.append(name)
        else:raise AssertionError('Undetected corruption '+name)
    report={'cases_checked':len(records),'native_observations_checked':len(records),'execution_arms_checked':len(records)*4,'corruptions_rejected':rejected,'independence':'Immutable tuple/list-state simulation and explicit legal positions; no producer import, custom index classes or operator.index. Shared declared fixture semantics and Python arithmetic.'};(ROOT/'analysis').mkdir(exist_ok=True);(ROOT/'analysis'/(folder.name+'-independent.json')).write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
if __name__=='__main__':main(Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/'results')
