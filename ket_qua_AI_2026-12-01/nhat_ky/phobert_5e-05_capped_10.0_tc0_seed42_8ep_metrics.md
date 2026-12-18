# phobert_5e-05_capped_10.0_tc0_seed42_8ep_metrics

Mục đích: đánh giá cấu hình encoder

Commit gốc: không lưu. SHA256 notebook bàn giao: 1b9810c4b7324c2d4ddc60f1a411d06199b312d171b24e7ba6e48a78eebc5f56

Teencode phục dựng 27 mục. Colab; tổng thời gian các epoch gồm Dev 677.71 giây. Epoch chọn 8, F1 30 cặp Dev 64.56%.

{
  "encoder": "vinai/phobert-base-v2",
  "max_length": 160,
  "lr": 5e-05,
  "weight": "capped",
  "cap": 10.0,
  "teencode": false,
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
1,42,83.72755799399965,63.10062018814605,60.660903467745165,39.99309579561576,71.1530992719425
2,42,84.66488516400022,76.10238451751499,72.44043097250345,49.820788327601335,75.88739271926649
3,42,84.76226575400051,82.37832657603835,79.79442191035756,56.608663476315066,79.60070990013776
4,42,84.71314070199969,84.47604572232245,81.7887010418648,60.851003726790296,81.41026625162304
5,42,86.04375051500028,86.51469789690832,82.8422387298097,61.94473929835617,80.42898686555895
6,42,84.60995288800041,84.97043740548798,82.0521115012633,61.04615299916445,80.2300789440659
7,42,84.52422425999976,85.89958242476759,82.96937156520585,63.79732633051051,82.3159351675819
8,42,84.66624814999977,86.45867692698708,82.917518864741,64.55835380408558,83.6355659180716

Không dùng Test, T và ECE cho lượt này.