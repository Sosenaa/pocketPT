from experiments.stage7c1.evidence import ROOT,read,save,sha
OUT=ROOT/'.training-evaluation/stage7c4-tool-assisted-readiness'
PREVIOUS=ROOT/'.training-evaluation/stage7c3-live-benchmark'

def verify():
    b=read(OUT/'baseline.json')
    for group in ('sources','previous_evidence','journals'):
        for n,h in b[group].items():
            if sha((ROOT/n).read_bytes())!=h:raise ValueError('Historical bytes changed: '+n)
    return b
