# tests/test_features.py
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
import pandas as pd
from src.features.technical import make_technical_features

def test_make_features():
    idx = pd.date_range("2020-01-01", periods=60, freq="B")
    df = pd.DataFrame({"AdjClose": range(60)}, index=idx)
    feats = make_technical_features(df)
    assert 'mom_21' in feats.columns
    assert not feats.isna().any().any()
