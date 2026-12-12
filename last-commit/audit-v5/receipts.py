"""Audit E-7 result joins and look for exact standalone candidate files in V4."""
from pathlib import Path
from collections import Counter
from hashlib import sha256
import subprocess,json

root = Path(__file__).resolve().parent.parent
folder = root/'experiments/e07_first_artifact'
def read(name):
    return [json.loads(line) for line in (folder/name).read_text().splitlines() if line]
rows = read('results.jsonl')
ledger = read('commit_ledger.jsonl')
def ids(row):
    return row['arm'],row['family_id'],row['sha256']
before = [r for r in ledger if r['event']=='pre_eval_commit']
after = [r for r in ledger if r['event']!='pre_eval_commit']
assert len(rows)==len(before)==len(after)==48
assert Counter(map(ids,rows)) == Counter(map(ids,before)) == Counter(map(ids,after))
assert len({ids(r)[:2] for r in rows})==48
for arm in sorted({r['arm'] for r in rows}):
    subset = [r for r in rows if r['arm']==arm]
    print(arm,sum(r['joint_pass'] for r in subset),len(subset),
          'E7-10',next(r['utility_margin_pct'] for r in subset if r['family_id']=='E7-10'))
sizes={r['byte_len'] for r in before}
hashes={r['sha256'] for r in before}
matches=[]
listing=subprocess.check_output(['git','ls-tree','-rl','9831bd2','--','.'],cwd=root,text=True)
for line in listing.splitlines():
    meta,path=line.split('\t',1)
    _,kind,oid,size=meta.split()
    if kind=='blob' and int(size) in sizes:
        content=subprocess.check_output(['git','cat-file','blob',oid],cwd=root)
        if sha256(content).hexdigest() in hashes:
            matches.append(path)
print(len(hashes),'distinct hashes.',len(matches),'exact standalone file matches under last-commit/')
