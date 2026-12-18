import sys
import numpy as np
from sklearn.metrics import f1_score
def metrics(y,p):
    a,b=y[:,:10],p[:,:10]
    def macro(x,z):return 100*f1_score(x,z,average='macro',zero_division=0)
    def pairs(x):return (x[:,:,None]==np.arange(1,4)).reshape(len(x),30)
    mask=a>0
    return dict(f1_aspect10=macro(a>0,b>0),f1_aspect11=macro(y>0,p>0),f1_sent30=macro(pairs(a),pairs(b)),f1_cond=100*f1_score(a[mask],b[mask],labels=[1,2,3],average='macro',zero_division=0))
if __name__=='__main__':
    d=np.load(sys.argv[1]);print(metrics(d['gold'],d['pred']))
