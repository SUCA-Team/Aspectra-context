# phobert_3e-05_inverse_10.0_tc1_seed42_8ep_metrics

Mục đích: đánh giá cấu hình encoder

Commit gốc: không lưu. SHA256 notebook bàn giao: 1b9810c4b7324c2d4ddc60f1a411d06199b312d171b24e7ba6e48a78eebc5f56

Teencode phục dựng 27 mục. Colab; tổng thời gian các epoch gồm Dev 680.78 giây. Epoch chọn 8, F1 30 cặp Dev 62.40%.

{
  "encoder": "vinai/phobert-base-v2",
  "max_length": 160,
  "lr": 3e-05,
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
1,42,89.04409310599999,58.62000014949553,56.258268277259226,36.756846584093935,70.37662799554617
2,42,84.12873203599975,69.80399813068883,66.90645598087698,45.39788773521381,73.15225573392668
3,42,84.521140887,75.55664851289309,73.56322885336321,52.544441407915365,77.62394624416821
4,42,84.74048952600015,80.16218834044099,77.83068024978141,56.35595335056054,78.84862035958763
5,42,84.76540416900025,83.89230378427118,80.56033235856881,58.36486771300721,77.78903948080051
6,42,84.5616638800002,84.00435729414284,80.86657504524233,60.498990492105854,79.770801883439
7,42,84.54427247299964,82.33839289155455,79.47797412030113,59.39731459893429,80.78735098338144
8,42,84.47607291299983,85.22731604874772,81.79652226930574,62.40154880638183,82.10981094298003

Không dùng Test, T và ECE cho lượt này.