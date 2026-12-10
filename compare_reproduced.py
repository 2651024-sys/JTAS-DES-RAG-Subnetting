"""Compare CSV outputs from reruns with the archived data byte-for-byte."""
from pathlib import Path
import hashlib,sys
ROOT=Path(__file__).resolve().parent
errors=[]
for name in ('A1','A2','A4','B','C','D','E','E10'):
 a=ROOT/'data'/f'res_{name}.csv'; b=ROOT/'reproduced'/f'res_{name}.csv'
 if not b.exists(): errors.append(f'{name} not reproduced');continue
 same=a.read_bytes()==b.read_bytes()
 print(name,'IDENTICAL' if same else 'DIFFERENT')
 if not same:errors.append(name)
if errors:
 print('REVIEW:',errors);sys.exit(1)
print('PASS: all eight files identical')
