from pathlib import Path
import json,subprocess
ROOT=Path(__file__).resolve().parents[1]
subprocess.run(['node','--check',str(ROOT/'site/app.js')],check=True)
index=json.loads((ROOT/'site/data/index.json').read_text());assert len(index)==1989 and {r['id'] for r in index}==set(range(1,1990))
for key,n in [('earlier',36),('double',380),('false_admit',88),('modeled',108)]:assert sum(bool(r[key]) for r in index)==n
for f in (ROOT/'results/cases').glob('*.json'):assert f.read_bytes()==(ROOT/'site/data/cases'/f.name).read_bytes()
assert (ROOT/'results/summary.json').read_bytes()==(ROOT/'site/data/summary.json').read_bytes()
print('Syntax, complete data bytes, 1989 case IDs and all filter counts passed.')
