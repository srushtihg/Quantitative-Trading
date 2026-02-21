QUANT-ML-TRADING/
│
├── README.md
├── requirements.txt
├── .gitignore
├── model_metrics.csv
│
├── data/
│   ├── raw/
│   │   ├── ALV.DE.csv
│   │   ├── BMW.DE.csv
│   │   ├── CON.DE.csv
│   │   ├── SAP.DE.csv
│   │   └── VOW3.DE.csv
│   │
│   ├── download_data.py
│   ├── download_suppliers.py
│   ├── load_data.py
│   └── utils.py
│
├── src/
│   ├── __init__.py
│   ├── main.py
│   │
│   ├── features/
│   │   ├── __init__.py
│   │   ├── multi_features.py
│   │   └── technical.py
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   ├── individual_models.py
│   │   ├── train_models.py
│   │   └── test_models.py
│   │
│   └── backtest/
│       ├── __init__.py
│       └── backtest.py
│
├── scripts/
│
├── experiments/
│
├── visualization/
│
├── results/
│
└── tests/
