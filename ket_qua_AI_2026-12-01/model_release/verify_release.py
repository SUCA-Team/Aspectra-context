"""Run with python model_release/verify_release.py from the extracted package."""
import json
import time
import platform
from pathlib import Path
import torch
import pandas as pd
import numpy as np
from predict import AcsaPredictor
root=Path(__file__).resolve().parent.parent
cfg=json.loads((root/'model_release/config.json').read_text())
torch.set_num_threads(1)
model=AcsaPredictor()
d=np.load(root/'predictions/GP2_dev_42.npz')
texts=d['comment'][:30].tolist()
pred=model.predict(texts)
for i,result in enumerate(pred):
    for j,aspect in enumerate(cfg['aspects']):
        label=int(d['pred'][i,j])
        assert result['aspects'][aspect]['polarity']==cfg['classes'][label]
        assert abs(result['aspects'][aspect]['confidence']-d['prob'][i,j,label])<0.005
    assert abs(result['others_probability']-d['prob_other'][i])<0.005
times=[]
for text in texts:
    t=time.perf_counter()
    model.predict([text])
    times.append(1000*(time.perf_counter()-t))
pd.DataFrame([dict(model='GP-2',n_runs=len(times),median_ms=np.median(times),p95_ms=np.percentile(times,95),cpu=platform.processor() or platform.machine(),threads=1,includes_segmenter=True)]).to_csv(root/'latency_cpu_GP2.csv',index=False)
print('30 Dev predictions verified; latency_cpu_GP2.csv saved.')
