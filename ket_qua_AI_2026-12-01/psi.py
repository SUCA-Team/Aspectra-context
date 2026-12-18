import numpy as np
def psi(expected, actual):
    p,q=np.asarray(expected,dtype=float),np.asarray(actual,dtype=float)
    if p.shape!=q.shape or p.shape[-1]!=4 or np.any(p<0) or np.any(q<0):
        raise ValueError('Expected matching distributions with four classes')
    p=np.where(p==0,.0001,p)
    q=np.where(q==0,.0001,q)
    return float(np.max(np.sum((q-p)*np.log(q/p),axis=-1)))
if __name__=='__main__':
    assert round(psi([.6,.25,.1,.05],[.4,.3,.2,.1]),3)==.194
