"""Rerun independent validator/queue verification, preserving archived report."""
from pathlib import Path
import subprocess,sys
ROOT=Path(__file__).resolve().parent
out=ROOT/'reproduced';out.mkdir(exist_ok=True)
subprocess.run([sys.executable,str(ROOT/'src'/'vv.py')],cwd=out,check=True)
print('New verification results in',out/'vv_results.json')
