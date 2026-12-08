from pathlib import Path
import json,shutil
ROOT=Path(__file__).resolve().parents[1];site=ROOT/'site';data=site/'data';data.mkdir(exist_ok=True)
rows=[]
for f in sorted((ROOT/'results/cases').glob('*.json')):
 r=json.loads(f.read_text());p=r['input'];rows.append({**p,'earlier':not r['arms']['earlier-length']['signature_matches_native'],'double':not r['arms']['double-conversion']['signature_matches_native'],'false_admit':r['native_bounds_comparable'] and r['arms']['earlier-length']['guard_admitted'] is True and not r['native_value_returned'],'modeled':r['paper_scope_guard']['modeled']})
(data/'index.json').write_text(json.dumps(rows,separators=(',',':'))+'\n');shutil.copytree(ROOT/'results/cases',data/'cases',dirs_exist_ok=True);shutil.copyfile(ROOT/'results/summary.json',data/'summary.json')
for name in ['SOURCE_LEDGER.md','PROTOCOL.md','FINDINGS.md','SEAL.json']:shutil.copyfile(ROOT/name,site/name)
(site/'.nojekyll').touch();(site/'404.html').write_text('<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Missing case · Index Moment</title><body style="font:18px Verdana;max-width:40rem;margin:12vh auto;padding:24px;background:#f5f3ec;color:#272e2b"><h1>This case address is missing.</h1><p>Choose a saved execution from the case explorer.</p><a style="color:#873b2c" href="/index-moment/">Return to Index Moment</a></body></html>')
assert len(rows)==1989
print('Built',len(rows),'saved cases')
