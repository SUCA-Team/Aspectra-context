# phobert_2e-05_inverse_10.0_tc1_seed42_8ep_metrics

Mục đích: đánh giá cấu hình encoder

Commit gốc: không lưu. SHA256 notebook bàn giao: 1b9810c4b7324c2d4ddc60f1a411d06199b312d171b24e7ba6e48a78eebc5f56

Teencode phục dựng 27 mục. Colab; tổng thời gian các epoch gồm Dev 675.48 giây. Epoch chọn 8, F1 30 cặp Dev 60.75%.

{
  "encoder": "vinai/phobert-base-v2",
  "max_length": 160,
  "lr": 2e-05,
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
1,42,83.83635812300002,54.667806755561855,53.207633243540265,33.63453661167639,69.39253404961772
2,42,83.77831251399999,65.41851264210766,62.93457859239224,42.15227776919364,72.49558531015211
3,42,84.60506509299995,71.94037795520583,70.16682447205912,48.26531035926163,75.41421364289404
4,42,84.61103838999998,76.26245410373403,74.49224222673912,52.165112229429866,77.3456793758954
5,42,84.63231293599995,80.6948211825026,77.94390858488379,55.20994710938749,75.46683960024058
6,42,84.70637897100005,80.37466279179493,77.83250267140495,56.72991896195677,79.4350145568418
7,42,84.6599261419999,82.69919539152484,80.11286380324385,59.68829900072203,80.50693476438843
8,42,84.64747345700005,84.7039399720667,80.94376693401745,60.75318754116662,80.4129575653865

Không dùng Test, T và ECE cho lượt này.