"""Run experiments in a clean folder without overwriting the archived CSVs."""
from pathlib import Path
import subprocess,sys,shutil,os
ROOT=Path(__file__).resolve().parent
OUT=ROOT/'reproduced'
OUT.mkdir(exist_ok=True)
for name in ('A1','A2','A4','B','C','D','E','E10'):
    print('Running',name,flush=True)
    subprocess.run([sys.executable,str(ROOT/'src'/'exps.py'),name],cwd=OUT,check=True)
print('All experiment groups completed. Outputs:',OUT)
