from pathlib import Path
import hashlib, json, platform, re, shutil, subprocess, time, unicodedata, urllib.request, zipfile
import numpy as np
import pandas as pd
import sklearn
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC
from sklearn.metrics import f1_score
from threadpoolctl import threadpool_limits
root = Path.cwd() / 'tn1_files'
root.mkdir(exist_ok=True)
out = root / 'result'
out.mkdir(exist_ok=True)
def save_json(name, value):
    (out/name).write_text(json.dumps(value,ensure_ascii=False,indent=2),encoding='utf8')
def obtain(name,url,digest):
    p=root/name
    p.parent.mkdir(exist_ok=True,parents=True)
    if not p.exists() or hashlib.sha256(p.read_bytes()).hexdigest()!=digest:
        urllib.request.urlretrieve(url,p)
    assert hashlib.sha256(p.read_bytes()).hexdigest()==digest, name
base='https://raw.githubusercontent.com/vncorenlp/VnCoreNLP/master/'
obtain('data.zip','https://raw.githubusercontent.com/LuongPhan/UIT-ViSFD/main/UIT-ViSFD.zip','d3c068814d23b11473c6bf774a81ffe1916b304501ac10e0c99fcd15f11a16a8')
for name,digest in [('VnCoreNLP-1.2.jar','9e2811cdbc2ddfc71d04be5dc36e185c88dcd1ad4d5d69e4ff2e1369dccf7793'),('models/wordsegmenter/vi-vocab','0a47c5b55bbce163029d37730a67b9479740388695c29c106c112b815613eaa5'),('models/wordsegmenter/wordsegmenter.rdr','9e62f96bd93e37a24f364238e8d8ae986fa5dad6dbc9f4eae622ab3651b7fa06')]:
    obtain(name,base+name,digest)
with zipfile.ZipFile(root/'data.zip') as z:
    train=pd.read_csv(z.open('Train.csv'))
    dev=pd.read_csv(z.open('Dev.csv'))
assert len(train)==7786 and len(dev)==1112
print('Train:',len(train),'Dev:',len(dev),flush=True)
# CELL
ASPECTS=['PERFORMANCE','BATTERY','CAMERA','SCREEN','PRICE','DESIGN','FEATURES','SER&ACC','STORAGE','GENERAL']
CLASSES=['None','Positive','Negative','Neutral']
def labels(frame):
    y=np.zeros((len(frame),11),dtype=int)
    for i,raw in enumerate(frame.label):
        for token in re.findall(r'\{([^{}]+)\}',raw):
            if token=='OTHERS':
                y[i,10]=1
            else:
                a,s=token.split('#')
                j=ASPECTS.index(a)
                assert y[i,j]==0
                y[i,j]=CLASSES.index(s)
    return y
train_y,dev_y=labels(train),labels(dev)
lex={'ko': 'không', 'k': 'không', 'kh': 'không', 'hk': 'không', 'hok': 'không', 'đc': 'được', 'dc': 'được', 'đk': 'được', 'cx': 'cũng', 'trc': 'trước', 'ms': 'mới', 'r': 'rồi', 'vs': 'với', 'wa': 'quá', 'đt': 'điện thoại', 'dt': 'điện thoại', 'sp': 'sản phẩm', 'nv': 'nhân viên', 'tgdd': 'thế giới di động', 'tgdđ': 'thế giới di động', 'ss': 'samsung', 'wf': 'wifi', 'mk': 'mình', 'mik': 'mình', 'mn': 'mọi người', 'ae': 'anh em', 'ng': 'người'}
save_json('teencode_27.json',lex)
pat=re.compile(r'(?<!\w)('+'|'.join(sorted(lex,key=len,reverse=True))+r')(?!\w)',re.I)
def prepare(raw,enabled):
    text=' '.join(unicodedata.normalize('NFC',raw).split())
    return pat.sub(lambda m:lex[m[0].lower()],text) if enabled else text
