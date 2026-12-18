import json
import re
import subprocess
import tempfile
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LEX = json.loads((ROOT / 'teencode_27.json').read_text())
PATTERN = re.compile(r'(?<!\w)(' + '|'.join(sorted(LEX, key=len, reverse=True)) + r')(?!\w)', re.I)

def normalize(text):
    text = ' '.join(unicodedata.normalize('NFC', text).split())
    return PATTERN.sub(lambda m: LEX[m[0].lower()], text)

def preprocess(texts):
    if not texts:
        return []
    marker = 'qzboundaryqz'
    while any(marker in t.lower() for t in texts):
        marker += 'q'
    with tempfile.TemporaryDirectory() as tmp:
        src, dst = Path(tmp)/'input.txt', Path(tmp)/'tokens.txt'
        src.write_text(''.join(marker+'\n'+normalize(t)+'\n' for t in texts),encoding='utf8')
        subprocess.run(['java','-Xmx1g','-jar','VnCoreNLP-1.2.jar','-fin',str(src),'-fout',str(dst),'-annotators','wseg'],cwd=ROOT,check=True,stdout=subprocess.DEVNULL)
        docs = []
        for line in dst.read_text(encoding='utf8').splitlines():
            if line.strip():
                word = line.split('\t')[1]
                if word == marker:
                    docs.append([])
                else:
                    docs[-1].append(word)
    assert len(docs) == len(texts)
    return [' '.join(doc) for doc in docs]
