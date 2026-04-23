window.TEMPO_SENTIMENT_REPORT = {
  "dataset": {
    "source_file": "sa_ig1.csv",
    "record_count": 1192,
    "train_count": 952,
    "test_count": 240,
    "seed": 42,
    "notes": [
      "Notebook asli tidak menyertakan corpus berlabel final.",
      "Label bootstrap dibentuk dari leksikon yang diekstrak dari artefak notebook.",
      "Model Naive Bayes di repo ini adalah rekonstruksi reproducible, bukan salinan one-to-one dari eksperimen skripsi."
    ]
  },
  "bootstrap_distribution": {
    "netral": 1108,
    "positif": 48,
    "negatif": 36
  },
  "model_distribution": {
    "netral": 1115,
    "positif": 55,
    "negatif": 22
  },
  "evaluation": {
    "accuracy": 0.8542,
    "macro_f1": 0.4529,
    "weighted_f1": 0.8694,
    "per_class": {
      "negatif": {
        "precision": 0.125,
        "recall": 0.125,
        "f1": 0.125,
        "support": 8
      },
      "netral": {
        "precision": 0.9476,
        "recall": 0.8964,
        "f1": 0.9213,
        "support": 222
      },
      "positif": {
        "precision": 0.2273,
        "recall": 0.5,
        "f1": 0.3125,
        "support": 10
      }
    },
    "confusion_matrix": {
      "negatif": {
        "negatif": 1,
        "netral": 6,
        "positif": 1
      },
      "netral": {
        "negatif": 7,
        "netral": 199,
        "positif": 16
      },
      "positif": {
        "negatif": 0,
        "netral": 5,
        "positif": 5
      }
    }
  },
  "examples": {
    "positif": [
      "Mantap buat bipang",
      "Coba kirimkan ke Rmh sy Biarin masakdikecap mantap",
      "Tempo🔥🔥🔥katakan yg benar adalah benar 🔥🔥🔥"
    ],
    "netral": [
      "INNALILLAHI PERTAMA🐷",
      "😭🔥🔥🔥",
      "🐷"
    ],
    "negatif": [
      "Seketika CCTV tempo rusak semua, jadi keingat kasus sambo 🤔🤔\"\"",
      "Percaya begitu😂😂😂Prettlah lah: Playing victim adalah perilaku seseorang yang selalu merasa dirinya sebagai korban dan menyalahkan orang lain atas masalah yang dialaminya.",
      "wowo mulyono caranya sama dari dullu gituh .emng ituh mknanan mereka"
    ]
  },
  "top_tokens_by_prediction": {
    "negatif": [
      [
        "yang",
        12
      ],
      [
        "ancaman",
        6
      ],
      [
        "dan",
        5
      ],
      [
        "sama",
        5
      ],
      [
        "jadi",
        4
      ],
      [
        "negeri",
        4
      ],
      [
        "bersuara",
        4
      ],
      [
        "adalah",
        3
      ],
      [
        "tikus",
        3
      ],
      [
        "ke",
        3
      ]
    ],
    "netral": [
      [
        "di",
        105
      ],
      [
        "kepala",
        97
      ],
      [
        "tempo",
        79
      ],
      [
        "yg",
        68
      ],
      [
        "yang",
        61
      ],
      [
        "ini",
        52
      ],
      [
        "aja",
        50
      ],
      [
        "kirim",
        50
      ],
      [
        "ngirim",
        47
      ],
      [
        "ya",
        44
      ]
    ],
    "positif": [
      [
        "tempo",
        24
      ],
      [
        "semangat",
        22
      ],
      [
        "yg",
        8
      ],
      [
        "dan",
        7
      ],
      [
        "tetap",
        6
      ],
      [
        "cica",
        5
      ],
      [
        "selalu",
        5
      ],
      [
        "di",
        5
      ],
      [
        "buat",
        4
      ],
      [
        "benar",
        4
      ]
    ]
  }
};
