"""Offline control on a reviewed CL-bench eval.py. No model calls."""

from pathlib import Path
from tempfile import TemporaryDirectory
import argparse, hashlib, subprocess, sys

HARNESS = """
import types,sys,json,runpy,os,contextlib,io
from pathlib import Path
client=types.ModuleType('openai')
client.OpenAI=lambda **kwargs:object()
sys.modules['openai']=client
tq=types.ModuleType('tqdm')
tq.tqdm=lambda items, **kwargs:items
sys.modules['tqdm']=tq
m=runpy.run_path('eval.py')
for kind in ['zero','no_output','judge_error']:
    examples=[{'idx':0,'model_output':'correct'},{'idx':1,'model_output':'' if kind=='no_output' else 'other'}]
    Path('inputs.jsonl').write_text(''.join(json.dumps(x)+'\\n'for x in examples))
    def fake(client,model,rubrics_text,model_output,*args,**kw):
        if model_output=='correct':return json.dumps({'Overall Score':1})
        if kind=='judge_error':return None
        return json.dumps({'Overall Score':0})
    m['main'].__globals__['call_judge_api']=fake
    out=kind+'.jsonl'
    sys.argv=['eval.py','--input','inputs.jsonl','--output',out,'--api-key','offline-placeholder','--max-retries','1','--workers','1']
    logs=io.StringIO()
    with contextlib.redirect_stdout(logs):m['main']()
    scores=[json.loads(l)['score'] for l in Path(out).read_text().splitlines()]
    assert scores==([1] if kind=='judge_error' else [1,0])
    print(kind, scores,logs.getvalue().split('Solving Rate: ')[-1].splitlines()[0])
"""
if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("source", type=Path)
    s = p.parse_args().source.read_bytes()
    if (
        hashlib.sha256(s).hexdigest()
        != "571288566bc123868d84d955c7495c735b9a11daac44e225a91d18aa03d98daa"
    ):
        raise ValueError("Wrong upstream version")
    with TemporaryDirectory() as tmp:
        (Path(tmp) / "eval.py").write_bytes(s)
        subprocess.run(
            [sys.executable, "-I", "-S", "-c", HARNESS], cwd=tmp, check=True, env={}
        )
