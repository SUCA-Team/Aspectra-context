import json
from pathlib import Path
import torch
from transformers import AutoModel, AutoConfig, AutoTokenizer
try:
    from .preprocess import preprocess
except ImportError:
    from preprocess import preprocess

class AcsaPredictor:
    def __init__(self, device='cpu'):
        root=Path(__file__).resolve().parent
        self.cfg=json.loads((root/'config.json').read_text())
        self.device=device
        self.tokenizer=AutoTokenizer.from_pretrained(root/'encoder',use_fast=False)
        self.net=torch.nn.Module()
        self.net.encoder=AutoModel.from_config(AutoConfig.from_pretrained(root/'encoder'))
        self.net.head=torch.nn.Linear(self.net.encoder.config.hidden_size,41)
        self.net.load_state_dict(torch.load(root/self.cfg['checkpoint'],map_location='cpu',weights_only=True),strict=True)
        self.net.to(device).eval()

    @torch.inference_mode()
    def predict(self, texts):
        docs=preprocess(texts)
        results=[]
        for i in range(0,len(docs),32):
            batch=self.tokenizer(docs[i:i+32],padding=True,truncation=True,max_length=self.cfg['max_seq_length'],return_tensors='pt').to(self.device)
            hidden=self.net.encoder(input_ids=batch.input_ids,attention_mask=batch.attention_mask).last_hidden_state[:,0]
            raw=self.net.head(hidden)
            probs=(raw[:,:40].reshape(-1,10,4)/self.cfg['T']).softmax(-1)
            for row,other in zip(probs.cpu(),raw[:,40].sigmoid().cpu().tolist()):
                aspects={}
                for name,scores in zip(self.cfg['aspects'],row):
                    cls=int(scores.argmax())
                    conf=float(scores[cls])
                    aspects[name]=dict(polarity=self.cfg['classes'][cls],confidence=conf,below_tau=bool(cls and conf<self.cfg['tau']))
                results.append(dict(aspects=aspects,others_probability=other,others=other>=self.cfg['others_threshold']))
        return results
