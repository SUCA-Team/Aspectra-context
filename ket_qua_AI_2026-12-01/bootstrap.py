import sys
import numpy as np
def bootstrap(first,second,n=1000,seed=42):
    assert np.array_equal(first['index'],second['index']) and np.array_equal(first['gold'],second['gold'])
    def indicators(x):
        a=x[:,:10]
        return np.column_stack((a>0,(a[:,:,None]==np.arange(1,4)).reshape(len(a),30)))
    y=indicators(first['gold'])
    groups=[]
    for d in [first,second]:
        p=indicators(d['pred']);groups.extend([y&p,p,y])
    matrix=np.column_stack(groups).astype(float)
    rng=np.random.default_rng(seed)
    draws=[]
    for start in range(0,n,50):
        count=rng.multinomial(len(y),np.full(len(y),1/len(y)),size=min(n-start,50))
        t=(count@matrix).reshape(len(count),2,3,40)
        den=t[:,:,1]+t[:,:,2]
        f=np.divide(200*t[:,:,0],den,out=np.zeros_like(den),where=den>0)
        delta=f[:,0]-f[:,1]
        draws.extend(np.column_stack([delta[:,:10].mean(1),delta[:,10:].mean(1),delta[:,:10]]))
    return np.column_stack([np.mean(draws,axis=0),np.percentile(draws,[2.5,97.5],axis=0).T])
if __name__=='__main__':
    print('Rows: aspect10, sent30, then 10 aspects. Columns: mean, low, high.')
    print(bootstrap(np.load(sys.argv[1]),np.load(sys.argv[2])))
