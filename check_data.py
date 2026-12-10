"""Independently checks stored CSV counts, keys, and conservation identities (no SimPy)."""
from pathlib import Path
import csv, sys, math, hashlib
ROOT=Path(__file__).resolve().parent
EXPECTED={"A1":450,"A2":450,"A4":450,"B":270,"C":180,"D":180,"E":450,"E10":450}
errors=[]; total=0
for group,n in EXPECTED.items():
    f=ROOT/'data'/f'res_{group}.csv'
    if not f.is_file(): errors.append(f'missing {f.name}'); continue
    with f.open(newline='',encoding='utf-8-sig') as h: rows=list(csv.DictReader(h))
    total += len(rows)
    if len(rows)!=n: errors.append(f'{group}: {len(rows)} rows expected {n}')
    for i,r in enumerate(rows,2):
        try:
            submitted=int(float(r['submitted'])); completed=int(float(r['completed']))
            timeouts=int(float(r['timeouts'])); rejected=int(float(r['rejected']))
            active=int(float(r['active_end']))
            if submitted != completed + timeouts + rejected + active or min(submitted,completed,timeouts,rejected,active)<0:
                errors.append(f'{group} row {i}: conservation failed')
            if abs(float(r['throughput']) - completed / 90.0)>1e-8:
                errors.append(f'{group} row {i}: throughput mismatch')
            if abs(float(r['timeout_rate']) - timeouts / max(1,completed+timeouts+rejected))>1e-8:
                errors.append(f'{group} row {i}: timeout_rate mismatch')
        except (KeyError, ValueError) as e: errors.append(f'{group} row {i}: {e}')
    print(f'{group}: {len(rows)} rows, expected {n}')
print(f'TOTAL: {total} records (expected 2880)')
if errors:
    print('FAILED',len(errors), 'errors:')
    print('\n'.join(errors[:20])); sys.exit(1)
print('PASS: stored-data structure, conservation, throughput, and timeout rate')
