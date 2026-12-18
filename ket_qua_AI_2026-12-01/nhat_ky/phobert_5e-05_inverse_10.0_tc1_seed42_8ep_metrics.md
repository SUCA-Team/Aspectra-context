# phobert_5e-05_inverse_10.0_tc1_seed42_8ep_metrics

Mục đích: đánh giá cấu hình encoder

Commit gốc: không lưu. SHA256 notebook bàn giao: 1b9810c4b7324c2d4ddc60f1a411d06199b312d171b24e7ba6e48a78eebc5f56

Teencode phục dựng 27 mục. Colab; tổng thời gian các epoch gồm Dev 677.77 giây. Epoch chọn 7, F1 30 cặp Dev 63.89%.

{
  "encoder": "vinai/phobert-base-v2",
  "max_length": 160,
  "lr": 5e-05,
  "weight": "inverse",
  "cap": null,
  "teencode": true,
  "seed": 42,
  "epochs": 8,
  "batch_size": 16,
  "optimizer": "AdamW",
  "weight_decay": 0.01,
  "scheduler": "constant",
  "gpu": "Tesla T4",
  "torch": "2.14.1+cu130",
  "aspects": [
    "PERFORMANCE",
    "BATTERY",
    "CAMERA",
    "SCREEN",
    "PRICE",
    "DESIGN",
    "FEATURES",
    "SER&ACC",
    "STORAGE",
    "GENERAL"
  ],
  "classes": [
    "None",
    "Positive",
    "Negative",
    "Neutral"
  ],
  "decoder": "argmax; OTHERS sigmoid >= 0.5",
  "conditional": "gold and predicted present; pooled macro over 3 polarities"
}

epoch,seed,seconds,dev_f1_aspect,dev_f1_aspect11,dev_f1_sent30,dev_f1_cond
1,42,84.3886250139999,63.33983632385021,61.33862671370427,39.63445847634819,71.29951449701738
2,42,84.72915104599997,75.37703071731187,72.15057700537805,49.24296429679972,73.73654168756346
3,42,84.8232124469996,81.89355795164325,79.52519669771348,56.456470740036245,78.04418710071417
4,42,84.80213164099996,83.56413130609674,80.9322953664396,61.16391887320375,81.53770233224577
5,42,84.81635336,86.50065584951182,83.03973197896916,60.01410924728836,77.4482153489854
6,42,84.6403320960003,85.39410074324671,82.51566824691356,61.57961500459198,81.51517424931922
7,42,84.73287648699988,85.12784844362264,82.15613716604277,63.88926156225819,83.4828777938495
8,42,84.84219671399978,86.90327453340855,83.68901246242389,63.56322946807133,82.77260805910663

Không dùng Test, T và ECE cho lượt này.