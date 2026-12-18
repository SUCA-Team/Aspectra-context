# phobert_5e-05_capped_10.0_tc1_seed42_8ep_metrics

Mục đích: đánh giá cấu hình encoder

Commit gốc: không lưu. SHA256 notebook bàn giao: 1b9810c4b7324c2d4ddc60f1a411d06199b312d171b24e7ba6e48a78eebc5f56

Teencode phục dựng 27 mục. Colab; tổng thời gian các epoch gồm Dev 677.50 giây. Epoch chọn 8, F1 30 cặp Dev 65.24%.

{
  "encoder": "vinai/phobert-base-v2",
  "max_length": 160,
  "lr": 5e-05,
  "weight": "capped",
  "cap": 10.0,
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
1,42,83.45385336299933,65.11656183761099,62.73093624391047,40.58221684756021,71.59080573230288
2,42,84.97339277099945,74.60480420910577,71.21507512251068,49.52703773934879,75.1401843388976
3,42,84.67442456299977,83.25700878816376,81.00645472349274,58.06092117417345,79.92030652604657
4,42,85.07904293699994,82.61205534546775,80.0176934117047,58.91545187426479,82.00455230992873
5,42,84.79496775000007,85.33857594174536,82.66259429047558,61.11621675190377,80.62825322973563
6,42,84.7465009510006,86.03522522959794,82.86775553311901,61.83008029156767,81.89756348623222
7,42,84.89770618799957,84.56920463192203,81.43596054435976,62.98745818811313,83.54053223148782
8,42,84.87570717400013,86.14006289695662,82.6793810298039,65.23596055122344,84.19333145687841

Không dùng Test, T và ECE cho lượt này.