def segment(texts):
    marker='qzboundaryqz'
    assert all(marker not in t.lower() for t in texts)
    (root/'input.txt').write_text(''.join(marker+'\n'+t+'\n' for t in texts),encoding='utf8')
    subprocess.run(['java','-Xmx1g','-jar','VnCoreNLP-1.2.jar','-fin','input.txt','-fout','tokens.txt','-annotators','wseg'],check=True,cwd=root,stdout=subprocess.DEVNULL)
    docs=[]
    for line in (root/'tokens.txt').read_text(encoding='utf8').splitlines():
        if line.strip():
            word=line.split('\t')[1]
            if word==marker:
                docs.append([])
            else:
                docs[-1].append(word)
    assert len(docs)==len(texts)
    return [' '.join(doc) for doc in docs]
def evaluate(y,p):
    a,b=y[:,:10],p[:,:10]
    def score(u,v):
        return 100*f1_score(u,v,average='macro',zero_division=0)
    def pairs(x):
        return (x[:,:,None]==np.arange(1,4)).reshape(len(x),30)
    mask=(a>0)&(b>0)
    return dict(dev_f1_aspect=score(a>0,b>0),dev_f1_aspect11=score(y>0,p>0),dev_f1_sent30=score(pairs(a),pairs(b)),dev_f1_cond=100*f1_score(a[mask],b[mask],labels=[1,2,3],average='macro',zero_division=0))
# CELL
rows=[]
best=-1
for enabled in [False,True]:
    print('Tách từ, teencode =',enabled,flush=True)
    texts=segment([prepare(t,enabled) for t in pd.concat([train.comment,dev.comment])])
    vec=TfidfVectorizer(ngram_range=(1,2),min_df=2,sublinear_tf=True,tokenizer=str.split,token_pattern=None)
    start=time.perf_counter()
    X=vec.fit_transform(texts[:len(train)])
    vec_seconds=time.perf_counter()-start
    D=vec.transform(texts[len(train):])
    configs=[('LR',c) for c in (0.1,1,10)]
    if enabled: configs.append(('LinearSVC',1))
    for family,C in configs:
        start=time.perf_counter()
        models=[]
        with threadpool_limits(limits=1):
            for j in range(11):
                model=LogisticRegression(C=C,max_iter=500,random_state=42) if family=='LR' else LinearSVC(C=C,random_state=42,max_iter=5000)
                models.append(model.fit(X,train_y[:,j]))
        seconds=time.perf_counter()-start+vec_seconds
        pred=np.column_stack([m.predict(D) for m in models])
        row=dict(run_id=f'{family}_C{C}_tc{int(enabled)}',model=family,C=C,teencode=enabled,seed=42,lr=None,class_weight='none',cap_value=None,epochs_max=None,best_epoch=None,fit_seconds=seconds,**evaluate(dev_y,pred))
        rows.append(row)
        print(row['run_id'],round(row['dev_f1_sent30'],2),flush=True)
        pd.DataFrame(rows).to_csv(out/'dev_runs.csv',index=False,float_format='%.2f')
        logs=out/'nhat_ky'
        logs.mkdir(exist_ok=True)
        (logs/(row['run_id']+'.md')).write_text('# '+row['run_id']+'\n\n'+json.dumps(row,indent=2)+'\n\nDev, 27 mục từ điển khi bật. Thời gian fit gồm TF-IDF và 11 đầu phân loại. Test, T, ECE và epoch chưa áp dụng.\n',encoding='utf8')
        if row['dev_f1_sent30']>best:
            best=row['dev_f1_sent30']
            save_json('selected.json',dict(**row,aspects=ASPECTS,classes=CLASSES,sklearn=sklearn.__version__,python=platform.python_version(),platform=platform.platform(),segmenter='VnCoreNLP-1.2 wseg',conditional='gold and predicted present; pooled macro over 3 polarities'))
            joblib.dump(dict(vectorizer=vec,heads=models),out/'gp1.joblib',compress=3)
            np.savez_compressed(out/'dev_predictions.npz',index=dev['index'],gold=dev_y,pred=pred)
print(pd.DataFrame(rows)[['run_id','dev_f1_aspect','dev_f1_sent30','dev_f1_cond']].round(2).to_string(index=False))
