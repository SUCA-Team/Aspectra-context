# phobert_5e-05_sqrt_10.0_tc1_seed42_8ep_metrics

Mục đích: đánh giá cấu hình encoder

Commit gốc: không lưu. SHA256 notebook bàn giao: 1b9810c4b7324c2d4ddc60f1a411d06199b312d171b24e7ba6e48a78eebc5f56

Teencode phục dựng 27 mục. Colab; tổng thời gian các epoch gồm Dev 678.25 giây. Epoch chọn 7, F1 30 cặp Dev 63.13%.

{
  "encoder": "vinai/phobert-base-v2",
  "max_length": 160,
  "lr": 5e-05,
  "weight": "sqrt",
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
1,42,84.74928154999998,71.34093663952021,68.04607813012852,40.96265219216843,75.78272235065556
2,42,85.28735594199952,80.28568894287291,76.35984897309922,50.82758235320932,77.54499845115848
3,42,84.8441900759999,86.32867929781585,83.53112259397399,55.42798383019173,79.14990094078344
4,42,84.71909555500042,86.42827776937216,83.34687370130541,59.71839095538738,81.00152476099419
5,42,84.80320623200078,86.58057819036434,83.32665304349513,61.4956370385746,81.82732504521675
6,42,84.66639544500049,87.20689706933126,83.97235170373044,60.153818876792045,81.35520426768741
7,42,84.52236028900006,87.70737192169086,84.6101793504693,63.13474574303378,82.32790803034077
8,42,84.65882932499972,88.88378286093976,85.03278276217982,62.92552402377728,82.01812260526718

Không dùng Test, T và ECE cho lượt này.